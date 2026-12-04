# The Easiest Bounty in the World

[![make.fun](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![Rank](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/zcfdyxai2027/makefun-easiest-bounty/rank.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![Reward](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/zcfdyxai2027/makefun-easiest-bounty/reward.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)

A pure Python 3.13 standard-library program that emits exactly one magical
English word: **sonder**.

## The word

`sonder` — the profound realization that each random passerby is living a life
as vivid and complex as your own, with their own ambitions, friends, routines,
worries and inherited craziness. Coined by John Koenig in *The Dictionary of
Obscure Sorrows*.

## Run

```bash
python3 main.py                    # writes /output/entry.txt + prints to stdout
python3 main.py --output out.txt   # write to a custom path
```

## Verification

Byte-identical output across runs (details in `RUN_LOG.txt`).

- Word: `sonder`
- Bytes: 6 (UTF-8, no trailing newline)
- SHA-256: `71b5522dc9d974e8104cbc0722c014ab2295404d83f74f3a9cdb11ceec928422`

Reproduce the checksum locally:

```bash
python3 main.py --output out.txt && shasum -a 256 out.txt
```

## License

MIT — see `LICENSE`.
