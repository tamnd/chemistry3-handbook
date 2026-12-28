---
title: Read the Errors
---

Here there is no substance, only numbers. Somebody has made eight plastics, dissolved them, measured the spectra and printed a table. You read who made the choice. You need a pencil and a pocket calculator, or a program with a table.

## The question {#sec:zng-errors-question}

*Do these gates decide by themselves, or does the chain decide?*

The catalysts are of the solid kind, titanium on magnesium chloride. The letters A to D are four families of catalysts, and 1 and 2 are two different additions in the solid [@li2026pentads]. The numbers are percent of all methyl groups. The rest up to 100 is spread over other windows, and the table in the data folder has those as well.

| Sample | *mmmm* | *mmmr* | *mmrr* | *mrrm* |
| --- | ---: | ---: | ---: | ---: |
| A-1 | 88.46 | 3.52 | 1.39 | 1.16 |
| A-2 | 90.23 | 2.13 | 2.07 | 1.05 |
| B-1 | 89.29 | 2.85 | 1.89 | 0.97 |
| B-2 | 93.05 | 2.36 | 1.32 | 0.61 |
| C-1 | 92.27 | 1.73 | 1.59 | 0.73 |
| C-2 | 92.89 | 1.65 | 0.71 | 0.76 |
| D-1 | 87.85 | 3.92 | 1.69 | 0.49 |
| D-2 | 89.35 | 2.41 | 2.33 | 1.02 |

Table: Shares of four windows in eight samples of polypropylene, measured with carbon-13 [@li2026pentads].

::: lab lab:zng-read-the-errors (Eight plastics) {kind=data data=pentads}

1. *Foretell.* Which ratio *mmmr* : *mmrr* : *mrrm* do you expect if the gate decides? Which one if the last unit decides?
2. *Divide.* For each sample divide *mmmr* and *mmrr* by *mrrm*. Write the ratios into a table.
3. *Sort.* Which samples are near to 2 : 2 : 1? Which are not?
4. *Doubt.* In the paper the last digit of *mrrm* is a hundredth of a percent. Suppose that the area of this small line is wrong by 0.10. How far do the ratios of A-2 move?
5. *Foretell again.* If there is only one kind of gate, *mrrm* is nearly the share of wrong units, $e$, and *mmmm* is nearly $1 - 5e$. Compute this *mmmm* for A-2 and for D-1. Compare with the table.
6. *Judge.* Write one sentence for each sample: "one gate fits", "one gate does not fit", or "I cannot say".

:::

## Compare {#sec:zng-errors-compare}

| Sample | *mmmr* / *mrrm* | *mmrr* / *mrrm* | *mmmm* foretold | measured |
| --- | ---: | ---: | ---: | ---: |
| A-1 | 3.0 | 1.2 | 94 | 88.5 |
| A-2 | 2.0 | 2.0 | 95 | 90.2 |
| B-1 | 2.9 | 1.9 | 95 | 89.3 |
| B-2 | 3.9 | 2.2 | 97 | 93.1 |
| C-1 | 2.4 | 2.2 | 96 | 92.3 |
| C-2 | 2.2 | 0.9 | 96 | 92.9 |
| D-1 | 8.0 | 3.4 | 98 | 87.9 |
| D-2 | 2.4 | 2.3 | 95 | 89.4 |

Table: What we got. The foretold shares use the full formula of @exr:zng-shares-by-rule.

A-2, C-1 and D-2 are near to 2 : 2 : 1. An error of 0.10 in *mrrm* moves the first ratio of A-2 between 1.9 and 2.2. So "2.4" is a little too far for this error only, and "2.0" could be luck.

In no sample does *mmrr* vanish, as it should if the last unit decided. So the gate decides. But look at the last two columns. *All* measured shares of *mmmm* lie below the foretold ones, by 3 to 10 percentage points. One kind of gate cannot do that. Some gates on the crystal are good and some are bad, and the bad ones spoil whole pieces of chain.

D-1 is the worst case. It has the *fewest* of the errors that a good gate makes, one in 200 units, and yet the lowest *mmmm*. Whoever looks only at *mrrm* would call it the best plastic of the eight.

## Change one thing {#sec:zng-errors-change}

Mix two chains by computation. Take 90 parts of a plastic from a gate with $p = 0.99$ and 10 parts of one that has no order at all, where each unit falls like a coin. Which ratio *mmmr* : *mmrr* : *mrrm* do you get? Is it still 2 : 2 : 1? (Compute first, and think afterwards why it had to be so.)
