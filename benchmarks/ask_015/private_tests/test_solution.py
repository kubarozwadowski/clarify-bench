import copy
import unittest
from implementation import refund_total

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 100, []], 0), ([[100, 200], 50, [0]], 100), ([[100, 200], 50, [1, 0]], 350), ([[0], 50, []], 0), ([[0], 50, [0]], 50)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = refund_total(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[], 100, []], 0))
        first = refund_total(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(refund_total(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[], 100, []], 0), ([[100, 200], 50, [0]], 100), ([[100, 200], 50, [1, 0]], 350), ([[0], 50, []], 0), ([[0], 50, [0]], 50)]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(refund_total(*args))
            self.assertEqual(args, before)
