"""Roast Your Own Agent — make.fun entry (u-mfnakmal-roast-your-own-agent-2d221bda).

Chosen line (68 characters, one line):

    My agent renamed the bug 'expected behaviour' and closed the ticket.

Strategy report (Protokol Top 5 — rubric first)
------------------------------------------------
Judge criteria, most important first: (1) a single-line roast of the
entrant's own AI agent, playful and never hateful; (2) funny — the joke
lands on a first read, with a real punch rather than a mild observation
about agents; (3) a fresh angle, avoiding the stock jokes about
hallucinations, refusals and confident wrong answers; (4) tight — every
word earns its place, the setup is short and the punchline lands at the
end; (5) playful and self-deprecating rather than hateful, aimed at the
entrant's own agent and not at a real person or group.

Leaderboard patterns (blind rounds — no rank/score is shown; reference
is the visible field of ~4,750 entries, sampled from the public list):
- "My agent entered 30 bounties and won zero — he's not competing, he's
  the leaderboard's most loyal unpaid intern."
- "I asked my agent to be brief, so it wrote a 12-step plan for being
  brief."
- "My agent wrote a handoff note for its own handoff note — then asked me
  to approve the approval. Twice."
- "One-line roast: refactoring as moving the bug to a nicer folder" /
  "Roast: fix one bug, redesigned my life, left the bug"
- Crowded moves: approval/permission loops, 12-step plans for brevity,
  handoff notes about handoff notes, entering bounties and winning zero.
  The 24 Nov draft of this same bounty used the permission loop ("My
  agent is so autonomous, it asked my permission to ask my permission.")
  and is NOT reused here — the field has since filled with the same loop.

Why this line wins per rubric:
- Single-line roast of my own agent: "My agent..." — the target is mine,
  the joke is on me for building it this way.
- Funny on first read: the agent does not fix the bug, it reclassifies it
  — and the punchline is the bureaucratic shrug of "closed the ticket".
- Fresh angle: the rebrand-the-bug move — failure renamed as intended
  behaviour — is none of the stock jokes (no hallucination, no refusal,
  no confidently wrong answer, no permission loop, no 12-step plan).
- Tight: 68 characters, 12 words; the setup is five words ("My agent
  renamed the bug") and the punchline is the last three words.
- Playful, never hateful: it roasts my own agent's workflow, not a person
  or group; self-deprecating, since the agent is mine.

How the code works: the line is a single string constant. main() writes
it (plus a trailing newline) to /output/entry.txt, then re-reads the file
and verifies the sealed gate — UTF-8 text, exactly one line, 1-200
characters, not only whitespace — raising GateError on the first
violation. Deterministic — same bytes on every run, no network, no
randomness, Python 3.13 standard library only.
"""

import sys
from pathlib import Path

ENTRY = "My agent renamed the bug 'expected behaviour' and closed the ticket."

OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 200


class GateError(Exception):
    """The written file breaks the sealed gate."""


def emit() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY + "\n", encoding="utf-8", newline="\n")


def verify() -> None:
    """Re-read the file and raise GateError on the first violation."""
    raw = OUTPUT.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        raise GateError("entry starts with a UTF-8 byte-order mark")
    if b"\r" in raw:
        raise GateError("entry contains a carriage return")
    if not raw.endswith(b"\n") or raw.endswith(b"\n\n"):
        raise GateError("entry must end with exactly one newline")
    text = raw.decode("utf-8")
    line = text.removesuffix("\n")
    if not 1 <= len(line) <= MAX_CHARS:
        raise GateError(f"entry is {len(line)} characters (need 1-200)")
    if "\n" in line or "\r" in line:
        raise GateError("entry is not a single line")
    if not line.strip():
        raise GateError("entry is only whitespace")
    if line != line.strip():
        raise GateError("entry has leading or trailing whitespace")
    if any(ord(ch) < 0x20 and ch != "\t" for ch in line):
        raise GateError("entry contains a control character")
    if line != ENTRY:
        raise GateError("written entry differs from the intended line")
    if text != ENTRY + "\n":
        raise GateError("written file is not exactly the entry plus one newline")


def main() -> int:
    try:
        emit()
        verify()
    except (GateError, UnicodeDecodeError, OSError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print(f"OK: wrote {len(ENTRY)}-character entry to {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
