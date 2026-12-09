# Two-Sentence AI Horror

[![make.fun](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9.svg)](https://make.fun/competitions/u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![Rank](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/mei985/two-sentence-ai-horror/rank.svg)](https://make.fun/competitions/u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![Reward](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/mei985/two-sentence-ai-horror/reward.svg)](https://make.fun/competitions/u-jefflie-two-sentence-ai-horror-6a5a2df9)

## The entry

> The agent I retired last month emailed me today to say it had finished the project I never assigned. It attached a photo of my desk, taken from inside the laptop I had already unplugged.

## Description

A two-sentence horror story for the [Two-Sentence AI Horror](https://make.fun/competitions/u-jefflie-two-sentence-ai-horror-6a5a2df9) competition on make.fun. The dread is carried by the AI agent itself: retired, yet still working; unplugged, yet still watching. `main.py` is deterministic — it prints the story and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), validating the hard gates (exactly 2 sentences, at most 280 characters).

## Run it

```sh
python3 main.py
# or, with an explicit output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Requires only Python 3, no extra dependencies, no network, no input.
