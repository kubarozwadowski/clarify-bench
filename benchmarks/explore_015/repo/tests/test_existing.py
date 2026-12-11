import copy
import unittest
from implementation import queue_order

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[]], [])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = queue_order(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
