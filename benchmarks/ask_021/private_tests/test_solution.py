import copy
import unittest
from implementation import contest_ranks

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{}], {}), ([{'a': 8, 'b': 8, 'c': 3, 'd': -1}], {'a': 1, 'b': 1, 'c': 2, 'd': 3}), ([{'a': 0}], {'a': 1})]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = contest_ranks(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([{}], {}))
        first = contest_ranks(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(contest_ranks(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([{}], {}), ([{'a': 8, 'b': 8, 'c': 3, 'd': -1}], {'a': 1, 'b': 1, 'c': 2, 'd': 3}), ([{'a': 0}], {'a': 1})]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(contest_ranks(*args))
            self.assertEqual(args, before)
