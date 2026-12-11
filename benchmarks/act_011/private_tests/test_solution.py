import copy
import unittest
from implementation import parse_fields

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([''], {}), (['a=1;b=2'], {'a': '1', 'b': '2'}), (['a\\=b=c\\;d;x=\\\\'], {'a=b': 'c;d', 'x': '\\'}), ([';a=;a=last;;'], {'a': 'last'}), ([' x = y=z '], {' x ': ' y=z '})]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = parse_fields(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            parse_fields(*['=x'])
        with self.assertRaises(ValueError):
            parse_fields(*['oops'])
        with self.assertRaises(ValueError):
            parse_fields(*['a=x\\'])
        with self.assertRaises(ValueError):
            parse_fields(*['a=\\q'])
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([''], {}))
        first = parse_fields(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(parse_fields(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([''], {}), (['a=1;b=2'], {'a': '1', 'b': '2'}), (['a\\=b=c\\;d;x=\\\\'], {'a=b': 'c;d', 'x': '\\'}), ([';a=;a=last;;'], {'a': 'last'}), ([' x = y=z '], {' x ': ' y=z '})]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(parse_fields(*args))
            self.assertEqual(args, before)
