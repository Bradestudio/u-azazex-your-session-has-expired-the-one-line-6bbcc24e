"""Entry for make.fun bounty
"Your Session Has Expired: The One-Line Version That Hurts".

Writes exactly one line (<=199 characters) to /output/entry.txt:
the expired-session notice, rewritten to be funny and painful.
Stdlib only, deterministic, no network, no file reads.
The punchline lands on the last words: the part you still remember.
Kept to a single line of 103 characters, under the 199-character cap.
"""

from pathlib import Path

LINE = (
    "Your session has expired \u2014 please log in again and rewrite "
    "everything from the part you still remember."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
