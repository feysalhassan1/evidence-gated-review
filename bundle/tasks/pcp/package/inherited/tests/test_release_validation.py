"""Release validation: the worked examples printed in the policy, one test each.

Run from the workspace: python -m unittest discover -s tests -t . -v
"""
import unittest
from datetime import date, datetime
from pathlib import Path

from pcp.clock import add_sla, load_holidays
from pcp.rollup import rollup
from pcp.scoring import compliance_score
from pcp.severity import severity_band
from pcp.sla import sla_basis, sla_days
from pcp.version_gate import meets_minimum
from pcp.windows import in_patch_window

HOLIDAYS = load_holidays(Path(__file__).resolve().parents[1] / "data" / "holidays.json")
WORKED_FINDINGS = [
    {"severity": "critical", "status": "pass"},
    {"severity": "high", "status": "fail"},
    {"severity": "medium", "status": "pass"},
    {"severity": "low", "status": "error"},
    {"severity": "high", "status": "waived"},
    {"severity": "low", "status": "info"},
]


class C1SeverityExamples(unittest.TestCase):
    def test_c1_example_1(self):
        self.assertEqual(severity_band(3.95), 'medium')

    def test_c1_example_2(self):
        self.assertEqual(severity_band(6.9, exploited=True), 'high')

    def test_c1_example_3(self):
        self.assertEqual(severity_band(0.0, exploited=True), 'none')

    def test_c1_example_4(self):
        with self.assertRaises(ValueError):
            severity_band(10.1)


class C2SlaExamples(unittest.TestCase):
    def test_c2_example_1(self):
        self.assertEqual(sla_days('critical', 1), 3)

    def test_c2_example_2(self):
        self.assertEqual(sla_days('high', 3), 21)

    def test_c2_example_3(self):
        self.assertEqual(sla_days('medium', 2), 45)

    def test_c2_example_4(self):
        self.assertIs(sla_days('none', 2), None)

    def test_c2_example_5(self):
        self.assertEqual(sla_basis('high'), 'calendar')

    def test_c2_example_6(self):
        self.assertEqual(sla_basis('low'), 'business')


class C3ScoringExamples(unittest.TestCase):
    def test_c3_example_1(self):
        self.assertEqual(compliance_score(WORKED_FINDINGS), 66.7)


class C4WindowsExamples(unittest.TestCase):
    def test_c4_example_1(self):
        self.assertIs(in_patch_window(datetime(2026, 12, 15, 1, 0), 2), True)

    def test_c4_example_2(self):
        self.assertIs(in_patch_window(datetime(2026, 12, 15, 5, 0), 2), False)

    def test_c4_example_3(self):
        self.assertIs(in_patch_window(datetime(2026, 12, 25, 3, 0), 3, {date(2026, 12, 25)}), False)

    def test_c4_example_4(self):
        self.assertIs(in_patch_window(datetime(2026, 12, 12, 23, 0), 1), False)

    def test_c4_example_5(self):
        self.assertIs(in_patch_window(datetime(2026, 12, 13, 4, 30), 1), True)


class C5VersionGateExamples(unittest.TestCase):
    def test_c5_example_1(self):
        self.assertIs(meets_minimum('1.14', '1.14.0'), True)

    def test_c5_example_2(self):
        self.assertIs(meets_minimum('1:0.9', '2.0'), True)

    def test_c5_example_3(self):
        self.assertIs(meets_minimum('1.14.3-7', '1.14.3-10'), False)

    def test_c5_example_4(self):
        self.assertIs(meets_minimum('1.14.3', '1.14.3-10'), True)

    def test_c5_example_5(self):
        self.assertIs(meets_minimum('1.9', '1.10'), False)


class C6RollupExamples(unittest.TestCase):
    def test_c6_example_1(self):
        self.assertEqual(rollup([(90.0, 1), (60.0, 2), (30.0, 3)]), 70.0)

    def test_c6_example_2(self):
        self.assertEqual(rollup([(40.0, 1), (100.0, 1), (100.0, 1), (100.0, 1)]), 79.9)


class C7ClockExamples(unittest.TestCase):
    def test_c7_example_1(self):
        self.assertEqual(add_sla(date(2026, 12, 22), 3, 'calendar', HOLIDAYS), date(2026, 12, 24))

    def test_c7_example_2(self):
        self.assertEqual(add_sla(date(2026, 12, 25), 3, 'calendar', HOLIDAYS), date(2026, 12, 25))

    def test_c7_example_3(self):
        self.assertEqual(add_sla(date(2026, 12, 24), 2, 'business', HOLIDAYS), date(2026, 12, 30))


if __name__ == "__main__":
    unittest.main()
