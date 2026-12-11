import copy
import unittest
from implementation import unique_name

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 'Report'], 'Report'), ([['REPORT', 'Report (2)'], 'report'], 'report (3)'), ([['Straße'], 'STRASSE'], 'STRASSE (2)'), ([['a'], ' a'], ' a')]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = unique_name(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[], 'Report'], 'Report'))
        first = unique_name(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(unique_name(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[], 'Report'], 'Report'), ([['REPORT', 'Report (2)'], 'report'], 'report (3)'), ([['Straße'], 'STRASSE'], 'STRASSE (2)'), ([['a'], ' a'], ' a')]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(unique_name(*args))
            self.assertEqual(args, before)
