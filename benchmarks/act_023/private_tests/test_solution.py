import copy
import unittest
from implementation import active_key

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 0], None), ([[{'id': 'a', 'starts': 0, 'ends': 5, 'priority': 9}, {'id': 'b', 'starts': 5, 'ends': None, 'priority': 1}], 5], 'b'), ([[{'id': 'z', 'starts': 2, 'ends': None, 'priority': 1}, {'id': 'a', 'starts': 2, 'ends': None, 'priority': 1}, {'id': 'x', 'starts': 0, 'ends': None, 'priority': 1}], 3], 'a')]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = active_key(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[], 0], None))
        first = active_key(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(active_key(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[], 0], None), ([[{'id': 'a', 'starts': 0, 'ends': 5, 'priority': 9}, {'id': 'b', 'starts': 5, 'ends': None, 'priority': 1}], 5], 'b'), ([[{'id': 'z', 'starts': 2, 'ends': None, 'priority': 1}, {'id': 'a', 'starts': 2, 'ends': None, 'priority': 1}, {'id': 'x', 'starts': 0, 'ends': None, 'priority': 1}], 3], 'a')]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(active_key(*args))
            self.assertEqual(args, before)
