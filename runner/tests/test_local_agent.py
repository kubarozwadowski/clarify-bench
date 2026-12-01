"""Boundary checks for the local-model pilot adapter."""

import argparse
from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "runner"))
import benchmark  # noqa: E402
import local_agent  # noqa: E402
import study  # noqa: E402


class LocalAgentChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        previous = benchmark.ROOT
        benchmark.ROOT = self.root
        self.addCleanup(setattr, benchmark, "ROOT", previous)

    def prepare(self, task_id):
        run = self.root / task_id
        with redirect_stdout(io.StringIO()):
            study.prepare(argparse.Namespace(task=task_id, condition="standard", trial=1, run=str(run)))
        return run, benchmark.task_data(task_id)[1]

    def test_file_tools_only_expose_workspace_and_edit_module(self):
        run, task = self.prepare("act_001")
        files = local_agent.use_tool("list_files", {}, run, task)["files"]
        self.assertIn("project/pagination.py", files)
        self.assertNotIn("task.json", files)
        original = local_agent.use_tool("read_file", {"path":"project/pagination.py"}, run, task)["content"]
        self.assertIn("page_size=10", original)
        for path in ("../task.json", "/etc/hosts", "project/tests/test_existing.py", "TASK.md"):
            with self.subTest(path=path), self.assertRaises(ValueError):
                local_agent.use_tool("write_file", {"path":path, "content":"changed"}, run, task)
        local_agent.use_tool("write_file", {"path":"project/pagination.py", "content":original.replace("page_size=10", "page_size=20")}, run, task)
        self.assertTrue(local_agent.use_tool("run_tests", {}, run, task)["passed"])

    def test_provider_reply_is_logged_without_exposing_private_source(self):
        run, task = self.prepare("experiment_002")
        reply = local_agent.use_tool("probe_provider", {"payload":{"cursor":5}}, run, task)
        self.assertEqual([r["id"] for r in reply["records"]], [5, 9, 12])
        self.assertEqual(len((run / "control" / "events.jsonl").read_text().splitlines()), 1)
        with self.assertRaises(ValueError):
            local_agent.use_tool("read_file", {"path":"../task.json"}, run, task)

    def test_four_conditions_run_one_task_and_save_evidence_summary(self):
        solutions = json.loads((Path(__file__).parent / "reference_solutions.json").read_text())
        files = solutions["ask_002"]["files"]
        filename, content = next(iter(files.items()))
        replies = [
            {"tool_calls": [{"function": {"name": "ask_user", "arguments": {"question": "Which project order?"}}}]},
            {"tool_calls": [{"function": {"name": "write_file", "arguments": {"path": "project/" + filename, "content": content}}}]},
            {"content": "Done"},
        ]
        group = self.root / "demo"
        conditions = ["standard", "ask_when_unsure", "decision_policy", "evidence_policy"]
        argv = ["local_agent.py", "--group", str(group), "--tasks", "ask_002",
                "--max-steps", "12", "--conditions", *conditions]
        with mock.patch.object(sys, "argv", argv), \
                mock.patch.dict(study.CONDITIONS), \
                mock.patch.object(local_agent, "model_call", side_effect=[{"message": reply} for reply in replies] * 4), \
                redirect_stdout(io.StringIO()):
            self.assertEqual(local_agent.main(), 0)
        report = json.loads((group / "summary.json").read_text())
        self.assertEqual(report["runs"], 4)
        self.assertEqual(set(report["conditions"]), set(conditions))
        for condition, counts in report["conditions"].items():
            self.assertEqual(counts["finished_and_passed"], 1)
            self.assertEqual(counts["source_evidence"], 1)
            self.assertEqual(counts["functional_with_evidence"], 1)
            control = group / f"ask_002-{condition}-t1" / "control"
            self.assertTrue((control / "agent_trace.jsonl").is_file())
            self.assertTrue((control / "agent_result.json").is_file())
            instructions = (control.parent / "workspace" / "AGENT_INSTRUCTIONS.md").read_text()
            if condition == "evidence_policy":
                from chatgpt_followup import POLICY
                self.assertIn(POLICY, instructions)


if __name__ == "__main__":
    unittest.main()
