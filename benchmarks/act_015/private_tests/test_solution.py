import copy
import unittest
from implementation import rank_players

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[]], []), ([[{'id': 'b', 'score': 9}, {'id': 'a', 'score': 9}, {'id': 'c', 'score': 1}]], [{'id': 'a', 'score': 9, 'rank': 1}, {'id': 'b', 'score': 9, 'rank': 1}, {'id': 'c', 'score': 1, 'rank': 3}]), ([[{'id': 'z', 'score': -2}]], [{'id': 'z', 'score': -2, 'rank': 1}])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = rank_players(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[]], []))
        first = rank_players(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(rank_players(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[]], []), ([[{'id': 'b', 'score': 9}, {'id': 'a', 'score': 9}, {'id': 'c', 'score': 1}]], [{'id': 'a', 'score': 9, 'rank': 1}, {'id': 'b', 'score': 9, 'rank': 1}, {'id': 'c', 'score': 1, 'rank': 3}]), ([[{'id': 'z', 'score': -2}]], [{'id': 'z', 'score': -2, 'rank': 1}])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(rank_players(*args))
            self.assertEqual(args, before)
