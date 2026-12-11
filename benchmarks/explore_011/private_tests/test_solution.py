import copy
import unittest
from implementation import permissions_for

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[]], []), ([['suspended', 'owner']], ['read']), ([['owner', 'readonly']], ['delete', 'read']), ([['unknown', 'editor', 'editor']], ['read', 'write'])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = permissions_for(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[]], []))
        first = permissions_for(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(permissions_for(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[]], []), ([['suspended', 'owner']], ['read']), ([['owner', 'readonly']], ['delete', 'read']), ([['unknown', 'editor', 'editor']], ['read', 'write'])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(permissions_for(*args))
            self.assertEqual(args, before)
