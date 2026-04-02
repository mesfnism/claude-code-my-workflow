#!/usr/bin/env python3
"""
Session Init Hook

Fires on every SessionStart. Auto-creates a stub session log for today
if one doesn't already exist. This ensures the log-reminder hook always
has a file to append to, and future sessions can orient themselves.

Hook Event: SessionStart (no matcher — fires every session)
Returns: Exit code 0 always (fail open)
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from datetime import datetime


def main() -> None:
    try:
        hook_input = json.load(sys.stdin)
    except (json.JSONDecodeError, EOFError):
        hook_input = {}

    project_dir = hook_input.get("cwd") or os.environ.get("CLAUDE_PROJECT_DIR", "")
    if not project_dir:
        return

    logs_dir = Path(project_dir) / "quality_reports" / "session_logs"
    logs_dir.mkdir(parents=True, exist_ok=True)

    today = datetime.now().strftime("%Y-%m-%d")

    # Check if a log for today already exists
    existing = list(logs_dir.glob(f"{today}_*.md"))
    if existing:
        return  # Already have one for today

    # Create a stub log
    stub_path = logs_dir / f"{today}_session.md"
    stub_content = f"""# Session Log: {today}

**Status:** IN PROGRESS

## Objective
[Fill in at start of session — what are we working on today?]

## Incremental Work Log

**{datetime.now().strftime('%H:%M')}:** Session started.

## Design Decisions

## Learnings & Corrections

## Open Questions / Blockers

## Next Steps
"""
    stub_path.write_text(stub_content, encoding="utf-8")
    print(
        f"[session-init] Created session log: quality_reports/session_logs/{stub_path.name}",
        file=sys.stderr,
    )


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass  # Fail open
    sys.exit(0)
