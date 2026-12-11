import copy
import unittest
from implementation import audit_view

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{}], {'public': {}, 'restricted': {}})]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = audit_view(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
