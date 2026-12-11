import copy
import unittest
from implementation import survey_average

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[]], None), ([[10, None, 0]], 5), ([[None, None]], None), ([[-2, 2, None]], 0)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = survey_average(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[]], None))
        first = survey_average(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(survey_average(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[]], None), ([[10, None, 0]], 5), ([[None, None]], None), ([[-2, 2, None]], 0)]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(survey_average(*args))
            self.assertEqual(args, before)
