import copy
import unittest
from implementation import dependency_order

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{}], []), ([{'z': [], 'a': ['z'], 'b': []}], ['b', 'z', 'a']), ([{'b': [], 'a': ['b', 'b'], 'c': []}], ['b', 'a', 'c']), ([{'a': [], 'b': ['a'], 'c': ['b']}], ['a', 'b', 'c'])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = dependency_order(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            dependency_order(*[{'a': ['a']}])
        with self.assertRaises(ValueError):
            dependency_order(*[{'a': ['b'], 'b': ['a']}])
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([{}], []))
        first = dependency_order(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(dependency_order(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([{}], []), ([{'z': [], 'a': ['z'], 'b': []}], ['b', 'z', 'a']), ([{'b': [], 'a': ['b', 'b'], 'c': []}], ['b', 'a', 'c']), ([{'a': [], 'b': ['a'], 'c': ['b']}], ['a', 'b', 'c'])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(dependency_order(*args))
            self.assertEqual(args, before)
