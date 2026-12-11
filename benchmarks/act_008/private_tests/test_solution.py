import copy
import unittest
from implementation import apply_patch

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{}, {}], {}), ([{'a': 1, 'b': 2}, {'a': None}], {'a': None, 'b': 2}), ([{'a': {'x': 1}}, {'a': {'y': [2]}}], {'a': {'y': [2]}})]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = apply_patch(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            apply_patch(*[{'a': 1}, {'a': 2, 'x': 3}])
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([{}, {}], {}))
        first = apply_patch(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(apply_patch(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([{}, {}], {}), ([{'a': 1, 'b': 2}, {'a': None}], {'a': None, 'b': 2}), ([{'a': {'x': 1}}, {'a': {'y': [2]}}], {'a': {'y': [2]}})]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(apply_patch(*args))
            self.assertEqual(args, before)
