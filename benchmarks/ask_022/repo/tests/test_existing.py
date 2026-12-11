import copy
import unittest
from implementation import sync_record

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{'version': 1}, {'version': 2}], {'version': 2})]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = sync_record(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
