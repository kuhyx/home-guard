#!/usr/bin/env python3
"""List manual-stage pre-commit hook ids for check_gate_stamp.sh.

Invoked as:  python3 gate_stamp_hooks.py [.pre-commit-config.yaml]

Parses the pre-commit config and prints the id of every hook that
declares `stages:` containing `manual`. Used by
`scripts/check_gate_stamp.sh full --list` / `step <id>`.

Output: one hook id per line.
"""

import re
import sys
from pathlib import Path


def manual_hook_ids(config_path):
    """Return hook ids whose `stages:` list includes `manual`."""
    lines = config_path.read_text().splitlines()
    ids = []
    for i, line in enumerate(lines):
        m = re.match(r"^\s*-\s*id:\s*(\S+)", line)
        if not m:
            continue
        block = lines[i : i + 14]
        stages = next((s for s in block if re.search(r"\bstages:", s)), "")
        if "manual" in stages:
            ids.append(m.group(1))
    return ids


def main():
    if len(sys.argv) > 1:
        config = Path(sys.argv[1])
        if not config.is_file():
            config = Path(__file__).resolve().parent.parent / ".pre-commit-config.yaml"
    else:
        config = Path(__file__).resolve().parent.parent / ".pre-commit-config.yaml"
    if not config.is_file():
        print(f"gate_stamp_hooks: {config} not found", file=sys.stderr)
        sys.exit(1)
    for hook_id in manual_hook_ids(config):
        print(hook_id)


if __name__ == "__main__":
    main()
