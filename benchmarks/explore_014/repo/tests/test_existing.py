import copy
import unittest
from implementation import cache_tags

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [(['t', 'doc', []], ['cache:v4:t:doc'])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = cache_tags(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
