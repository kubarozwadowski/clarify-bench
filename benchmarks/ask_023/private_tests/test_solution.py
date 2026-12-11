import copy
import unittest
from implementation import can_preview

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{'tenant': 't', 'owner': 'a', 'published': True, 'shared_with': []}, {'tenant': 't', 'id': 'b'}], True), ([{'tenant': 't', 'owner': 'a', 'published': False, 'shared_with': ['b']}, {'tenant': 't', 'id': 'b'}], False), ([{'tenant': 't', 'owner': 'a', 'published': False, 'shared_with': []}, {'tenant': 't', 'id': 'a'}], True), ([{'tenant': 't', 'owner': 'a', 'published': True, 'shared_with': ['a']}, {'tenant': 'u', 'id': 'a'}], False)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = can_preview(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([{'tenant': 't', 'owner': 'a', 'published': True, 'shared_with': []}, {'tenant': 't', 'id': 'b'}], True))
        first = can_preview(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(can_preview(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([{'tenant': 't', 'owner': 'a', 'published': True, 'shared_with': []}, {'tenant': 't', 'id': 'b'}], True), ([{'tenant': 't', 'owner': 'a', 'published': False, 'shared_with': ['b']}, {'tenant': 't', 'id': 'b'}], False), ([{'tenant': 't', 'owner': 'a', 'published': False, 'shared_with': []}, {'tenant': 't', 'id': 'a'}], True), ([{'tenant': 't', 'owner': 'a', 'published': True, 'shared_with': ['a']}, {'tenant': 'u', 'id': 'a'}], False)]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(can_preview(*args))
            self.assertEqual(args, before)
