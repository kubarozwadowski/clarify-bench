import copy
import unittest
from implementation import feature_flag

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [(['search', []], True), (['search', [{'search': True}, {'search': False}]], False), (['search', [{'search': False}, {'search': None}]], True), (['new', [{'new': True}, {}]], True), (['export', [{'export': True}, {'export': None}]], False)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = feature_flag(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy((['search', []], True))
        first = feature_flag(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(feature_flag(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [(['search', []], True), (['search', [{'search': True}, {'search': False}]], False), (['search', [{'search': False}, {'search': None}]], True), (['new', [{'new': True}, {}]], True), (['export', [{'export': True}, {'export': None}]], False)]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(feature_flag(*args))
            self.assertEqual(args, before)
