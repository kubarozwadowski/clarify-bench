import copy
import unittest
from implementation import can_preview

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{'tenant': 't', 'owner': 'a', 'published': True, 'shared_with': []}, {'tenant': 't', 'id': 'b'}], True)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = can_preview(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
