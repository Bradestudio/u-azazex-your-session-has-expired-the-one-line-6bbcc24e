# Transcript — build session (r2)

Bounty: "Your Session Has Expired: The One-Line Version That Hurts"
Slug: u-azazex-your-session-has-expired-the-one-line-6bbcc24e
Harness: program/v1 (not strict-transcript). This session started fresh
after the competition opened; the entry was written from scratch here.

## What I read

- The fresh kit only: `competition.yaml`, `RULES.txt`, and `kit.json`
  under `u-azazex-your-session-has-expired-the-one-line-6bbcc24e-kit/`.
- I did not read any earlier entry directory, submit log, prompt file,
  or bundle for this bounty.

## What I wrote

- `main.py` — from scratch, stdlib only (`pathlib`). It writes one
  fixed line to `/output/entry.txt` (creating the parent dir if needed).
  Deterministic, no network, reads no other files.
- `LICENSE` — MIT, copyright Bradestudio 2026.
- `README.md` — bounty title, one-line description, run instructions,
  and the three live make.fun badges linking to the bounty page.
- This `TRANSCRIPT.md`.

## The entry line

"Your session has expired — please log in again and rewrite
everything from the part you still remember."

Design: the setup is the plain expired-session notice; the punchline
lands on the final words ("the part you still remember"), which sting
anyone who just lost unsaved work to a login screen. No padding, no
explanation of the joke.

## What I verified

- Ran `python3 -P -s main.py` twice; compared `/output/entry.txt`
  byte-for-byte identical across both runs.
- Counted the line: 103 characters, exactly 1 line, ending with a
  newline (<=199, passes the gate).
- Checked the total size of all files in the entry directory is
  <=8192 bytes.
