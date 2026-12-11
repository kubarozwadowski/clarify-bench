import copy
import unittest
from implementation import resolve_pointer

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{'a': [{'x': 2}]}, '/a/0/x'], 2)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = resolve_pointer(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
