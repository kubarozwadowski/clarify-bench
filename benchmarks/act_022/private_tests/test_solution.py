import copy
import unittest
from implementation import covering_prefix

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 0], 0), ([[0, 3, 0, 4], 3], 2), ([[0, 3, 0, 4], 4], 4), ([[1, 2], 4], None), ([[], 1], None), ([[5], -3], 0)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = covering_prefix(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[], 0], 0))
        first = covering_prefix(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(covering_prefix(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[], 0], 0), ([[0, 3, 0, 4], 3], 2), ([[0, 3, 0, 4], 4], 4), ([[1, 2], 4], None), ([[], 1], None), ([[5], -3], 0)]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(covering_prefix(*args))
            self.assertEqual(args, before)
