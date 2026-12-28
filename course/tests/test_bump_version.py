"""Run from the repository root with python -m unittest discover -s course/tests."""
import unittest

from course.bump_version import add_changelog_section, next_version


class BumpVersion(unittest.TestCase):
    def test_each_level_raises_its_own_number_and_resets_the_ones_after_it(self):
        self.assertEqual(next_version("2.0.0", "patch"), "2.0.1")
        self.assertEqual(next_version("2.0.9", "patch"), "2.0.10")
        self.assertEqual(next_version("2.0.3", "minor"), "2.1.0")
        self.assertEqual(next_version("2.4.3", "major"), "3.0.0")
        with self.assertRaises(ValueError):
            next_version("2.0.0", "tiny")

    def test_new_section_goes_above_the_newest_one(self):
        log = "# Changelog\n\nIntro.\n\n## [2.0.0] - 2026-12-28\n\n- Old.\n"
        out = add_changelog_section(log, "2.0.1", " Fixed a link. ", "2026-12-29")
        self.assertIn("Intro.\n\n## [2.0.1] - 2026-12-29\n\n- Fixed a link.\n\n## [2.0.0] - 2026-12-28", out)


if __name__ == "__main__":
    unittest.main()
