import copy
import unittest
from implementation import timeout_for

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{}, 'api'], 15), ([{'api': 0, '*': 40}, 'api'], 0), ([{'api': None}, 'api'], None), ([{'*': 999}, 'batch'], 300), ([{'api': -2}, 'api'], 0), ([{}, 'batch'], 60)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = timeout_for(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([{}, 'api'], 15))
        first = timeout_for(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(timeout_for(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([{}, 'api'], 15), ([{'api': 0, '*': 40}, 'api'], 0), ([{'api': None}, 'api'], None), ([{'*': 999}, 'batch'], 300), ([{'api': -2}, 'api'], 0), ([{}, 'batch'], 60)]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(timeout_for(*args))
            self.assertEqual(args, before)
