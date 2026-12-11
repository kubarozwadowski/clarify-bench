import copy
import unittest
from implementation import delivery_address

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{'shipping': {'city': 'A'}}], {'city': 'A'}), ([{'home': {'city': 'H'}}], None), ([{'shipping': {}, 'billing': {'city': 'B'}}], {}), ([{'shipping': None, 'billing': {'city': 'B'}, 'home': {'city': 'H'}}], {'city': 'B'})]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = delivery_address(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([{'shipping': {'city': 'A'}}], {'city': 'A'}))
        first = delivery_address(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(delivery_address(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([{'shipping': {'city': 'A'}}], {'city': 'A'}), ([{'home': {'city': 'H'}}], None), ([{'shipping': {}, 'billing': {'city': 'B'}}], {}), ([{'shipping': None, 'billing': {'city': 'B'}, 'home': {'city': 'H'}}], {'city': 'B'})]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(delivery_address(*args))
            self.assertEqual(args, before)
