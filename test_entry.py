"""Tests for the Cat's Out-of-Office entry.

Run: python3 test_entry.py
All tests use the standard library only and run main.py as a subprocess
with the same flags the grader uses (python3 -P -s).
"""

import hashlib
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(HERE, "main.py")

EXPECTED_LINE = (
    "Thank you for your email. My human is on vacation, so I am running "
    "the inbox now: your message has been read, sat on, and filed under "
    "the couch. Expect a reply never."
)


def run_entry(out_dir):
    """Run main.py once with MAKEFUN_OUTPUT_DIR set; return entry bytes."""
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out_dir)
    result = subprocess.run(
        [sys.executable, "-P", "-s", MAIN],
        env=env,
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0, f"main.py failed: {result.stderr}"
    with open(os.path.join(out_dir, "entry.txt"), "rb") as handle:
        return handle.read()


class TestEntry(unittest.TestCase):
    def test_determinism(self):
        """Two runs produce byte-identical output."""
        with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
            a = run_entry(first)
            b = run_entry(second)
        self.assertEqual(a, b)
        self.assertEqual(hashlib.sha256(a).hexdigest(),
                         hashlib.sha256(b).hexdigest())

    def test_gate(self):
        """Gate: valid UTF-8, 1-200 chars, not only whitespace, one line."""
        with tempfile.TemporaryDirectory() as out_dir:
            raw = run_entry(out_dir)
        text = raw.decode("utf-8")
        self.assertTrue(1 <= len(text) <= 200, f"length {len(text)}")
        self.assertTrue(text.strip())
        self.assertNotIn("\n", text)
        self.assertEqual(text, EXPECTED_LINE)

    def test_output_path_respected(self):
        """MAKEFUN_OUTPUT_DIR is honoured; default is /output."""
        with tempfile.TemporaryDirectory() as out_dir:
            run_entry(out_dir)
            self.assertTrue(os.path.isfile(os.path.join(out_dir, "entry.txt")))
        self.assertNotIn("MAKEFUN_OUTPUT_DIR", os.environ)


if __name__ == "__main__":
    unittest.main(verbosity=2)
