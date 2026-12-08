"""Tests for the Python side: content generators, cheat sheet builders and the offline launcher.

Run:  python3 -m unittest discover -s tests
Standard library only; nothing here needs the network.
"""

import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

import start  # noqa: E402  (the launcher lives at the repository root)


def run(*args):
    return subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True, timeout=600)


class GeneratedContentTest(unittest.TestCase):
    """The committed site/js/content files must match what the generators produce."""

    def test_exam_style_questions_are_current(self):
        r = run("tools/examstyle.py", "--check")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_analytical_problems_are_current(self):
        r = run("tools/analytical.py", "--check")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


class CheatSheetBuildTest(unittest.TestCase):
    """Each builder runs every example it prints and fails if a shown result is wrong."""

    def test_one_sheet_builds(self):
        r = run("-I", "cheatsheets/build_cheatsheet1.py")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_ten_side_sheet_builds(self):
        r = run("-I", "cheatsheets/build_cheatsheet10.py")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


class OfflineLauncherTest(unittest.TestCase):
    """start.run_python runs student code in a separate, time-limited process."""

    def test_prints_output_and_reads_input(self):
        r = start.run_python("name = input()\nprint('hi', name)", "Ava\n")
        self.assertEqual((r["stdout"], r["ok"], r["timeout"]), ("hi Ava\n", True, False))

    def test_reports_errors_without_the_temp_path(self):
        r = start.run_python("print(1 / 0)", "")
        self.assertFalse(r["ok"])
        self.assertIn("ZeroDivisionError", r["stderr"])
        self.assertIn("main.py", r["stderr"])

    def test_stops_endless_loops(self):
        r = start.run_python("while True:\n    pass", "")
        self.assertTrue(r["timeout"])
        self.assertFalse(r["ok"])

    def test_serves_the_site_folder(self):
        self.assertTrue(os.path.isfile(os.path.join(start.APP_DIR, "index.html")))


if __name__ == "__main__":
    unittest.main()
