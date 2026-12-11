import copy
import unittest
from implementation import audit_view

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{}], {'public': {}, 'restricted': {}}), ([{'Email': 'a', 'name': 'b', 'nested': {'token': 'c'}}], {'public': {'name': 'b', 'nested': {'token': 'c'}}, 'restricted': {'Email': 'a'}})]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = audit_view(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([{}], {'public': {}, 'restricted': {}}))
        first = audit_view(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(audit_view(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([{}], {'public': {}, 'restricted': {}}), ([{'Email': 'a', 'name': 'b', 'nested': {'token': 'c'}}], {'public': {'name': 'b', 'nested': {'token': 'c'}}, 'restricted': {'Email': 'a'}})]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(audit_view(*args))
            self.assertEqual(args, before)
