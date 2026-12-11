import copy
import unittest
from implementation import alert_minute

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([720], 720), ([419], 420), ([420], 420), ([1319], 1319), ([1320], 1860), ([1440], 1860)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = alert_minute(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([720], 720))
        first = alert_minute(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(alert_minute(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([720], 720), ([419], 420), ([420], 420), ([1319], 1319), ([1320], 1860), ([1440], 1860)]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(alert_minute(*args))
            self.assertEqual(args, before)
