import copy
import unittest
from implementation import cache_tags

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [(['t', 'doc', []], ['cache:v4:t:doc']), (['a:b', 'd/e', ['x', 'x', 'X', '']], ['cache:v4:a%3Ab:d%2Fe', 'cache:v4:a%3Ab:d%2Fe:x', 'cache:v4:a%3Ab:d%2Fe:X', 'cache:v4:a%3Ab:d%2Fe:'])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = cache_tags(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy((['t', 'doc', []], ['cache:v4:t:doc']))
        first = cache_tags(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(cache_tags(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [(['t', 'doc', []], ['cache:v4:t:doc']), (['a:b', 'd/e', ['x', 'x', 'X', '']], ['cache:v4:a%3Ab:d%2Fe', 'cache:v4:a%3Ab:d%2Fe:x', 'cache:v4:a%3Ab:d%2Fe:X', 'cache:v4:a%3Ab:d%2Fe:'])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(cache_tags(*args))
            self.assertEqual(args, before)
