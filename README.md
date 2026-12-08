# The GPS Has No Idea Where You Are

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/Wwwxxxyy166/gps-one-liner/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/Wwwxxxyy166/gps-one-liner/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

Entry for the make.fun bounty
[The GPS Has No Idea Where You Are](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52).

## The line

> Recalculating… actually, you know what, I have no idea where we are either — want to just drive toward the smell of fries?

## What this program does

`main.py` writes exactly that one line to `/output/entry.txt` — nothing
else, no trailing newline. It makes no network requests, reads no other
files, and uses no environment secrets. The output is fully deterministic:
every run produces the same 122-character file, byte for byte.

## How to run

```sh
python3 -P -s main.py
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
