import copy
import unittest
from implementation import conflict_response

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [(['doc', 3, None], [409, {'error': {'kind': 'conflict', 'resource': 'doc', 'key': '3'}}])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = conflict_response(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
