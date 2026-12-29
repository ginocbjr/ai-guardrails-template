#!/usr/bin/env python3
"""Shared deterministic PreToolUse / BeforeTool guardrail for Claude Code and Gemini CLI.

Exit code 2 with a message on stderr blocks the tool call in both tools.
"""
import argparse
import json
import re
import sys

SHELL_TOOLS = {"Bash", "run_shell_command"}
FILE_TOOLS = {"Read", "Edit", "Write", "read_file", "edit_file", "write_file", "replace"}

BLOCKED_BASH_PATTERNS = [
    r"--no-verify",
    r"git\s+push\s+.*(-f|--force)",
    r"rm\s+-rf\s+(/|~|\$HOME|\.\.)",
    r"(curl|wget).*?\|\s*(sh|bash|zsh)",
    r"\b(printenv|env)\b",
]

BLOCKED_PATH_PATTERNS = [
    r"(^|/)\.env(\.|$)",
    r"\.(pem|key|p12|jks)$",
    r"(^|/)\.ssh/",
    r"(^|/)\.aws/",
    r"(^|/)secrets/",
]


def block(reason: str) -> None:
    print(f"BLOCKED by COE guardrail: {reason}", file=sys.stderr)
    sys.exit(2)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--agent", default="claude", choices=["claude", "gemini"])
    args = parser.parse_args()

    payload = json.load(sys.stdin)
    tool = payload.get("tool_name", "")
    tool_input = payload.get("tool_input", {}) or {}

    if tool in SHELL_TOOLS:
        cmd = str(tool_input.get("command", ""))
        for pattern in BLOCKED_BASH_PATTERNS:
            if re.search(pattern, cmd, re.IGNORECASE):
                block(f"command matched '{pattern}'")

    if tool in FILE_TOOLS:
        path = str(
            tool_input.get("file_path")
            or tool_input.get("path")
            or tool_input.get("target_file")
            or ""
        )
        if path and not path.endswith(".env.example"):
            for pattern in BLOCKED_PATH_PATTERNS:
                if re.search(pattern, path, re.IGNORECASE):
                    block(f"sensitive path '{path}'")

    if args.agent == "gemini":
        print(json.dumps({"decision": "allow"}))
    sys.exit(0)


if __name__ == "__main__":
    main()
