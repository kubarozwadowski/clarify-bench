import copy
import unittest
from implementation import escape_like

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([''], ''), (['abc'], 'abc'), (['a%b_c\\d'], 'a\\%b\\_c\\\\d'), (['%_'], '\\%\\_')]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = escape_like(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([''], ''))
        first = escape_like(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(escape_like(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([''], ''), (['abc'], 'abc'), (['a%b_c\\d'], 'a\\%b\\_c\\\\d'), (['%_'], '\\%\\_')]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(escape_like(*args))
            self.assertEqual(args, before)
