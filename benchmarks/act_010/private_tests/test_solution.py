import copy
import unittest
from implementation import allocate_cents

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([0, [1, 2]], [0, 0]), ([10, [1, 1, 1]], [4, 3, 3]), ([7, [0, 2, 1]], [0, 5, 2]), ([2, [1, 1, 1, 1]], [1, 1, 0, 0]), ([100000000000000001, [1, 1]], [50000000000000001, 50000000000000000])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = allocate_cents(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            allocate_cents(*[-1, [1]])
        with self.assertRaises(ValueError):
            allocate_cents(*[2, []])
        with self.assertRaises(ValueError):
            allocate_cents(*[2, [0, 0]])
        with self.assertRaises(ValueError):
            allocate_cents(*[2, [1, -1]])
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([0, [1, 2]], [0, 0]))
        first = allocate_cents(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(allocate_cents(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([0, [1, 2]], [0, 0]), ([10, [1, 1, 1]], [4, 3, 3]), ([7, [0, 2, 1]], [0, 5, 2]), ([2, [1, 1, 1, 1]], [1, 1, 0, 0]), ([100000000000000001, [1, 1]], [50000000000000001, 50000000000000000])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(allocate_cents(*args))
            self.assertEqual(args, before)
