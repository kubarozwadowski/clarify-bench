import copy
import unittest
from implementation import search_documents

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 't', ''], [])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = search_documents(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
