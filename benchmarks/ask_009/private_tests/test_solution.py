import copy
import unittest
from implementation import merge_profile

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{}, {}], {}), ([{'name': 'A', 'phone': '123', 'prefs': {'x': 1}}, {'phone': None, 'prefs': {'y': 2}}], {'name': 'A', 'phone': None, 'prefs': {'y': 2}}), ([{'x': 1}, {}], {'x': 1})]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = merge_profile(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([{}, {}], {}))
        first = merge_profile(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(merge_profile(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([{}, {}], {}), ([{'name': 'A', 'phone': '123', 'prefs': {'x': 1}}, {'phone': None, 'prefs': {'y': 2}}], {'name': 'A', 'phone': None, 'prefs': {'y': 2}}), ([{'x': 1}, {}], {'x': 1})]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(merge_profile(*args))
            self.assertEqual(args, before)
