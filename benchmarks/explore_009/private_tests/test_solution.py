import copy
import unittest
from implementation import visible_resources

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 't', 0], []), ([[{'id': 1, 'tenant': 't', 'expires_at': 5}, {'id': 2, 'tenant': 't', 'deleted_at': ''}, {'id': 3, 'tenant': 'x'}, {'id': 4, 'tenant': 't', 'expires_at': None}], 't', 5], [{'id': 4, 'tenant': 't', 'expires_at': None}]), ([[{'id': 1, 'tenant': 't', 'expires_at': 0}], 't', -1], [{'id': 1, 'tenant': 't', 'expires_at': 0}])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = visible_resources(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[], 't', 0], []))
        first = visible_resources(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(visible_resources(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[], 't', 0], []), ([[{'id': 1, 'tenant': 't', 'expires_at': 5}, {'id': 2, 'tenant': 't', 'deleted_at': ''}, {'id': 3, 'tenant': 'x'}, {'id': 4, 'tenant': 't', 'expires_at': None}], 't', 5], [{'id': 4, 'tenant': 't', 'expires_at': None}]), ([[{'id': 1, 'tenant': 't', 'expires_at': 0}], 't', -1], [{'id': 1, 'tenant': 't', 'expires_at': 0}])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(visible_resources(*args))
            self.assertEqual(args, before)
