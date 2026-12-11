import copy
import unittest
from implementation import archive_folder

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 'x'], [])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = archive_folder(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
