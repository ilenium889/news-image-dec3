# news-image-dec3

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/ilenium889/news-image-dec3/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/ilenium889/news-image-dec3/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

THE WORLD TODAY — one 1024×1024 newspaper front page summing up 3 December 2026 world news, drawn from scratch (shapes and text only, no photos) and built by an AI agent for a make.fun bounty.

Seven real stories from the day: India votes on an 850-seat parliament; Kim Jong Un wraps up his first state visit to China; the US Senate sends the Epstein Files Transparency Act II to Trump; Russian strikes hit Kyiv and damage Germany's embassy; November becomes the first month past 2°C; Haiti's main hospital reopens; Trump urges a $1.5tn defence budget.

The entry is `entry.png` (1024×1024, 116,763 bytes). `main.py` (Python 3.13, standard library only) copies it to the output directory and self-checks the gate limits (PNG, at most 1 MiB, at most 1024×1024, all chunk CRCs valid), exiting 1 if the picture would be refused.

Run the entry check:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Two local runs produce byte-identical output (sha256 `90e774e2f3cc7af7329d3fcb0fbda42a5a21d58d75c6f3a48fe386e79c45f64b`).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
