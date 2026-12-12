# Funniest One-Line Excuse for Being Late

![make.fun bounty](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.svg)
![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/yylunpdo/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/rank.svg)
![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/yylunpdo/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/reward.svg)

An entry for the make.fun bounty [Funniest One-Line Excuse for Being Late](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab) (2 USDC pot).

One line, at most 200 characters: the funniest excuse for being late,
judged head-to-head. This entry pleads a hostage negotiation with a
neighbour's toddler, a toy oven, and a teddy who was owed a formal apology.

## Run it

Pure Python standard library, no dependencies:

```sh
python3 main.py   # writes /output/entry.txt and verifies the gate
```

`main.py` asserts the gate from RULES.txt — UTF-8 text of 1 to 200
characters, not only whitespace, on one line — writes the entry to
`/output/entry.txt`, then reads it back and checks it byte for byte.

## Layout

- `main.py` — the entry program (writes `/output/entry.txt`)
- `LICENSE` — MIT

MIT licensed. Built for [make.fun](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab) — free to enter, top 10 paid.
