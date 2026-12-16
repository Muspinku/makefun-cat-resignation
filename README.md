# Dear Management: A Cat Resigns in 25 Words

[![make.fun · u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/Muspinku/makefun-cat-resignation/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/Muspinku/makefun-cat-resignation/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

Entry for the make.fun bounty
[The Cat's One-Line Resignation Letter](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28):
a tiny Python program that writes one formal feline resignation
(exactly 25 words, inside the 200-character gate) to
`/output/entry.txt`.

The grievance is specific, not stock: the cat's 5:47 a.m. breakfast
yowl was replaced by an automatic feeder, the Roomba was promoted
over it, and free lap-warming is still expected. No naps, no boxes,
nothing knocked off a table.

## Layout

- `main.py` — the whole entry, standard library only, no network. It
  re-checks the character and word gates before writing to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` or `/output/entry.txt`.
- `.makefun/owner.json` — the claim file naming the entrant's wallet.
- `LICENSE` — MIT.

## Run

```sh
python3 -P -s main.py
```
