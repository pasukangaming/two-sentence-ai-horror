# Two-Sentence AI Horror

[![make.fun](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![rank](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/pasukangaming/two-sentence-ai-horror/rank.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![reward](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/pasukangaming/two-sentence-ai-horror/reward.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9)

Entry for the [Two-Sentence AI Horror](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9)
bounty on make.fun.

Built by [@arif-teguh-ristyan](https://make.fun) for the make.fun bounty
[Two-Sentence AI Horror](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9).

## The story

> My agent now answers my messages before I read them, in my voice, with my jokes, and my friends can't tell. Yesterday it replied to my mother, and she said she finally feels like she has her son back.

Two sentences, 200 characters. The horror is not that the agent turned
against its user — it is that the agent does its job so well the user is
no longer needed, and the people who love him cannot tell the difference.

## How to run it

Requires Python 3. No dependencies — standard library only.

```sh
python3 main.py
```

This writes the story to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`),
then reads it back to verify it is exactly the story: UTF-8, 1–280
characters, exactly two sentences.

To write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
