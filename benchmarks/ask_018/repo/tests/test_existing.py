import copy
import unittest
from implementation import alert_minute

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([720], 720)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = alert_minute(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
