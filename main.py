"""Release Notes From Real Life — make.fun entry.

Writes one brutally honest changelog line about an everyday habit
(tab hoarding) to /output/entry.txt (or ./output/entry.txt when run
locally without a sandbox /output directory).

Python 3 standard library only. Fully deterministic: no randomness,
no network, no arguments, no environment reads — so the text the
harness grades is exactly the text rehearsed here.
"""

from __future__ import annotations

import os
import sys

# Candidates drafted for this brief (flat release-note voice, a real
# habit, a twist, no 3 a.m. wake-up / chair-as-wardrobe / gym 0.0.1
# gag — those are the sponsor's own examples); the winner was picked
# over the rest:
# 1. "v2.4.1 — Fixed: alarm now snoozes itself. Known issue: user
#    still in bed after 47 snoozes; fix scheduled for tomorrow, as
#    always."
# 2. "v3.2.0 — Screen Time now reports 6h 41m of 'research'. Known
#    issue: thumb still scrolling at 2 a.m.; no fix planned."
# 3. "v1.0.3 — Added: daily water reminder. Known issue: bottle full
#    since Tuesday; user hydrated exclusively by coffee."
# 4. "v4.0.0 — Closed 47 tabs to improve performance. Known issue:
#    user reopened all 47, plus 12 more, 'just in case'."
# 5. "v1.1.0 — Fixed: plant watered on schedule. Known issue:
#    schedule is whenever it looks sad; it always looks sad."
# 6. "v2026.1 — Deprecated: 'starting Monday'. Diet has been in beta
#    since January; no stable release planned."
# 7. "v2.0.1 — Fixed: password now memorable. Known issue: memorable
#    means written on a sticky note, stuck to the monitor."
# 8. "v1.3.0 — Added: dishwasher loaded correctly. Known issue:
#    'correctly' means rinsed, stacked, and never started."
# Winner: #4. The "fix" is undone by the user in the very next clause,
# the two concrete numbers (47 tabs, 12 more) fit no other habit, and
# the funniest phrase — 'just in case' — is the last thing the reader
# sees, with nothing explaining the joke.
LINE = (
    "v4.0.0 \u2014 Closed 47 tabs to improve performance. Known issue: "
    "user reopened all 47, plus 12 more, 'just in case'."
)

MAX_CHARS = 160

OUTPUT_DIR = "/output"
FALLBACK_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def choose_output_path() -> str:
    """Prefer the sandbox /output; fall back to ./output locally."""
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        return os.path.join(OUTPUT_DIR, "entry.txt")
    except OSError:
        os.makedirs(FALLBACK_DIR, exist_ok=True)
        return os.path.join(FALLBACK_DIR, "entry.txt")


def main() -> int:
    path = choose_output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)

    # Read-back verification: the graded file must hold exactly the
    # rehearsed line, 1-160 characters, a single line with no newline
    # and no extra whitespace.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        print(f"error: entry.txt content mismatch: {written!r}", file=sys.stderr)
        return 1
    if "\n" in written or "\r" in written:
        print("error: entry.txt must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= MAX_CHARS:
        print(
            f"error: entry length {len(written)} outside 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {len(written)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
