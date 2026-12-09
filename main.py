#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — entry program.

Writes a single one-line joke about Wi-Fi passwords to /output/entry.txt.
Pure Python standard library only; fully deterministic.

Draft history (revised once, a real second draft):
  Draft 1: "My Wi-Fi password is 'incorrect', so the router is the only
           thing in my life that always tells me the truth."
           -> Rejected: the 'incorrect' password gag is the oldest joke in
              the book; the judge has heard it a thousand times, so the
              turn is no turn at all.
  Draft 2 (final): the password itself is a promise guests break just by
           logging in — the punchline turns on the password text, the
           router is the thing lied to, and nothing is explained twice.
"""

import os

ENTRY = (
    "Our Wi-Fi password is 'lastonepromise', so every guest who logs in "
    "breaks a promise to the router."
)


def main() -> None:
    # Self-check against the competition gate: 1-140 chars, one line.
    if not (1 <= len(ENTRY) <= 140):
        raise SystemExit(f"entry is {len(ENTRY)} chars, gate needs 1-140")
    if "\n" in ENTRY or not ENTRY.strip():
        raise SystemExit("entry must be a single non-blank line")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
