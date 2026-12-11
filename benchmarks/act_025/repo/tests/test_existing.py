import copy
import unittest
from implementation import pack_records

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 0], [])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = pack_records(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
