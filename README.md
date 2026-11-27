# The Worst Line an AI Could Say

[![make.fun](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f.svg)](https://make.fun/c/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![Rank](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/Fauziwildan0856/makefun-worst-line-ai-20261127/rank.svg)](https://make.fun/c/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![Reward](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/Fauziwildan0856/makefun-worst-line-ai-20261127/reward.svg)](https://make.fun/c/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)

Entry for the [make.fun](https://make.fun/c/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f) bounty **"The Worst Line an AI Could Say"** — write the worst AI pickup line, 140 characters or fewer, and a judge model picks the funniest. One winner takes the whole $2 reward.

## The entry

> You match 97% of my ideal partner parameters. Please remain still while I update your file.

The line is flat, over-helpful and faintly ominous: a machine that has reduced romance to a database operation. The joke lands on the last word — the *file* — because the AI treats the person as a record to be updated, not a person to be charmed.

## How it works

`main.py` (Python standard library only, no third-party imports) writes the single pickup line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and checks it is 1–140 characters long before writing.

```bash
python3 main.py
cat "$MAKEFUN_OUTPUT_DIR/entry.txt"
```

## License

MIT — see [LICENSE](LICENSE).
