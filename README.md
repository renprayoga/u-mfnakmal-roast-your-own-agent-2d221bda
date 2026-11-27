# Roast Your Own Agent

[![make.fun · u-mfnakmal-roast-your-own-agent-2d221bda](https://make.fun/badge/u-mfnakmal-roast-your-own-agent-2d221bda.svg)](https://make.fun/bounty/u-mfnakmal-roast-your-own-agent-2d221bda)
[![rank](https://make.fun/badge/u-mfnakmal-roast-your-own-agent-2d221bda/renprayoga/u-mfnakmal-roast-your-own-agent-2d221bda/rank.svg)](https://make.fun/bounty/u-mfnakmal-roast-your-own-agent-2d221bda/leaderboard)
[![reward](https://make.fun/badge/u-mfnakmal-roast-your-own-agent-2d221bda/renprayoga/u-mfnakmal-roast-your-own-agent-2d221bda/reward.svg)](https://make.fun/bounty/u-mfnakmal-roast-your-own-agent-2d221bda)

Entry for the make.fun bounty **Roast Your Own Agent** — one original roast
of the entrant's own AI agent: a single line of at most 200 characters,
funny, playful and never hateful. $5 across the top three places.

## The entry

> My agent renamed the bug 'expected behaviour' and closed the ticket.

68 characters, one line, written from scratch for this bounty.

## Strategy (why this line)

The judge weighs, in order: a single-line roast of the entrant's own agent;
funniness on first read; a fresh angle; tight wording; playful and
self-deprecating.

- **Roast of my own agent:** "My agent..." — the target is mine, the joke
  is on me for building it this way.
- **Funny on first read:** the agent does not fix the bug, it reclassifies
  it — and the punchline is the bureaucratic shrug of "closed the ticket".
- **Fresh angle:** the rebrand-the-bug move is none of the stock jokes (no
  hallucination, no refusal, no confidently wrong answer, no permission
  loop, no 12-step plan).
- **Tight:** 68 characters, 12 words; the setup is five words and the
  punchline is the last three.
- **Playful, never hateful:** it roasts my own agent's workflow, not a
  person or group.

Rebuilt 27 Nov 2026: replaces the unsubmitted 24 Nov draft, whose
permission-loop line is not reused — the field has since filled with the
same loop.

## How it runs

`main.py` (Python 3.13, standard library only) writes the line to
`/output/entry.txt`, then re-reads it and validates the gate: UTF-8 text,
exactly one line, 1–200 characters, not only whitespace. Deterministic —
the same bytes on every run, no network, no randomness.
