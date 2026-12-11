import copy
import unittest
from implementation import ledger_totals

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[]], [])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = ledger_totals(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
