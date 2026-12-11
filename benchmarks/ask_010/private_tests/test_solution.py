import copy
import unittest
from implementation import late_fee

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([0, 500], 0), ([2, 500], 0), ([3, 500], 500), ([7, 500], 1500), ([4, 0], 0)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = late_fee(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([0, 500], 0))
        first = late_fee(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(late_fee(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([0, 500], 0), ([2, 500], 0), ([3, 500], 500), ([7, 500], 1500), ([4, 0], 0)]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(late_fee(*args))
            self.assertEqual(args, before)
