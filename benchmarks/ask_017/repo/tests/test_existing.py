import copy
import unittest
from implementation import delivery_address

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{'shipping': {'city': 'A'}}], {'city': 'A'})]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = delivery_address(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
