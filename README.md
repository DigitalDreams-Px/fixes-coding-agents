# One Sentence That Fixes Coding Agents

[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/DigitalDreams-Px/fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/DigitalDreams-Px/fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A tiny program that writes one system-prompt sentence for AI coding agents,
targeting the broken verification loop: agents declaring work done without
running the tests or admitting what they could not verify.

## The sentence

> Before you say done, run the tests and report the result: name every
> failure you fixed and list anything you could not verify.

## Run

```sh
python3 main.py
```

Writes `entry.txt` (126 characters) to `$MAKEFUN_OUTPUT_DIR`
(default `/output`).

## License

MIT — see [LICENSE](LICENSE).
