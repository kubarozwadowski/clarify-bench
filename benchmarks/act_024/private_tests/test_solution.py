import copy
import unittest
from implementation import normalize_path

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([''], ''), (['a//b/../c/'], 'a/c'), (['a/..'], ''), (['a\\b/./c'], 'a\\b/c')]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = normalize_path(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            normalize_path(*['../a'])
        with self.assertRaises(ValueError):
            normalize_path(*['a/../../b'])
        with self.assertRaises(ValueError):
            normalize_path(*['/a'])
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([''], ''))
        first = normalize_path(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(normalize_path(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([''], ''), (['a//b/../c/'], 'a/c'), (['a/..'], ''), (['a\\b/./c'], 'a\\b/c')]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(normalize_path(*args))
            self.assertEqual(args, before)
