import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class ValidateSkills(unittest.TestCase):
    def test_library_is_valid(self):
        p = subprocess.run([sys.executable, "tools/validate_skills.py"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
