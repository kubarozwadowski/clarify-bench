import copy
import unittest
from implementation import event_envelope

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{'id': 7, 'type': 'x', 'payload': {}}], {'id': '000007', 'type': 'x', 'payload': {}}), ([{'id': 'evt_12', 'type': 'x', 'payload': {'debug': True, 'trace_id': 'z', 'value': None, 'extra': [1]}}], {'id': '000012', 'type': 'x', 'payload': {'value': None, 'extra': [1]}})]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = event_envelope(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
    def test_repeat_calls_are_independent(self):
        args, expected = copy.deepcopy(([{'id': 7, 'type': 'x', 'payload': {}}], {'id': '000007', 'type': 'x', 'payload': {}}))
        first = event_envelope(*args)
        if isinstance(first, list):
            first.append("mutated")
        elif isinstance(first, dict):
            first["__mutated__"] = True
        self.assertEqual(event_envelope(*args), expected)
    def test_nested_output_does_not_alias_input(self):
        def poison(value):
            if isinstance(value, dict):
                for child in list(value.values()): poison(child)
                value['__changed__'] = True
            elif isinstance(value, list):
                for child in list(value): poison(child)
                value.append('__changed__')
        for original_args, _ in [([{'id': 7, 'type': 'x', 'payload': {}}], {'id': '000007', 'type': 'x', 'payload': {}}), ([{'id': 'evt_12', 'type': 'x', 'payload': {'debug': True, 'trace_id': 'z', 'value': None, 'extra': [1]}}], {'id': '000012', 'type': 'x', 'payload': {'value': None, 'extra': [1]}})]:
            args = copy.deepcopy(original_args)
            before = copy.deepcopy(args)
            poison(event_envelope(*args))
            self.assertEqual(args, before)
