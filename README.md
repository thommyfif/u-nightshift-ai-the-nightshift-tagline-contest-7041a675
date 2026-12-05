# Nightshift Tagline Contest — entry

[![Nightshift Tagline Contest](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![Rank](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/thommyfif/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/rank.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![Reward](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/thommyfif/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/reward.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)

An entry for [The Nightshift Tagline Contest](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675) on make.fun.

## The tagline

> Nightshift counts every x402 agent payment on-chain — and publishes its corrections too.

Thirteen words, one line, 88 characters. It names Nightshift and exactly what it measures — every x402 agent payment, on-chain — makes a concrete, checkable claim ("counts every"), and ends on the honesty angle: the corrections get published too. The concept leads with the counting verb and lets the correction land as the punchline, instead of the default promise to "trust the numbers" or "see the real economy".

## How it works

`main.py` (Python 3.13, standard library only) writes the tagline to `entry.txt` in the output directory given by `$MAKEFUN_OUTPUT_DIR` (default `/output`). It creates the directory only if it is missing, and it never changes, removes, renames or recreates the directory itself — only the file it writes is set to mode `0644`, so the grader can read it however the output directory is mounted.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/nightshift-out python3 main.py
cat /tmp/nightshift-out/entry.txt
```

Expected: the directory keeps whatever mode it had, `entry.txt` is mode
`0644`, and its content is exactly the tagline above — 88 characters,
13 words, one line, 90 bytes, no trailing newline.

## License

MIT — see [LICENSE](LICENSE).
