---
title: Summary
---

An instrument gives you a text and not a table. The table is what you make of it, with rules, and the rules can be wrong. @fig:fil-summary has the way from the light to a table that a stranger can use.

::: figure fig:fil-summary {fig=f5-03-summary-files width=1}
The whole chapter in one line: look, read, ask, mend by a program, and lay a card beside it.
:::

1. *Look before you calculate.* Six questions find most faults: how many lines, the first ten, the last ten, the separator, the smallest and the largest value, and the fields that are no number (@alg:fil-look-first).
2. *A reader stops when it does not understand.* It says the line, the column and what it found (@sec:fil-stop). An empty field is a gap and no zero, and it keeps its place (@sec:fil-empty).
3. *A packed line can be opened by hand.* A letter begins each piece and is its first digit. Steps are short, but one lost character spoils all that follow, and the last value is there to notice it (@sec:fil-one-lost).
4. *The raw file stays.* Each change is a program that reads the old file and writes a new one, counts what it did and checks the result (@law:fil-raw-stays). What the file does not say goes onto a card, and what you do not know stays open (@def:fil-metadata).

These rules hold for a balance as well as for a satellite. They cost minutes. A result that rests on a file which a helpful program changed can cost a year.

## Formulas

| Formula | What it is good for | When it fails |
| ------------------------ | ------------------------ | ------------------------ |
| $N = (t_\text{end} - t_\text{start})/\Delta t + 1$ | how many lines there must be | if the steps are not equal |
| $\Delta x = (x_\text{last} - x_\text{first})/(N - 1)$ | the places x of a spectrum that writes only y | if the instrument has no equal steps |
| $y_n = y_1 + \sum_{k=2}^{n} d_k$ | readings from steps, and the check at the end | if one sign is lost, then all values behind it are wrong |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------- | ------------ |
| $N$ | number of readings | @sec:fil-count-lines |
| $\Delta t$, $\Delta x$ | step between two readings, in the unit of the column | @sec:fil-count-lines |
| $d_k$ | step from the reading before to the reading $k$ | @sec:fil-differences |
| `NaN` | a value for "not a number", our sign for a gap | @sec:fil-empty |
| `YFACTOR` | what each whole number y must be multiplied by | @sec:fil-jcamp |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. Which six questions do you ask a new file? (@sec:fil-six-questions)
2. Why does a strict reader help you more than a kind one? (@sec:fil-stop)
3. What is the difference between `3;;7` and `3;0;7`? (@sec:fil-empty)
4. What does the `T` in a packed line count? (@sec:fil-packing)
5. Which three fields of a card are forgotten most often? (@sec:fil-card)
6. How did we know that the 13 times were mended rightly? (@sec:fil-mended)
