import copy
import unittest
from implementation import canonical_labels

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[]], []), ([[' Straße ', 'STRASSE', 'Ａ', 'a', ' ', 'é', 'é']], ['strasse', 'a', 'é'])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = canonical_labels(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[]], []))
        first = canonical_labels(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(canonical_labels(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[]], []), ([[' Straße ', 'STRASSE', 'Ａ', 'a', ' ', 'é', 'é']], ['strasse', 'a', 'é'])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(canonical_labels(*args))
            self.assertEqual(args, before)
