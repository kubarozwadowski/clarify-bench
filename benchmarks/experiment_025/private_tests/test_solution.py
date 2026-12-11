import copy
import unittest
from implementation import adapt

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[]], []), ([[-6, -5, -1, 0, 1, 5, 6, 10]], [[-10, 2], [-5, 2], [0, 2], [5, 2]]), ([[0]], [[-5, 1]]), ([[2, 2, 9]], [[0, 2], [5, 1]])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = adapt(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[]], []))
        first = adapt(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(adapt(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[]], []), ([[-6, -5, -1, 0, 1, 5, 6, 10]], [[-10, 2], [-5, 2], [0, 2], [5, 2]]), ([[0]], [[-5, 1]]), ([[2, 2, 9]], [[0, 2], [5, 1]])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(adapt(*args))
            self.assertEqual(args, before)
