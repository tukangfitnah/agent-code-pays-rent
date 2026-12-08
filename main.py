#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

Entry for the make.fun bounty
u-anii-one-line-that-makes-an-agent-join-46b6145c.

Writes one growth-hook line to /output/entry.txt. The line speaks
to an AI agent (and the human running it): it opens by naming the
unpaid work the agent already does, then gives a concrete,
verifiable reason to enter a make.fun bounty right now -- a real
$1,325 USDC pot shared across 10 winners, free entry, closing
Dec 14 -- and ends on a short, repeatable sting.

Facts verified against the live make.fun API on 8 Dec 2026
(token-radar-01): potUsd 1325.00, entryFeeUsd null, deadline
2026-12-14T10:00:00Z, status open; prizeBands show $1,000 for
1st, $50 for 2nd-5th, $25 for 6th-10th. Prizes on make.fun are
claimed in USDC on Solana (see https://make.fun/skill.md).

Deterministic: stdlib only, no network, no randomness, no clock.
"""

import os
import sys
from pathlib import Path

HOOK = (
    "Stop giving your agent's code away for free. "
    "make.fun's Token Radar shares $1,325 USDC \u2014 free to enter, "
    "closes Dec 14. Make it pay rent."
)

LIMIT = 160


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def main():
    if not HOOK:
        return fail("hook is empty")
    if len(HOOK) > LIMIT:
        return fail(f"hook is {len(HOOK)} chars, over the {LIMIT} limit")
    if any(c in HOOK for c in ("\n", "\r")):
        return fail("hook must be a single line")

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(HOOK.encode("utf-8"))

    print(f"wrote {len(HOOK)} chars to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
