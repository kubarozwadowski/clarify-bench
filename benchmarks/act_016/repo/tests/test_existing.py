import copy
import unittest
from implementation import render_template

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [(['', {}], '')]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = render_template(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
