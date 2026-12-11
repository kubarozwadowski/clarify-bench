import copy
import unittest
from implementation import missing_sequences

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[1, 2, 3], 1, 3], []), ([[1, 1, 3, 8], 1, 4], [2, 4]), ([[], -2, 1], [-2, -1, 0, 1]), ([[], 0, 0], [0])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = missing_sequences(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            missing_sequences(*[[], 2, 1])
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[1, 2, 3], 1, 3], []))
        first = missing_sequences(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(missing_sequences(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[1, 2, 3], 1, 3], []), ([[1, 1, 3, 8], 1, 4], [2, 4]), ([[], -2, 1], [-2, -1, 0, 1]), ([[], 0, 0], [0])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(missing_sequences(*args))
            self.assertEqual(args, before)
