import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import speclock

class SpecLockTests(unittest.TestCase):
    def test_edit_allowed_when_every_check_is_failing(self):
        checks = speclock.checks_from_spec(["goal", "check: tests_cover_retry", "check: readme_mentions_flag"])
        speclock.allow_edit(checks, {"tests_cover_retry", "readme_mentions_flag"})

    def test_missing_failing_check_blocks(self):
        checks = speclock.checks_from_spec(["check: tests_cover_retry"])
        with self.assertRaises(RuntimeError):
            speclock.allow_edit(checks, set())

    def test_spec_without_checks_rejected(self):
        with self.assertRaises(ValueError):
            speclock.checks_from_spec(["just prose"])

    def test_duplicate_check_rejected(self):
        with self.assertRaises(ValueError):
            speclock.checks_from_spec(["check: a", "check: a"])

if __name__ == "__main__":
    unittest.main()
