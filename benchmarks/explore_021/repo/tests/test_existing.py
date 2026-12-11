import copy
import unittest
from implementation import route_for

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [(['us-east', {}], 'offline')]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = route_for(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
