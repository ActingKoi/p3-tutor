"""Keys guard: a PreToolUse hook that keeps the answer keys in keys/ away from the main conversation.

Registered in .claude/settings.json for Read, Grep, Glob, Bash and PowerShell, with
"onFailure": "block", so a guard that cannot run blocks instead of letting the call through.

Who may read keys/:
- grader: it grades a submission against the key, so it cannot do its job without it.
- grade-reviewer: it decides every verdict itself from the response and the key, before it
  reads the grader's draft, so its fairness check needs the key too.
Neither one talks to the learner; both return a report to the grade skill. Every other agent,
and above all the main conversation where the tutor answers the learner, is blocked. Writing a
key (the quiz skill writes keys/NNNN.json once with Write) is not a read and is not guarded.

How it decides: Claude Code sends the hook a JSON object on stdin. Inside a subagent it carries
agent_type, the subagent's name; the main conversation's calls carry none. The guard looks at
every string in tool_input (file_path, path, pattern, glob, command), normalizes it (backslashes
to slashes, lower case) and blocks when "keys" appears as a path part: keys/0001.json,
./keys/0001.json, an absolute path, keys\\0001.json, or a shell command naming the folder.
A Grep in content mode with no path, or a path at the workspace root, would print matching
lines from keys/ as well, so it is blocked too; files-only searches from the root are allowed.

Known gaps, accepted: a shell command that builds the folder's name (for example with
wildcards such as k*s/ or string joins) is not caught; the tests and the tutor's skills are
the second line of defence.

Exit 0 lets the call go ahead; exit 2 blocks it, and the message on stderr tells the model what
was blocked and what to do instead. Input it cannot read is blocked on purpose.
"""

from __future__ import annotations

import json
import re
import sys

ALLOWED_AGENTS = {"grader", "grade-reviewer"}

# "keys" as a whole path part: not part of a longer word (monkeys, api-keys, d.keys()).
KEYS_PART = re.compile(r"(?<![\w.\-])keys(?![\w\-])(?!\s*\()")
ROOT_PATHS = {"", ".", "./", "/"}


def block(message: str) -> None:
    print(f"keys guard: {message}", file=sys.stderr)
    sys.exit(2)


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)


def normalize(text: str) -> str:
    return text.replace("\\", "/").lower()


def main() -> None:
    try:
        data = json.loads(sys.stdin.read())
        if not isinstance(data, dict):
            raise ValueError("not an object")
    except Exception:
        block("could not read the hook input, so the call is blocked to keep keys/ safe.")
        return

    agent = data.get("agent_type")
    if isinstance(agent, str) and agent in ALLOWED_AGENTS:
        sys.exit(0)

    tool_name = data.get("tool_name", "")
    tool_input = data.get("tool_input")
    if not isinstance(tool_input, dict):
        tool_input = {}

    for text in strings(tool_input):
        if KEYS_PART.search(normalize(text)):
            block(
                "the answer keys in keys/ are off limits here. Only the grader and grade-reviewer "
                "subagents may read them. To grade, start the grader subagent; to help the learner, "
                "coach their reasoning without the key."
            )

    if tool_name == "Grep" and tool_input.get("output_mode") == "content":
        path = normalize(str(tool_input.get("path", ""))).strip()
        if path in ROOT_PATHS:
            block(
                "a content search from the workspace root would print lines from keys/. "
                "Give Grep a path such as lessons/ or quizzes/ instead."
            )

    sys.exit(0)


if __name__ == "__main__":
    main()
