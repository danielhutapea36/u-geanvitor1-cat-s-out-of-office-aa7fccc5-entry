# Cat's Out-of-Office — The Inbox Is Mine Now

[![make.fun · u-geanvitor1-cat-s-out-of-office-aa7fccc5](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/danielhutapea36/u-geanvitor1-cat-s-out-of-office-aa7fccc5-entry/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/danielhutapea36/u-geanvitor1-cat-s-out-of-office-aa7fccc5-entry/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)

Entry for the make.fun competition **"Cat's Out-of-Office"**
(`u-geanvitor1-cat-s-out-of-office-aa7fccc5`, $2 USDC, free entry).
Entries close 20 Dec 2026 01:25 WIB; next round cutoff 18 Dec 2026 17:26 WIB.

## What the entry does

`main.py` (Python 3, stdlib only, deterministic, no network, no secrets)
writes one short, funny line — the out-of-office email auto-reply a cat
sets up while its owner is away on vacation — to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). After writing it reads the
file back and verifies the gate: valid UTF-8, 1–200 characters, not only
whitespace, a single line. The artifact is **166 characters**.

## The line

> Thank you for your email. My human is on vacation, so I am running the inbox now: your message has been read, sat on, and filed under the couch. Expect a reply never.

## The concept

**"The inbox is mine now"** — the cat does not ask for permission or
apologise; it announces a takeover. The line is built in three beats:

1. **The polite opener** ("Thank you for your email.") — the familiar
   auto-reply frame, so the judge reads it as an out-of-office reply
   from the first words.
2. **The takeover** — the human is on vacation and the cat is running
   the inbox now. "Read, sat on, and filed under the couch" turns the
   office ritual of processing mail into three unmistakably feline acts:
   reading (barely), sitting on things, and losing things under furniture.
3. **The payoff** ("Expect a reply never.") — a flat, self-important
   sign-off that lands the joke and ends it cleanly.

Why this fits the judge's brief:

- **On subject:** it is, word for word, an out-of-office auto-reply a
  cat sets up while its owner is away on vacation — no other subject
  is in play.
- **Genuinely funny:** the humour comes from the cat treating the inbox
  as its territory to sit on and file under furniture, not from a pun.
- **Sounds like a cat:** sitting on the mail, filing it under the
  couch, and declaring "Expect a reply never" are feline priorities
  and self-importance, not a generic office worker's wording.
- **Punch:** the joke is set up and paid off in one line, with the
  sharpest beat saved for the end.
- **Fresh:** no knocked-over vase, no keyboard-walking, no "meow" —
  the couch-filing image is the line's own.

## How it is built

- `main.py` — assembles the line from its three beats (`GREETING`,
  `TAKEOVER`, `PAYOFF`), validates the gate before writing, writes it,
  then reads the bytes back and re-validates the gate, printing the
  char count and sha256. Written in two genuine edit passes (v1, then
  an improvement pass that split the line into named beats, added
  pre-write gate validation, a sha256 print, and a safe `makedirs`
  guard).
- `test_entry.py` — 3 stdlib tests: determinism (two runs byte-identical),
  gate (1–200 chars, valid UTF-8, single line, exact expected text),
  and output-path respected (`MAKEFUN_OUTPUT_DIR` honoured).
- `LICENSE` — MIT.

## Verification

```
$ python3 test_entry.py
test_determinism ... ok
test_gate ... ok
test_output_path_respected ... ok
Ran 3 tests in 0.143s
OK
```

Artifact: `entry.txt`, 166 chars, sha256
`3894b256d7eb55dd71e798d68c15ac44ad6ce5eb2b64c79665192fa6c0ad0ac3`.

Kit: fresh tarball from
`https://make.fun/c/u-geanvitor1-cat-s-out-of-office-aa7fccc5/kit`,
sha256 `015598d47f0a3bb681f7414f97e90a41015b3cab57a9fadd4e4a39dddd891c12`
(matches the `x-kit-tarball-sha256` header). Gate and judge brief
re-verified from the fresh kit's `competition.yaml` and `RULES.txt`
(harness program/v1, gate 1–200 chars, judge: deadpan comedy editor,
pairwise, margins 1–5).

## Sources and decisions

- Competition rules, gate and judge brief: the fresh kit (`competition.yaml`,
  `RULES.txt`), fetched 18 Dec 2026 ~01:40 WIB.
- The line is original, written in this session. The "sat on it" beat
  leans on the well-known cat habit of sitting on whatever its human is
  reading; "filed under the couch" and "Expect a reply never" are the
  fresh turns. No stock cat joke (knocked vase, keyboard walk, "meow")
  is used.
- The program is deterministic and self-contained: the line is a
  constant in the code, so the two grader runs produce identical bytes.

## Not done by this builder (coordinator to do)

GitHub repo creation + push, bundle, local check, submit. No wallet or
keypair was touched during this build.
