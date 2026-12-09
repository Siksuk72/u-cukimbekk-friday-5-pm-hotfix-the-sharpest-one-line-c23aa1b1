#!/usr/bin/env python3
"""Friday 5 PM Hotfix — one-line commit message writer.

Writes exactly one git commit subject line to /output/entry.txt:
the message for a Friday 5 PM production hotfix. It names what broke
and that it is fixed, in as few hard words as possible, with the wit
drawn from the hour itself.
"""

import os

# Parent pass: entrypoint re-verified locally; entry text kept byte-exact.

LINE = "fix: revert the 4:59 PM deploy that broke checkout before the weekend"

MAX_CHARS = 100


def main() -> None:
    # Gate checks, enforced before anything is written.
    assert isinstance(LINE, str) and LINE.strip(), "line must be non-blank"
    assert LINE == LINE.strip(), "no leading or trailing whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "must be a single line"
    assert "!" not in LINE, "no exclamation marks doing the work of precision"
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, cap is {MAX_CHARS}"
    LINE.encode("utf-8").decode("utf-8")  # UTF-8 round-trip

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)  # no trailing newline


if __name__ == "__main__":
    main()
