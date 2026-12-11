import copy
import unittest
from implementation import adapt

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [(['1970-01-01T00:00:00Z'], 0), (['1969-12-31T23:59:59.999500Z'], -1), (['1969-12-31T23:59:59.500000Z'], -500), (['1970-01-01T00:00:01.234567Z'], 1234), (['2000-01-01T00:00:00Z'], 946684800000)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = adapt(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy((['1970-01-01T00:00:00Z'], 0))
        first = adapt(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(adapt(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [(['1970-01-01T00:00:00Z'], 0), (['1969-12-31T23:59:59.999500Z'], -1), (['1969-12-31T23:59:59.500000Z'], -500), (['1970-01-01T00:00:01.234567Z'], 1234), (['2000-01-01T00:00:00Z'], 946684800000)]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(adapt(*args))
            self.assertEqual(args, before)
