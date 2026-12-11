import copy
import unittest
from implementation import allocate_cents

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([0, [1, 2]], [0, 0])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = allocate_cents(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
