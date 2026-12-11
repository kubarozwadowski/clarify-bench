import copy
import unittest
from implementation import search_documents

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 't', ''], []), ([[{'id': 'b', 'tenant': 't', 'title': 'Straße', 'published': True}, {'id': 'a', 'tenant': 't', 'title': 'STRASSE', 'published': True, 'deleted_at': ''}, {'id': 'x', 'tenant': 'u', 'title': 'strasse', 'published': True}], 't', 'STRASSE'], ['b'])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = search_documents(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[], 't', ''], []))
        first = search_documents(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(search_documents(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[], 't', ''], []), ([[{'id': 'b', 'tenant': 't', 'title': 'Straße', 'published': True}, {'id': 'a', 'tenant': 't', 'title': 'STRASSE', 'published': True, 'deleted_at': ''}, {'id': 'x', 'tenant': 'u', 'title': 'strasse', 'published': True}], 't', 'STRASSE'], ['b'])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(search_documents(*args))
            self.assertEqual(args, before)
