import copy
import unittest
from implementation import survey_average

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[]], None)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = survey_average(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
