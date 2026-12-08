import unittest
from tracker import add, stats, load
from pathlib import Path
from tempfile import TemporaryDirectory

class TrackerTests(unittest.TestCase):
    def test_totals(self):
        entries = []
        add(entries, 'Math', 30)
        add(entries, 'Math', 15)
        self.assertEqual(stats(entries), {'Math': 45})
    def test_invalid(self):
        with self.assertRaises(ValueError):
            add([], 'Math', 0)
    def test_missing_file(self):
        with TemporaryDirectory() as folder:
            self.assertEqual(load(Path(folder) / 'missing.json'), [])
