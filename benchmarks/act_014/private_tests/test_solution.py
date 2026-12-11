import copy
import unittest
from implementation import available_spans

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 0, 10], []), ([[[0, 4], [4, 8], [9, 12]], 2, 10], [[2, 8], [9, 10]]), ([[[-5, -1], [10, 20], [4, 4]], 0, 10], []), ([[[1, 9], [2, 3]], 2, 7], [[2, 7]])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = available_spans(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            available_spans(*[[], 3, 2])
        with self.assertRaises(ValueError):
            available_spans(*[[[4, 2]], 0, 10])
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[], 0, 10], []))
        first = available_spans(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(available_spans(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[], 0, 10], []), ([[[0, 4], [4, 8], [9, 12]], 2, 10], [[2, 8], [9, 10]]), ([[[-5, -1], [10, 20], [4, 4]], 0, 10], []), ([[[1, 9], [2, 3]], 2, 7], [[2, 7]])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(available_spans(*args))
            self.assertEqual(args, before)
