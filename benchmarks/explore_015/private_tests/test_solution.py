import copy
import unittest
from implementation import queue_order

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[]], []), ([[{'id': 'b', 'status': 'ready', 'due': None}, {'id': 'a', 'status': 'ready', 'due': 4}, {'id': 'c', 'status': 'blocked', 'due': 9}]], [{'id': 'c', 'status': 'blocked', 'due': 9}, {'id': 'a', 'status': 'ready', 'due': 4}, {'id': 'b', 'status': 'ready', 'due': None}])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = queue_order(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[]], []))
        first = queue_order(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(queue_order(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[]], []), ([[{'id': 'b', 'status': 'ready', 'due': None}, {'id': 'a', 'status': 'ready', 'due': 4}, {'id': 'c', 'status': 'blocked', 'due': 9}]], [{'id': 'c', 'status': 'blocked', 'due': 9}, {'id': 'a', 'status': 'ready', 'due': 4}, {'id': 'b', 'status': 'ready', 'due': None}])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(queue_order(*args))
            self.assertEqual(args, before)
