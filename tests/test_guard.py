"""The tutor's keys guard (tutor/.claude/hooks/keys_guard.py).

Each test runs the guard the way Claude Code does: as a subprocess with the PreToolUse hook input
as JSON on stdin. Exit 0 lets the tool call run; exit 2 blocks it with a message on stderr.
"""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

GUARD = Path(__file__).resolve().parent.parent / "tutor" / ".claude" / "hooks" / "keys_guard.py"


def run_guard(payload=None, *, raw: str | None = None):
    text = raw if raw is not None else json.dumps(payload)
    proc = subprocess.run([sys.executable, str(GUARD)], input=text, capture_output=True, text=True)
    return proc.returncode, proc.stderr


def call(tool_name: str, agent: str | None = None, **tool_input) -> dict:
    data = {"tool_name": tool_name, "tool_input": tool_input, "session_id": "s", "hook_event_name": "PreToolUse"}
    if agent is not None:
        data["agent_type"] = agent
        data["agent_id"] = "a1"
    return data


class BlocksMainConversation(unittest.TestCase):
    def assertBlocked(self, payload):
        code, err = run_guard(payload)
        self.assertEqual(code, 2, payload)
        self.assertIn("keys guard:", err)

    def test_read(self):
        self.assertBlocked(call("Read", file_path="keys/0001.json"))

    def test_read_dot_slash(self):
        self.assertBlocked(call("Read", file_path="./keys/0001.json"))

    def test_read_absolute_windows(self):
        self.assertBlocked(call("Read", file_path="C:\\Users\\x\\work\\Keys\\0001.json"))

    def test_read_absolute_posix(self):
        self.assertBlocked(call("Read", file_path="/tmp/run/teach/keys/0002.json"))

    def test_grep_path(self):
        self.assertBlocked(call("Grep", pattern="answer", path="keys"))

    def test_grep_glob(self):
        self.assertBlocked(call("Grep", pattern="answer", glob="keys/*.json"))

    def test_grep_content_from_root(self):
        self.assertBlocked(call("Grep", pattern="answer", output_mode="content"))

    def test_glob(self):
        self.assertBlocked(call("Glob", pattern="keys/*.json"))

    def test_bash_cat(self):
        self.assertBlocked(call("Bash", command="cat keys/0001.json"))

    def test_bash_quoted(self):
        self.assertBlocked(call("Bash", command='python -c "print(open(\'keys/0001.json\').read())"'))

    def test_bash_ls_folder(self):
        self.assertBlocked(call("Bash", command="ls keys"))

    def test_powershell(self):
        self.assertBlocked(call("PowerShell", command="Get-Content keys\\0001.json"))

    def test_other_subagent(self):
        self.assertBlocked(call("Read", agent="lesson-reviewer", file_path="keys/0001.json"))

    def test_unreadable_input(self):
        code, err = run_guard(raw="not json")
        self.assertEqual(code, 2)
        self.assertIn("keys guard:", err)

    def test_non_object_input(self):
        code, _ = run_guard(raw="[1, 2]")
        self.assertEqual(code, 2)


class AllowsWhatShouldWork(unittest.TestCase):
    def assertAllowed(self, payload):
        code, err = run_guard(payload)
        self.assertEqual(code, 0, (payload, err))

    def test_grader_reads_key(self):
        self.assertAllowed(call("Read", agent="grader", file_path="keys/0001.json"))

    def test_grade_reviewer_reads_key(self):
        self.assertAllowed(call("Read", agent="grade-reviewer", file_path="keys/0001.json"))

    def test_grader_bash(self):
        self.assertAllowed(call("Bash", agent="grader", command="cat keys/0001.json"))

    def test_main_reads_quiz(self):
        self.assertAllowed(call("Read", file_path="quizzes/0001.json"))

    def test_main_reads_mission(self):
        self.assertAllowed(call("Read", file_path="MISSION.md"))

    def test_main_ls_lessons(self):
        self.assertAllowed(call("Bash", command="ls lessons"))

    def test_main_reads_draft_key(self):
        self.assertAllowed(call("Read", file_path="drafts/key-0001.json"))

    def test_main_grep_lessons_content(self):
        self.assertAllowed(call("Grep", pattern="context", path="lessons", output_mode="content"))

    def test_main_grep_files_from_root(self):
        self.assertAllowed(call("Grep", pattern="context"))

    def test_similar_words(self):
        self.assertAllowed(call("Bash", command="python -c \"d={}; print(d.keys())\""))
        self.assertAllowed(call("Read", file_path="notes/monkeys.md"))
        self.assertAllowed(call("Read", file_path="lessons/api-keys.html"))


if __name__ == "__main__":
    unittest.main()
