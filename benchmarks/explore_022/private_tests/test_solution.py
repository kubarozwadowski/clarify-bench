import copy
import unittest
from implementation import retry_queue

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 1], []), ([[{'id': 'b', 'status': 429, 'attempts': 3, 'next_at': 5}, {'id': 'a', 'status': 500, 'attempts': 0, 'next_at': 1}, {'id': 'c', 'status': 503, 'attempts': 4, 'next_at': 1}], 5], [{'id': 'b', 'status': 429, 'attempts': 3, 'next_at': 5}])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = retry_queue(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[], 1], []))
        first = retry_queue(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(retry_queue(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[], 1], []), ([[{'id': 'b', 'status': 429, 'attempts': 3, 'next_at': 5}, {'id': 'a', 'status': 500, 'attempts': 0, 'next_at': 1}, {'id': 'c', 'status': 503, 'attempts': 4, 'next_at': 1}], 5], [{'id': 'b', 'status': 429, 'attempts': 3, 'next_at': 5}])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(retry_queue(*args))
            self.assertEqual(args, before)
