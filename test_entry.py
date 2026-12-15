import os
import subprocess
import sys
import tempfile
import unittest

from main import LINE


class EntryTest(unittest.TestCase):
    def test_gate(self):
        self.assertGreaterEqual(len(LINE), 1)
        self.assertLessEqual(len(LINE), 160)
        self.assertTrue(LINE.strip())
        self.assertNotIn("\n", LINE)

    def test_exact_length(self):
        self.assertEqual(len(LINE), 78)

    def test_anchor_and_punch(self):
        self.assertTrue(LINE.startswith("Fridge here, 3am."))
        self.assertTrue(LINE.endswith("hope in bags."))

    def test_grader_style_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            subprocess.run(
                [sys.executable, "-P", "-s",
                 os.path.join(os.path.dirname(__file__), "main.py")],
                cwd="/", env=env, check=True)
            data = open(os.path.join(tmp, "entry.txt"), "rb").read()
            self.assertEqual(data.decode("utf-8"), LINE)
            self.assertEqual(len(data), len(LINE.encode("utf-8")))


if __name__ == "__main__":
    unittest.main()
