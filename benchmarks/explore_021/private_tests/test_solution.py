import copy
import unittest
from implementation import route_for

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [(['us-east', {}], 'offline'), (['us-east', {'us-east': None, 'us': 'a'}], None), (['eu-west', {'eu': '', '*': 'g'}], ''), (['other', {'other': 'x', '*': 'g'}], 'g')]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = route_for(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy((['us-east', {}], 'offline'))
        first = route_for(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(route_for(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [(['us-east', {}], 'offline'), (['us-east', {'us-east': None, 'us': 'a'}], None), (['eu-west', {'eu': '', '*': 'g'}], ''), (['other', {'other': 'x', '*': 'g'}], 'g')]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(route_for(*args))
            self.assertEqual(args, before)
