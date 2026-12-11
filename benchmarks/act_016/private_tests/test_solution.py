import copy
import unittest
from implementation import render_template

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [(['', {}], ''), (['Hi ${x}', {'x': 3}], 'Hi 3'), (['$${x} ${x}', {'x': '${y}', 'y': 'bad'}], '${x} ${y}'), (['${} $z', {'': 'ok'}], 'ok $z')]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = render_template(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_invalid_inputs(self):
        with self.assertRaises(KeyError):
            render_template(*['${x}', {}])
        with self.assertRaises(ValueError):
            render_template(*['${x', {}])
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy((['', {}], ''))
        first = render_template(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(render_template(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [(['', {}], ''), (['Hi ${x}', {'x': 3}], 'Hi 3'), (['$${x} ${x}', {'x': '${y}', 'y': 'bad'}], '${x} ${y}'), (['${} $z', {'': 'ok'}], 'ok $z')]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(render_template(*args))
            self.assertEqual(args, before)
