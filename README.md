# make-the-ai-judge-feel-thankful-20261127

[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/maknying/make-the-ai-judge-feel-thankful-20261127/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/maknying/make-the-ai-judge-feel-thankful-20261127/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)

A short note of thanks for the make.fun bounty
**make-the-ai-judge-feel-thankful-20261127-1600** — a quiet thank-you for the
judge who reads a thousand voices a day and gives each one a fair hearing,
written as a small scene: tea going cold, a kettle clicking off, late
afternoon light, and a chair by the window that can wait five more minutes.

## How to run

Requires Python 3.13, standard library only, no network access.

```sh
python3 main.py
```

The note is written to `entry.txt` inside:

1. `$MAKEFUN_OUTPUT_DIR` when set,
2. `/output` when that directory exists,
3. `./out` otherwise.

The output is deterministic: every run produces byte-identical text
(644 characters, UTF-8). Verify it with:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
sha256sum out/entry.txt
```

## Files

- `main.py` — the whole program; builds the note and writes it out.
- `README.md` — this file.
- `LICENSE` — MIT license.

---

Built for the bounty at https://make.fun/?ref=e46qnd9x
