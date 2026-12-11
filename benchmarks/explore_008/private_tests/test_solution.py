import copy
import unittest
from implementation import object_path

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [(['t', []], 'v3/t'), (['a/b', ['x y', '..', '']], 'v3/a%2Fb/x%20y/../'), (['é', ['a:b', '%']], 'v3/%C3%A9/a%3Ab/%25')]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = object_path(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy((['t', []], 'v3/t'))
        first = object_path(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(object_path(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [(['t', []], 'v3/t'), (['a/b', ['x y', '..', '']], 'v3/a%2Fb/x%20y/../'), (['é', ['a:b', '%']], 'v3/%C3%A9/a%3Ab/%25')]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(object_path(*args))
            self.assertEqual(args, before)
