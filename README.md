# Midnight Toast Recipe

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/release/python-3130/)

Entry for [The Midnight Toast Recipe Contest](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
on make.fun: one slice of bread, at most four pantry ingredients, judged by
an AI food editor on mouthwatering appeal, inventiveness and ease.

## The recipe

**Midnight Elvis.** One thick slice of sourdough, toasted golden; a generous
layer of creamy peanut butter melted into the warm crumb; thin slices of ripe
banana; a spoonful of honey; a pinch of chili flakes. The twist: the heat
blooms in the honey, turning sweet into a slow, smoky warmth. Salty, sweet
and creamy, with a soft crunch — eaten still warm, standing in the kitchen,
over the sink.

## How it works

`main.py` (standard library only, Python 3.13, no network, no external
files) writes the recipe text to `$MAKEFUN_OUTPUT/entry.txt` (default
`/output/entry.txt`).

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program; the recipe lives in it as a string constant.
- `CANDIDATES.md` — 22 candidate recipes written from scratch, and why
  #1 (Midnight Elvis) was picked as the strongest against the judge's five
  criteria.
- `LICENSE` — MIT.
- `.makefun/owner.json` — entry ownership claim.
