import copy
import unittest
from implementation import fold_updates

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[]], {}), ([[['a', 1], ['a', None], ['b', 0], ['c', False], ['d', []]]], {'b': 0, 'c': False, 'd': []}), ([[['x', None], ['x', {'y': [1]}], ['x', 2]]], {'x': 2})]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = fold_updates(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[]], {}))
        first = fold_updates(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(fold_updates(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[]], {}), ([[['a', 1], ['a', None], ['b', 0], ['c', False], ['d', []]]], {'b': 0, 'c': False, 'd': []}), ([[['x', None], ['x', {'y': [1]}], ['x', 2]]], {'x': 2})]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(fold_updates(*args))
            self.assertEqual(args, before)
