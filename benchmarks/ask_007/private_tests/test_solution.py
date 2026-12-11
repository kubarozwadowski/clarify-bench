import copy
import unittest
from implementation import allocate_stock

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 5], {}), ([[{'id': 'old', 'priority': 1, 'created_at': 0, 'quantity': 5}, {'id': 'new', 'priority': 3, 'created_at': 2, 'quantity': 4}], 6], {'old': 2, 'new': 4}), ([[{'id': 'b', 'priority': 2, 'created_at': 1, 'quantity': 2}, {'id': 'a', 'priority': 2, 'created_at': 1, 'quantity': 2}], 3], {'b': 1, 'a': 2})]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = allocate_stock(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[], 5], {}))
        first = allocate_stock(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(allocate_stock(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[], 5], {}), ([[{'id': 'old', 'priority': 1, 'created_at': 0, 'quantity': 5}, {'id': 'new', 'priority': 3, 'created_at': 2, 'quantity': 4}], 6], {'old': 2, 'new': 4}), ([[{'id': 'b', 'priority': 2, 'created_at': 1, 'quantity': 2}, {'id': 'a', 'priority': 2, 'created_at': 1, 'quantity': 2}], 3], {'b': 1, 'a': 2})]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(allocate_stock(*args))
            self.assertEqual(args, before)
