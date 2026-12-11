import copy
import unittest
from implementation import account_key

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [(['a@example.test'], 'a@example.test')]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = account_key(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
