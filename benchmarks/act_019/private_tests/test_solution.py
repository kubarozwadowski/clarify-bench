import copy
import unittest
from implementation import ledger_totals

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[]], []), ([[{'currency': 'USD', 'amount': 3}, {'currency': 'EUR', 'amount': -2}, {'currency': 'USD', 'amount': -3}]], [{'currency': 'EUR', 'total_cents': -2}]), ([[{'currency': 'usd', 'amount': 1}, {'currency': 'USD', 'amount': 2}]], [{'currency': 'USD', 'total_cents': 2}, {'currency': 'usd', 'total_cents': 1}])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = ledger_totals(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[]], []))
        first = ledger_totals(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(ledger_totals(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[]], []), ([[{'currency': 'USD', 'amount': 3}, {'currency': 'EUR', 'amount': -2}, {'currency': 'USD', 'amount': -3}]], [{'currency': 'EUR', 'total_cents': -2}]), ([[{'currency': 'usd', 'amount': 1}, {'currency': 'USD', 'amount': 2}]], [{'currency': 'USD', 'total_cents': 2}, {'currency': 'usd', 'total_cents': 1}])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(ledger_totals(*args))
            self.assertEqual(args, before)
