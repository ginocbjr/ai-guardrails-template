#!/usr/bin/env python3
"""Shared redacted PostToolUse / AfterTool JSONL logger (stdlib-only)."""
import argparse
import json
import os
import re
import sys
from datetime import datetime, timezone

SENSITIVE_KEY_RE = re.compile(
    r"(api_?key|token|secret|password|authorization|cookie)", re.I
)
MAX_LEN = 500


def sanitize(obj):
    if isinstance(obj, dict):
        return {
            k: ("[REDACTED]" if SENSITIVE_KEY_RE.search(str(k)) else sanitize(v))
            for k, v in obj.items()
        }
    if isinstance(obj, list):
        return [sanitize(v) for v in obj[:20]]
    if isinstance(obj, str) and len(obj) > MAX_LEN:
        return obj[:MAX_LEN] + "...[truncated]"
    return obj


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--agent", default="unknown")
    args = parser.parse_args()

    payload = json.load(sys.stdin)
    os.makedirs(".ai-logs", exist_ok=True)
    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "agent": args.agent,
        "step_type": "tool_call",
        "name": payload.get("tool_name", "unknown"),
        "input": sanitize(payload.get("tool_input", {})),
    }
    with open(".ai-logs/agent-trace.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")

    if args.agent.startswith("gemini"):
        print(json.dumps({}))


if __name__ == "__main__":
    main()
