import copy
import unittest
from implementation import adapt

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[]], ''), ([[['a', 'b']]], '"a","b"\n'), ([[['a,b', 'x"y', 'line\nbreak']]], '"a,b","x""y","line\nbreak"\n'), ([[['', 'é'], []]], '"","é"\n\n')]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = adapt(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[]], ''))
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
        for original_args, _ in [([[]], ''), ([[['a', 'b']]], '"a","b"\n'), ([[['a,b', 'x"y', 'line\nbreak']]], '"a,b","x""y","line\nbreak"\n'), ([[['', 'é'], []]], '"","é"\n\n')]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(adapt(*args))
            self.assertEqual(args, before)
