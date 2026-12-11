import copy
import unittest
from implementation import display_amount

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([125, 'USD'], '1.25'), ([-1, 'KWD'], '-0.001'), ([500, 'JPY'], '500'), ([100000000000000001, 'USD'], '1000000000000000.01'), ([0, 'KWD'], '0.000')]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = display_amount(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_invalid_inputs(self):
        with self.assertRaises(KeyError):
            display_amount(*[1, 'ZZZ'])
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([125, 'USD'], '1.25'))
        first = display_amount(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(display_amount(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([125, 'USD'], '1.25'), ([-1, 'KWD'], '-0.001'), ([500, 'JPY'], '500'), ([100000000000000001, 'USD'], '1000000000000000.01'), ([0, 'KWD'], '0.000')]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(display_amount(*args))
            self.assertEqual(args, before)
