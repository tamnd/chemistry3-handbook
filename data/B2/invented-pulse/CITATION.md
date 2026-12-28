# Citation

**Invented.** Nobody measured this. A small program, `fetch.py`, lets electrons hop along a row of carriers and prints how many carriers of each kind are loaded. Cite the set as "invented numbers, Chemistry 3.0, data set invented-pulse". Do not use it as evidence about a real mitochondrion or a real carrier.

## What it is

The tables of `lab:rsp-who-stands-where` and of `fig:rsp-oxygen-pulse`, Chapter 10 of B2.

| File | What it holds |
| --- | --- |
| `extract/shares.csv` | six carriers with the names A to F, and the loaded share of each in percent: before oxygen comes, just after, a little later, and in a run that oxygen feeds without an end |
| `extract/pulse.csv` | four carriers, NAD, Q, cytochrome c and the last haem, from 0 to 20 hops after a small portion of oxygen, with the oxygen that is left |

The rules of the hops are at the top of `fetch.py`. The speeds are inventions. Each carrier takes one electron here, and there is one of each. Both are simpler than nature, where NAD and Q take two, and where there is much more of some carriers than of others. The question is a real one: in the 1940s and 1950s Britton Chance built instruments that followed such changes in a fraction of a second (<https://en.wikipedia.org/wiki/Britton_Chance>, the book reference `wikipediachance2026`). No number of his is here. The names NAD, Q and cytochrome c in the second table say which place in the row is meant.

## Uncertainty

A random error with a standard deviation of 1 percent is added to each number of `shares.csv`, and nothing to `pulse.csv`. In the first table two carriers hand their electron to and fro twenty times as fast as a hop, so their shares differ by less than two percent, and the table cannot order them.
