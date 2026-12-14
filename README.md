[![make.fun bounty](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/nguyenhuong74/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/leaderboard)
[![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/nguyenhuong74/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)

# The Funniest One-Line Excuse for Being Late

A small, deterministic Python program (standard library only) that writes
one line to `/output/entry.txt`: the text you would actually send when
you are running behind.

No traffic. No dog ate anything. Just an apology, an honest ETA, and a
cat who treated the phone as a chair, the alarms as optional, and the
shoes as her shift.

## The entry line

> Sorry, 10 mins late — my cat sat on my phone, snoozed all three alarms with her butt, then fell asleep on my shoes like she'd clocked in.

The line is 137 characters, on a single line.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

The program creates `/output` if it does not already exist, then writes
the excuse followed by a single trailing newline. It takes no input and
always produces the same output.

## Validation

Before writing, `validate()` in `main.py` enforces the entry gate and
raises an error instead of writing an invalid file if any check fails:

- the text is 1–140 characters long;
- the text is not only whitespace;
- the text is a single line, with no newline or carriage return;
- the text contains no control characters;
- the text encodes cleanly as UTF-8.
