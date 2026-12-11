import copy
import unittest
from implementation import archive_folder

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 'x'], []), ([[{'id': 'c', 'parent': 'b', 'archived': False}, {'id': 'b', 'parent': 'a', 'archived': True}, {'id': 'a', 'parent': None, 'archived': False}, {'id': 'z', 'parent': None, 'archived': False}], 'a'], [{'id': 'c', 'parent': 'b', 'archived': True}, {'id': 'b', 'parent': 'a', 'archived': True}, {'id': 'a', 'parent': None, 'archived': True}, {'id': 'z', 'parent': None, 'archived': False}])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = archive_folder(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[], 'x'], []))
        first = archive_folder(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(archive_folder(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[], 'x'], []), ([[{'id': 'c', 'parent': 'b', 'archived': False}, {'id': 'b', 'parent': 'a', 'archived': True}, {'id': 'a', 'parent': None, 'archived': False}, {'id': 'z', 'parent': None, 'archived': False}], 'a'], [{'id': 'c', 'parent': 'b', 'archived': True}, {'id': 'b', 'parent': 'a', 'archived': True}, {'id': 'a', 'parent': None, 'archived': True}, {'id': 'z', 'parent': None, 'archived': False}])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(archive_folder(*args))
            self.assertEqual(args, before)
