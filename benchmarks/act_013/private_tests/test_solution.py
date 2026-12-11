import copy
import unittest
from implementation import snapshot

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 3], {}), ([[{'id': 'a', 'revision': 1, 'deleted': False, 'value': 4}, {'id': 'a', 'revision': 2, 'deleted': True, 'value': None}], 2], {}), ([[{'id': 'a', 'revision': 3, 'deleted': False, 'value': 8}, {'id': 'a', 'revision': 1, 'deleted': False, 'value': 2}], 3], {'a': 8}), ([[{'id': 'a', 'revision': 1, 'deleted': False, 'value': 1}, {'id': 'a', 'revision': 1, 'deleted': False, 'value': None}], 1], {'a': None})]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = snapshot(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[], 3], {}))
        first = snapshot(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(snapshot(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[], 3], {}), ([[{'id': 'a', 'revision': 1, 'deleted': False, 'value': 4}, {'id': 'a', 'revision': 2, 'deleted': True, 'value': None}], 2], {}), ([[{'id': 'a', 'revision': 3, 'deleted': False, 'value': 8}, {'id': 'a', 'revision': 1, 'deleted': False, 'value': 2}], 3], {'a': 8}), ([[{'id': 'a', 'revision': 1, 'deleted': False, 'value': 1}, {'id': 'a', 'revision': 1, 'deleted': False, 'value': None}], 1], {'a': None})]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(snapshot(*args))
            self.assertEqual(args, before)
