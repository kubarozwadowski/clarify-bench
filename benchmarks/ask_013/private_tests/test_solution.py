import copy
import unittest
from implementation import digest_groups

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[]], []), ([[{'id': 'a', 'user': 'u', 'day': 'd', 'channel': 'email'}, {'id': 'b', 'user': 'u', 'day': 'd', 'channel': 'push'}, {'id': 'c', 'user': 'v', 'day': 'd', 'channel': 'email'}, {'id': 'd', 'user': 'u', 'day': 'e', 'channel': 'email'}]], [['a', 'b'], ['c'], ['d']])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = digest_groups(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[]], []))
        first = digest_groups(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(digest_groups(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[]], []), ([[{'id': 'a', 'user': 'u', 'day': 'd', 'channel': 'email'}, {'id': 'b', 'user': 'u', 'day': 'd', 'channel': 'push'}, {'id': 'c', 'user': 'v', 'day': 'd', 'channel': 'email'}, {'id': 'd', 'user': 'u', 'day': 'e', 'channel': 'email'}]], [['a', 'b'], ['c'], ['d']])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(digest_groups(*args))
            self.assertEqual(args, before)
