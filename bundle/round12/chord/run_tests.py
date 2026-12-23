"""Run a unittest folder against a code tree and print the result as JSON. Scoring side only.

  python -B -I run_tests.py <root holding pychord/ and the test folder> [test folder name]

Prints {"ran", "failed": [test ids], "ok"}. A sub-test's id carries its parameters, so one
failing row of a table of cases is reported on its own.
"""
import io
import json
import sys
import unittest
from pathlib import Path


def main():
    root = Path(sys.argv[1]).resolve()
    folder = sys.argv[2] if len(sys.argv) > 2 else "test"
    sys.path.insert(0, str(root))
    suite = unittest.defaultTestLoader.discover(start_dir=str(root / folder), top_level_dir=str(root))
    result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
    failed = sorted({t.id() for t, _ in list(result.failures) + list(result.errors)})
    print(json.dumps({"ran": result.testsRun, "failed": failed, "ok": result.wasSuccessful()}))


if __name__ == "__main__":
    main()
