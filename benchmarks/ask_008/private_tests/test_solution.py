import copy
import unittest
from implementation import expired_records

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 100], []), ([[{'id': 'a', 'created_day': 70, 'legal_hold': False}, {'id': 'b', 'created_day': 69, 'legal_hold': True}, {'id': 'c', 'created_day': 71, 'legal_hold': False}, {'id': 'd', 'created_day': 68, 'legal_hold': False}], 100], ['a', 'd'])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = expired_records(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[], 100], []))
        first = expired_records(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(expired_records(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[], 100], []), ([[{'id': 'a', 'created_day': 70, 'legal_hold': False}, {'id': 'b', 'created_day': 69, 'legal_hold': True}, {'id': 'c', 'created_day': 71, 'legal_hold': False}, {'id': 'd', 'created_day': 68, 'legal_hold': False}], 100], ['a', 'd'])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(expired_records(*args))
            self.assertEqual(args, before)
