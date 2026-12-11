import copy
import unittest
from implementation import merge_intervals

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[]], []), ([[[4, 7], [1, 3], [3, 5]]], [[1, 7]]), ([[[1, 9], [2, 4], [9, 9]]], [[1, 9]]), ([[[0, 0], [-3, -1], [-1, 0], [8, 9]]], [[-3, 0], [8, 9]]), ([[[2, 3], [2, 3]]], [[2, 3]])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = merge_intervals(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[]], []))
        first = merge_intervals(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(merge_intervals(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[]], []), ([[[4, 7], [1, 3], [3, 5]]], [[1, 7]]), ([[[1, 9], [2, 4], [9, 9]]], [[1, 9]]), ([[[0, 0], [-3, -1], [-1, 0], [8, 9]]], [[-3, 0], [8, 9]]), ([[[2, 3], [2, 3]]], [[2, 3]])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(merge_intervals(*args))
            self.assertEqual(args, before)
