import copy
import unittest
from implementation import adapt

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{'start': 2, 'stop': 1, 'step': 1}], []), ([{'start': 1, 'stop': 5, 'step': 2}], [1, 3]), ([{'start': 5, 'stop': 1, 'step': -2}], [5, 3]), ([{'start': 0, 'stop': 0, 'step': 1}], []), ([{'start': 0, 'stop': 5, 'step': 2}], [0, 2, 4])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = adapt(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([{'start': 2, 'stop': 1, 'step': 1}], []))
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
        for original_args, _ in [([{'start': 2, 'stop': 1, 'step': 1}], []), ([{'start': 1, 'stop': 5, 'step': 2}], [1, 3]), ([{'start': 5, 'stop': 1, 'step': -2}], [5, 3]), ([{'start': 0, 'stop': 0, 'step': 1}], []), ([{'start': 0, 'stop': 5, 'step': 2}], [0, 2, 4])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(adapt(*args))
            self.assertEqual(args, before)
