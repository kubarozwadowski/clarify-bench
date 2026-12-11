import copy
import unittest
from implementation import conflict_response

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [(['doc', 3, None], [409, {'error': {'kind': 'conflict', 'resource': 'doc', 'key': '3'}}]), (['doc', 'x', 0], [409, {'error': {'kind': 'conflict', 'resource': 'doc', 'key': 'x', 'current_version': 0}}]), (['team', 'y', 8], [409, {'error': {'kind': 'conflict', 'resource': 'team', 'key': 'y', 'current_version': 8}}])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = conflict_response(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy((['doc', 3, None], [409, {'error': {'kind': 'conflict', 'resource': 'doc', 'key': '3'}}]))
        first = conflict_response(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(conflict_response(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [(['doc', 3, None], [409, {'error': {'kind': 'conflict', 'resource': 'doc', 'key': '3'}}]), (['doc', 'x', 0], [409, {'error': {'kind': 'conflict', 'resource': 'doc', 'key': 'x', 'current_version': 0}}]), (['team', 'y', 8], [409, {'error': {'kind': 'conflict', 'resource': 'team', 'key': 'y', 'current_version': 8}}])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(conflict_response(*args))
            self.assertEqual(args, before)
