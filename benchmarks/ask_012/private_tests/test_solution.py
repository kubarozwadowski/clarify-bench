import copy
import unittest
from implementation import waitlist_order

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[]], []), ([[{'id': 'a', 'joined_at': 1, 'member': False}, {'id': 'c', 'joined_at': 3, 'member': True}, {'id': 'b', 'joined_at': 3, 'member': True}]], ['b', 'c', 'a'])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = waitlist_order(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[]], []))
        first = waitlist_order(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(waitlist_order(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[]], []), ([[{'id': 'a', 'joined_at': 1, 'member': False}, {'id': 'c', 'joined_at': 3, 'member': True}, {'id': 'b', 'joined_at': 3, 'member': True}]], ['b', 'c', 'a'])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(waitlist_order(*args))
            self.assertEqual(args, before)
