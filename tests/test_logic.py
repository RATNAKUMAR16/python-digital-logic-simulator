import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from logic import gate, truth_table

class LogicTests(unittest.TestCase):
    def test_truth_tables(self):
        self.assertEqual([row[-1] for row in truth_table("XOR")], [0, 1, 1, 0])
        self.assertEqual(truth_table("NOT"), [(0, 1), (1, 0)])
    def test_validation(self):
        with self.assertRaises(ValueError): gate("AND", True, 0)
        with self.assertRaises(ValueError): gate("AND", 0)

if __name__ == "__main__": unittest.main()
