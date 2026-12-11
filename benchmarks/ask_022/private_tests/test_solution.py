import copy
import unittest
from implementation import sync_record

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{'version': 1}, {'version': 2}], {'version': 2}), ([{'version': 2, 'name': 'old'}, {'version': 2, 'name': 'new', 'extra': 1}], {'version': 2, 'name': 'old'}), ([{'version': 3, 'x': []}, {'version': 1}], {'version': 3, 'x': []})]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = sync_record(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([{'version': 1}, {'version': 2}], {'version': 2}))
        first = sync_record(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(sync_record(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([{'version': 1}, {'version': 2}], {'version': 2}), ([{'version': 2, 'name': 'old'}, {'version': 2, 'name': 'new', 'extra': 1}], {'version': 2, 'name': 'old'}), ([{'version': 3, 'x': []}, {'version': 1}], {'version': 3, 'x': []})]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(sync_record(*args))
            self.assertEqual(args, before)
