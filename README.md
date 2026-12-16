# The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up

A make.fun micro-bounty entry: a single funny line, delivered in the
bed's own voice, excusing why it refuses to let you get up. The joke
stages a tiny courtroom-and-union standoff — gravity, the warm blanket,
and the pillow conspire, the cold floor loses the vote, and Monday
arrives to cross-examine you before coffee.

## Run

```sh
python3 main.py
```

The program validates the line against the entry gate (UTF-8 text,
exactly one line, 1–280 characters, not only whitespace), then writes
it to `/output/entry.txt` with mode `0644`. Outside the make.fun
harness, where `/output` may not be writable, it falls back to
`./entry.txt`. It also prints the line and its character count.

## The line

> I didn't trap you — gravity held the door, the blanket bribed you with warmth, your pillow negotiated 'five more minutes,' and the cold floor lost the vote before Monday could cross-examine you pre-coffee.
