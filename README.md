# Your Wallet's One-Line Yelp Review of You

[![make.fun contest](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/yeshen18260843523-arch/makefun-wallet-yelp/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/yeshen18260843523-arch/makefun-wallet-yelp/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

A free one-line entry for the $2 make.fun contest asking for your wallet's one-line Yelp review of you.

## Entry

> ★★☆☆☆ — he ignored me all month, then at 2:17 a.m. bought a $43 phone case for a phone he doesn't own and called it 'basically free with points.'

## Run

```sh
python3 main.py
```

Writes the entry to `/output/entry.txt` when `/output` exists, otherwise to `./entry.txt`, with no trailing newline, and prints it to stdout. Before writing, `validate()` checks the review is non-empty, single-line, at most 199 characters, and still opens with its `★★☆☆☆` rating. Standard library only; no dependencies, and `python3 -O main.py` behaves identically.
