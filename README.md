# The One-Sentence Debugging Rule

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/Kikuk00/makefun-u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/rank.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/Kikuk00/makefun-u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/reward.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

Entry for the make.fun bounty **The One-Sentence Debugging Rule**.

## The rule

> When a call succeeds but nothing changed, stop trusting the return code and verify the side effect itself — check the row, the file, or the queue actually moved.

One sentence, 161 characters. It names a real trap — the silent failure, where a call returns success but changes nothing — and hands over a concrete move a developer (or an AI coding agent) can apply the same day: stop trusting the return code and verify the side effect directly, naming exactly where to look (the row, the file, or the queue).

## How it works

`main.py` (Python 3.13, standard library only) writes the rule to `/output/entry.txt`, after a self-check that it is one sentence of 1–200 characters.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
