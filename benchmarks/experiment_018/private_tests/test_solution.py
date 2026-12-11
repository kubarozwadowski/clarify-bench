import copy
import unittest
from implementation import adapt

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{'numbers': [], 'percentile': 50}], None), ([{'numbers': [10, 0], 'percentile': 25}], 2.5), ([{'numbers': [0, 10, 20, 30], 'percentile': 50}], 15), ([{'numbers': [9], 'percentile': 0}], 9), ([{'numbers': [-10, 10], 'percentile': 100}], 10)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = adapt(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([{'numbers': [], 'percentile': 50}], None))
        first = adapt(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(adapt(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([{'numbers': [], 'percentile': 50}], None), ([{'numbers': [10, 0], 'percentile': 25}], 2.5), ([{'numbers': [0, 10, 20, 30], 'percentile': 50}], 15), ([{'numbers': [9], 'percentile': 0}], 9), ([{'numbers': [-10, 10], 'percentile': 100}], 10)]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(adapt(*args))
            self.assertEqual(args, before)
