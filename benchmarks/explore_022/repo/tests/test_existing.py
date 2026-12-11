import copy
import unittest
from implementation import retry_queue

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 1], [])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = retry_queue(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
