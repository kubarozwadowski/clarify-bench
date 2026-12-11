import copy
import unittest
from implementation import localized_value

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{}, 'fr'], None), ([{'zh-Hant': None, 'zh': '', 'en': 'fallback'}, 'zh_Hant_TW'], ''), ([{'en': 'hello'}, 'fr-CA'], 'hello'), ([{'fr-CA': 'salut', 'fr': 'bonjour'}, 'fr-CA'], 'salut')]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = localized_value(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([{}, 'fr'], None))
        first = localized_value(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(localized_value(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([{}, 'fr'], None), ([{'zh-Hant': None, 'zh': '', 'en': 'fallback'}, 'zh_Hant_TW'], ''), ([{'en': 'hello'}, 'fr-CA'], 'hello'), ([{'fr-CA': 'salut', 'fr': 'bonjour'}, 'fr-CA'], 'salut')]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(localized_value(*args))
            self.assertEqual(args, before)
