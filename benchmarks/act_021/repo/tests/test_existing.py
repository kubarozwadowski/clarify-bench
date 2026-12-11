import copy
import unittest
from implementation import escape_like

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([''], '')]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = escape_like(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
