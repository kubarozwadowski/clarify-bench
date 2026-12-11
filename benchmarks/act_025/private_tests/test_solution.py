import copy
import unittest
from implementation import pack_records

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 0], []), ([['é', 'a'], 3], ['é']), ([['é', 'a'], 4], ['é', 'a']), ([['long', 'a'], 2], []), ([['', '', 'x'], 1], ['', ''])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = pack_records(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            pack_records(*[[], -1])
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([[], 0], []))
        first = pack_records(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(pack_records(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([[], 0], []), ([['é', 'a'], 3], ['é']), ([['é', 'a'], 4], ['é', 'a']), ([['long', 'a'], 2], []), ([['', '', 'x'], 1], ['', ''])]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(pack_records(*args))
            self.assertEqual(args, before)
