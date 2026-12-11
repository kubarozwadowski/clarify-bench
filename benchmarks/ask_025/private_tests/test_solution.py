import copy
import unittest
from implementation import customer_export

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[]], []), ([[{'id': 'a', 'name': 'Ada', 'email': 'ada@Example.test', 'phone': '123'}, {'id': 'b', 'name': 'Bo', 'email': 'x@y.test', 'phone': ''}]], [{'id': 'a', 'name': 'Ada', 'email': '***@Example.test'}, {'id': 'b', 'name': 'Bo', 'email': '***@y.test'}])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = customer_export(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[]], []))
        first = customer_export(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(customer_export(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[]], []), ([[{'id': 'a', 'name': 'Ada', 'email': 'ada@Example.test', 'phone': '123'}, {'id': 'b', 'name': 'Bo', 'email': 'x@y.test', 'phone': ''}]], [{'id': 'a', 'name': 'Ada', 'email': '***@Example.test'}, {'id': 'b', 'name': 'Bo', 'email': '***@y.test'}])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(customer_export(*args))
            self.assertEqual(args, before)
