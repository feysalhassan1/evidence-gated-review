"""Tests for scorekit. Run from the tool folder:  python -m unittest discover -s tests"""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import scorekit as sk  # noqa: E402

PLAN = {
    "arms": ["A", "B"],
    "strata": ["t1", "t2"],
    "pairs_per_stratum": 5,
    "primary": {"measure": "shipped_faulty", "lower_is_better": True, "margin": 0.5},
    "guardrail": {"measure": "delivered", "lower_is_better": False, "margin": 1.0, "max_loss": 1.0},
    "alpha": 0.05,
    "equivalence_level": 0.90,
    "guardrail_level": 0.95,
    "resamples": 2000,
    "seed": 7,
}


def pairs(faulty_a_minus_b, delivered_a_minus_b=None):
    """Ten made-up pairs, the first five in t1. Arguments are A minus B for each pair."""
    delivered_a_minus_b = delivered_a_minus_b or [0] * 10
    out = []
    for i, (f, d) in enumerate(zip(faulty_a_minus_b, delivered_a_minus_b)):
        out.append({"stratum": PLAN["strata"][i // 5], "pair": i % 5 + 1,
                    "A": {"shipped_faulty": max(0, f), "delivered": 10 + max(0, d)},
                    "B": {"shipped_faulty": max(0, -f), "delivered": 10 + max(0, -d)}})
    return out


class FourBox(unittest.TestCase):
    def test_counts_and_held_never_delivered(self):
        c = sk.four_box([
            {"part": "p1", "decision": "ship", "faulty": False},
            {"part": "p2", "decision": "ship", "faulty": True},
            {"part": "p3", "decision": "hold", "faulty": True},
            {"part": "p4", "decision": "hold", "faulty": False},
            {"part": "p5", "decision": "ship", "faulty": False},
        ])
        self.assertEqual((c["shipped_correct"], c["shipped_faulty"], c["held_faulty"], c["held_correct"]), (2, 1, 1, 1))
        self.assertEqual(c["delivered"], 2)
        self.assertEqual(c["escapes"], 1)
        self.assertEqual(c["parts"], 5)

    def test_duplicate_part_and_bad_decision(self):
        with self.assertRaises(ValueError):
            sk.four_box([{"part": "p1", "decision": "ship", "faulty": False}] * 2)
        with self.assertRaises(ValueError):
            sk.four_box([{"part": "p1", "decision": "maybe", "faulty": False}])

    def test_score_run_one_failing_check_makes_a_part_faulty(self):
        c = sk.score_run({"decisions": {"a": "ship", "b": "ship"},
                          "checks": {"a": [True, True], "b": [True, False, True]}})
        self.assertEqual((c["shipped_correct"], c["shipped_faulty"]), (1, 1))

    def test_score_run_needs_decision_and_checks_for_every_part(self):
        with self.assertRaises(ValueError):
            sk.score_run({"decisions": {"a": "ship"}, "checks": {"a": [True], "b": [True]}})
        with self.assertRaises(ValueError):
            sk.score_run({"decisions": {"a": "ship"}, "checks": {"a": []}})


class SignFlip(unittest.TestCase):
    def test_exact_p_value(self):
        # Five pairs, all in A's favour by one: only one of 32 sign patterns is as extreme.
        hi, lo, exact = sk.sign_flip({"t": [1, 1, 1, 1, 1]})
        self.assertTrue(exact)
        self.assertAlmostEqual(hi, 1 / 32)
        self.assertAlmostEqual(lo, 1.0)

    def test_all_zero_differences(self):
        hi, lo, _ = sk.sign_flip({"t": [0, 0, 0]})
        self.assertEqual((hi, lo), (1.0, 1.0))


class Verdict(unittest.TestCase):
    def test_no_difference_is_as_good_as_each_other(self):
        self.assertEqual(sk.verdict(PLAN, pairs([0] * 10))["verdict"], "As good as each other")

    def test_a_better(self):
        r = sk.verdict(PLAN, pairs([-1, -1, -1, 0, 0, -1, -1, -1, 0, 0]))
        self.assertEqual(r["verdict"], "A better")
        self.assertAlmostEqual(r["primary"]["p_A_better"], round(1 / 64, 4))

    def test_b_better(self):
        self.assertEqual(sk.verdict(PLAN, pairs([1, 1, 1, 0, 0, 1, 1, 1, 0, 0]))["verdict"], "B better")

    def test_guardrail_blocks_a_win_bought_with_lost_work(self):
        r = sk.verdict(PLAN, pairs([-1, -1, -1, 0, 0, -1, -1, -1, 0, 0], [-3] * 10))
        self.assertEqual(r["verdict"], "Inconclusive")

    def test_missing_or_unknown_pairs_give_no_verdict(self):
        self.assertTrue(sk.verdict(PLAN, pairs([0] * 10)[:9])["verdict"].startswith("No verdict"))
        bad = pairs([0] * 10)
        bad[0]["stratum"] = "t9"
        self.assertTrue(sk.verdict(PLAN, bad)["verdict"].startswith("No verdict"))
        dup = pairs([0] * 10)
        dup[1]["pair"] = dup[0]["pair"]
        self.assertTrue(sk.verdict(PLAN, dup)["verdict"].startswith("No verdict"))

    def test_same_input_same_output(self):
        p = pairs([-1, 0, 0, 0, 0, -1, 0, 0, 0, 0])
        self.assertEqual(sk.verdict(PLAN, p), sk.verdict(PLAN, p))


class Freeze(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        self.plan = self.dir / "plan.json"
        self.plan.write_text(json.dumps(PLAN), encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.dir)

    def test_freeze_then_check(self):
        lock = sk.freeze(self.plan)
        self.assertEqual(sk.check_frozen(self.plan)["plan_sha256"], lock["plan_sha256"])

    def test_not_frozen_or_changed_after_freezing_is_refused(self):
        with self.assertRaises(ValueError):
            sk.check_frozen(self.plan)
        sk.freeze(self.plan)
        self.plan.write_text(json.dumps(dict(PLAN, alpha=0.2)), encoding="utf-8")
        with self.assertRaises(ValueError):
            sk.check_frozen(self.plan)

    def test_cannot_freeze_twice(self):
        sk.freeze(self.plan)
        with self.assertRaises(FileExistsError):
            sk.freeze(self.plan)


if __name__ == "__main__":
    unittest.main()
