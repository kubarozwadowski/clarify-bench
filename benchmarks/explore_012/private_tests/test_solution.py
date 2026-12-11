import copy
import unittest
from implementation import account_key

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [(['a@example.test'], 'a@example.test'), (['Ada@EXAMPLE.TEST'], 'Ada@example.test'), (['X@bücher.test'], 'X@xn--bcher-kva.test')]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = account_key(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            account_key(*[' x@y.test'])
        with self.assertRaises(ValueError):
            account_key(*['x@@y'])
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy((['a@example.test'], 'a@example.test'))
        first = account_key(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(account_key(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [(['a@example.test'], 'a@example.test'), (['Ada@EXAMPLE.TEST'], 'Ada@example.test'), (['X@bücher.test'], 'X@xn--bcher-kva.test')]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(account_key(*args))
            self.assertEqual(args, before)
