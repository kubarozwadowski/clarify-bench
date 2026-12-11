import copy
import unittest
from implementation import localized_value

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{}, 'fr'], None)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = localized_value(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
