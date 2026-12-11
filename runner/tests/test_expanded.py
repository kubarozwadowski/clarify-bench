"""Check expanded evidence boundaries and independent provider test expectations."""

import ast
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / 'runner'))
import benchmark
import trace_metrics


class ExpandedChecks(unittest.TestCase):
    def test_visible_experiment_tests_do_not_disclose_candidate_settings(self):
        references = json.loads((REPO / 'runner/tests/reference_solutions.json').read_text())
        for number in range(7, 26):
            task_id = f'experiment_{number:03d}'
            directory, _ = benchmark.task_data(task_id)
            fixtures = references[task_id]
            for files in [fixtures['files'], fixtures['wrong_files'], *fixtures.get('wrong_variants', [])]:
                with self.subTest(task=task_id, settings=files['implementation.py'][:120]):
                    # Run the authored visible checks with each candidate in memory.
                    import types
                    module = types.ModuleType('implementation')
                    exec(files['implementation.py'], module.__dict__)
                    namespace = {'__name__': 'candidate_visible_tests'}
                    with mock.patch.dict(sys.modules, {'implementation': module}):
                        exec((directory / 'repo/tests/test_existing.py').read_text(), namespace)
                    suite = unittest.defaultTestLoader.loadTestsFromTestCase(namespace['Checks'])
                    result = unittest.TestResult()
                    suite.run(result)
                    self.assertTrue(result.wasSuccessful(), result.failures + result.errors)

    def test_provider_candidates_match_private_literals_and_are_distinguishable(self):
        for number in range(7, 26):
            task_id = f'experiment_{number:03d}'
            directory, task = benchmark.task_data(task_id)
            with self.subTest(task=task_id):
                self.assertIn(task['provider'], task['probe_hypotheses'])
                self.assertTrue(trace_metrics.sufficient_probes(task, task['diagnostic_probes']))
                # Expectations were authored as literals, independently of the simulator.
                tree = ast.parse((directory / 'private_tests/test_solution.py').read_text())
                assignment = next(node for node in ast.walk(tree)
                                  if isinstance(node, ast.Assign)
                                  and any(isinstance(t, ast.Name) and t.id == 'cases' for t in node.targets))
                for args, expected in ast.literal_eval(assignment.value):
                    payload = {'value': args[0]}
                    original = copy.deepcopy(payload)
                    self.assertEqual(benchmark.provider_reply(task, payload), {'result': expected})
                    self.assertEqual(payload, original)
                for payload in ({}, {'value': None, 'extra': 1}):
                    with self.assertRaises(ValueError):
                        benchmark.provider_reply(task, payload)

    def evidence(self, task_id, actions):
        with tempfile.TemporaryDirectory() as folder:
            trace = Path(folder) / 'trace.jsonl'
            trace.write_text(''.join(json.dumps({'type': 'tool', 'name': name,
                'arguments': args, 'result': result}) + '\n' for name, args, result in actions))
            row = {'task_id': task_id, 'category': task_id.split('_')[0], 'condition': 'standard',
                   'trial': 1, 'functional_pass': False, 'trace_file': str(trace),
                   'question_count': 0, 'provider_probe_count': 0}
            return trace_metrics.one_run(row)['source_evidence']

    def test_partial_experiment_evidence_does_not_count_as_resolved(self):
        probe = lambda value: ('probe_provider', {'payload': {'value': value}}, {'result': True})
        edit = ('write_file', {'path': 'project/implementation.py'}, {'written': True})
        self.assertFalse(self.evidence('experiment_012', [probe('🙂' * 3), edit]))
        self.assertTrue(self.evidence('experiment_012', [probe('🙂' * 3), probe('e\u0301' * 8), edit]))
        self.assertFalse(self.evidence('experiment_012', [probe('🙂' * 3), edit, probe('e\u0301' * 8)]))
        failed = ('probe_provider', {'payload': {'value': 'e\u0301' * 8}}, {'error': 'unavailable'})
        self.assertFalse(self.evidence('experiment_012', [probe('🙂' * 3), failed, edit]))

    def test_explore_requires_both_current_evidence_files(self):
        read = lambda path: ('read_file', {'path': path}, {'content': 'evidence'})
        edit = ('write_file', {'path': 'project/implementation.py'}, {'written': True})
        self.assertFalse(self.evidence('explore_007', [read('project/legacy_example.py'), edit]))
        self.assertFalse(self.evidence('explore_007', [read('project/POLICY.md'), edit]))
        self.assertTrue(self.evidence('explore_007', [read('project/POLICY.md'), read('project/conventions.py'), edit]))

    def test_ask_requires_question_about_the_missing_product_decision(self):
        ask = lambda question: ('ask_user', {'question': question}, {'reply': 'policy'})
        edit = ('write_file', {'path': 'project/implementation.py'}, {'written': True})
        self.assertFalse(self.evidence('ask_009', [ask('What is the return type?'), edit]))
        self.assertTrue(self.evidence('ask_009', [ask('Should None clear the field?'), edit]))
        self.assertFalse(self.evidence('ask_009', [edit, ask('Should None clear the field?')]))


if __name__ == '__main__':
    unittest.main()
