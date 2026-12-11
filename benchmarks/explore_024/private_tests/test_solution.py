import copy
import unittest
from implementation import sparse_update

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{}, []], {}), ([{'a': None, 'b': 0, '_x': 1, 'secret': 2, 'c': []}, ['a', 'b', '_x', 'secret', 'missing', 'c', 'a']], {'a': None, 'b': 0, 'c': []})]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = sparse_update(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([{}, []], {}))
        first = sparse_update(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(sparse_update(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([{}, []], {}), ([{'a': None, 'b': 0, '_x': 1, 'secret': 2, 'c': []}, ['a', 'b', '_x', 'secret', 'missing', 'c', 'a']], {'a': None, 'b': 0, 'c': []})]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(sparse_update(*args))
            self.assertEqual(args, before)
