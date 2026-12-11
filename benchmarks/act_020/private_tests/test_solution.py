import copy
import unittest
from implementation import coalesce_segments

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[]], []), ([[[0, 1, 'a'], [1, 2, 'a'], [3, 4, 'a']]], [[0, 2, 'a'], [3, 4, 'a']]), ([[[0, 1, {'x': 1}], [1, 2, {'x': 1}], [2, 3, {'x': 2}]]], [[0, 2, {'x': 1}], [2, 3, {'x': 2}]])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = coalesce_segments(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[]], []))
        first = coalesce_segments(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(coalesce_segments(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[]], []), ([[[0, 1, 'a'], [1, 2, 'a'], [3, 4, 'a']]], [[0, 2, 'a'], [3, 4, 'a']]), ([[[0, 1, {'x': 1}], [1, 2, {'x': 1}], [2, 3, {'x': 2}]]], [[0, 2, {'x': 1}], [2, 3, {'x': 2}]])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(coalesce_segments(*args))
            self.assertEqual(args, before)
