import copy
import unittest
from implementation import dedupe_events

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[]], []), ([[{'id': 'b', 'v': 1}, {'id': 'a', 'v': 2}, {'id': 'b', 'v': None}]], [{'id': 'b', 'v': None}, {'id': 'a', 'v': 2}])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = dedupe_events(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[]], []))
        first = dedupe_events(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(dedupe_events(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[]], []), ([[{'id': 'b', 'v': 1}, {'id': 'a', 'v': 2}, {'id': 'b', 'v': None}]], [{'id': 'b', 'v': None}, {'id': 'a', 'v': 2}])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(dedupe_events(*args))
            self.assertEqual(args, before)
