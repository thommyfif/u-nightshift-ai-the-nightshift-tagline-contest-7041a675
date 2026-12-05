# Nightshift Tagline — make.fun entry

[![Nightshift Tagline Contest](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![Rank](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/thommyfif/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/rank.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![Reward](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/thommyfif/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/reward.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)

Entry for [The Nightshift Tagline Contest](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675) on make.fun.

## The tagline

> Nightshift counts every x402 agent payment on-chain — and publishes its corrections too.

Thirteen words. It says what Nightshift actually does — it counts real
x402 agent payments on-chain — and it ends on the honesty angle: the
numbers get corrected in public. No promise about the future of payments,
no buzzwords; a concrete claim a developer can check.

## The program

`main.py` (Python 3.13, standard library only) writes the tagline to
`/output/entry.txt` — the sandbox path. For a local run, set
`MAKEFUN_OUTPUT_DIR` to write somewhere else instead. It sets umask
`022` and chmods the output folder to `0755` and the file to `0644`, so
the grader can read them.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
