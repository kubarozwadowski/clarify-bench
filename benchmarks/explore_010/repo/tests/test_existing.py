import copy
import unittest
from implementation import event_envelope

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{'id': 7, 'type': 'x', 'payload': {}}], {'id': '000007', 'type': 'x', 'payload': {}})]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = event_envelope(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
