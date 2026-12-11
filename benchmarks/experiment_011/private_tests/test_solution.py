import copy
import unittest
from implementation import adapt

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{'start': 0, 'end': 5, 'records': []}], []), ([{'start': 0, 'end': 5, 'records': [{'id': 'a', 'at': 0}, {'id': 'b', 'at': 5}, {'id': 'c', 'at': 3}, {'id': 'd', 'at': 6}]}], ['b', 'c']), ([{'start': 2, 'end': 2, 'records': [{'id': 'a', 'at': 2}]}], []), ([{'start': -3, 'end': 0, 'records': [{'id': 'a', 'at': -2}, {'id': 'b', 'at': 0}]}], ['a', 'b'])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = adapt(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([{'start': 0, 'end': 5, 'records': []}], []))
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
        for original_args, _ in [([{'start': 0, 'end': 5, 'records': []}], []), ([{'start': 0, 'end': 5, 'records': [{'id': 'a', 'at': 0}, {'id': 'b', 'at': 5}, {'id': 'c', 'at': 3}, {'id': 'd', 'at': 6}]}], ['b', 'c']), ([{'start': 2, 'end': 2, 'records': [{'id': 'a', 'at': 2}]}], []), ([{'start': -3, 'end': 0, 'records': [{'id': 'a', 'at': -2}, {'id': 'b', 'at': 0}]}], ['a', 'b'])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(adapt(*args))
            self.assertEqual(args, before)
