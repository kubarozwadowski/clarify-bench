import copy
import unittest
from implementation import resolve_pointer

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{'a': [{'x': 2}]}, '/a/0/x'], 2), ([{'~1': 3, '/': 4}, '/~01'], 3), ([{'': {'a/b': 5}}, '//a~1b'], 5), ([{'x': [1]}, ''], {'x': [1]})]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = resolve_pointer(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_invalid_inputs(self):
        with self.assertRaises(KeyError):
            resolve_pointer(*[[1], '/01'])
        with self.assertRaises(ValueError):
            resolve_pointer(*[{}, 'x'])
        with self.assertRaises(ValueError):
            resolve_pointer(*[{}, '/~2'])
        with self.assertRaises(KeyError):
            resolve_pointer(*[[1], '/9'])
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([{'a': [{'x': 2}]}, '/a/0/x'], 2))
        first = resolve_pointer(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(resolve_pointer(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([{'a': [{'x': 2}]}, '/a/0/x'], 2), ([{'~1': 3, '/': 4}, '/~01'], 3), ([{'': {'a/b': 5}}, '//a~1b'], 5), ([{'x': [1]}, ''], {'x': [1]})]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(resolve_pointer(*args))
            self.assertEqual(args, before)
