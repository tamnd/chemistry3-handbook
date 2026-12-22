# two-blocks

Two solids that touch and share packets of energy, for the chapter "Why Does Anything Happen?" of P2 (docs/plan/volumes/P2.md, Chapter 4). Nobody tells the program that heat goes from the hot solid to the cold one. It moves packets at random, and the even share comes out of the count of the ways.

A solid is a number of places, and each place holds 0, 1, 2 or more packets of one size. This is the solid of Einstein with equal frequencies in both solids. At each step the program takes two of all the places at random. If the first one has a packet, it goes to the second one. If not, nothing moves and the step still counts.

A step from one arrangement to another has the same chance as the step back. For this reason each arrangement is as frequent as any other in a long run, and a split with q packets in solid A has the share

    W(a, q) W(b, Q - q) / W(a + b, Q),   W(n, q) = (q + n - 1)! / (q! (n - 1)!)

for a and b places and Q packets in all.

What the model leaves out: a step has no length in seconds, a packet can go between any two places and not only between neighbours, and both solids have packets of one size.

## Run

```sh
cd sims
go run ./P2/two-blocks -out P2/two-blocks/out/equal
go run ./P2/two-blocks -a 10 -b 40 -out P2/two-blocks/out/unequal
```

Flags: `-a` and `-b` (places of the solids, 25 and 25), `-qa` and `-qb` (packets at the start, 40 and 10), `-show` (steps of `trace.csv`, 1000), `-steps` (steps that each run counts for `histogram.csv`, 20000), `-runs` (100), `-seed` (1877) and `-out` (the output folder).

## Output

- `trace.csv`: the packets in solid A after each step, in three runs.
- `places.csv`: the packets in each place at the start and after the last step of the first of these runs. The column `solid` is 0 for A and 1 for B.
- `histogram.csv`: how often solid A has a given number of packets, as a part of all the steps, and the share of the ways. Each run first makes 20 steps for each place, which do not count.
- `summary.json`: the parameters, the mean of the packets in A with its standard error, the mean and the spread from the count of the ways, and the part of the ways within 5 packets of the mean.

The first line of each CSV file is a comment with the command that wrote it.

## Values

With 25 and 25 places, solid A has 24.95 +- 0.09 packets on average, and the count of the ways gives 25. With 10 and 40 places it has 9.99 +- 0.07, and the count gives 10. In both cases this is one packet for each place.

## Tests

- The shares of the splits add up to 1, their mean is Q a/(a + b), and for small solids they meet a list of all the arrangements.
- The number of packets stays the same, and no place has less than none.
- The splits of 400 runs meet the exact shares (chi^2).
- Each arrangement of a small system is as frequent as any other.
- `out/` is what the program writes now, byte for byte, and bad flags give an error.

The figure `interactive/quanta-in-two-solids` runs the same model in the page (`sims/web/P2`).
