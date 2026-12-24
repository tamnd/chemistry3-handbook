---
title: One Set of Numbers
---

**A lab on paper.** You need the table below and a calculator. No person has done this lab yet.

## The question

In @sec:rad-rate-each we gave each hydrogen a rate that depends only on its kind. That is a bold claim. A secondary hydrogen in propane should be as easy to take as a secondary one in butane. Is this so? And how far can you trust such a number when the shares are rounded?

Write down a guess before you count: which of the seven rows below gives the least certain rate?

::: lab lab:rad-which-hydrogen (Is it a property of the hydrogen?) {kind=data data=O1/halogen-shares}

**The table.** Each row has one atom, one alkane and the shares of its two products with one halogen atom. "Inner" is the secondary or the tertiary place.

| Row | Atom and alkane | Primary H | Inner H | Primary share in % | Inner share in % | From |
| --- | ------------------------ | ---: | ---: | ---: | ---: | ------------ |
| A | Cl, propane | 6 | 2 | 45 | 55 | [@reusch2023] |
| B | Cl, propane | 6 | 2 | 43 | 57 | [@mcbride2011] |
| C | Cl, butane | 6 | 4 | 28 | 72 | [@providenceradicals2026] |
| D | Cl, 2-methylpropane | 9 | 1 | 64 | 36 | [@mcbride2011] |
| E | Cl, 2-methylpropane | 9 | 1 | 35 | 65 | [@reusch2023] |
| F | Br, propane | 6 | 2 | 3 | 97 | [@reusch2023] |
| G | Br, 2-methylpropane | 9 | 1 | 1 | 99 | [@liu2021] |

**Your work.**

1. Compute the rate for one inner hydrogen in each row with @eq:rad-rate. One primary hydrogen counts as 1.
2. A, B and C are all about a secondary hydrogen and chlorine. How far are the three rates apart?
3. Take the rate from row A only. Foretell the two shares for butane with @eq:rad-share. Do it again with the rate from row B only. Compare both with row C.
4. Each share is rounded to a whole percent, so 45 can be anything from 44.5 to 45.5. Compute the lowest and the highest rate for A and for F.
5. Turn the rates of A, D, F and G into differences between two passes, with $RT = \qty{2.48}{kJ/mol}$.
6. Suppose that a printer exchanges the two shares of one row. Compute the rates that you would get from A, C and D. In which of them would you notice it?

:::

## Compare

Finish your own list before you read on.

| Row | Rate for one inner H | Lowest and highest | Difference of the passes in kJ/mol |
| --- | ---: | ---: | ---: |
| A | 3.67 | 3.59 to 3.74 | 3.2 |
| B | 3.98 | 3.90 to 4.06 | 3.4 |
| C | 3.86 | 3.76 to 3.95 | 3.3 |
| D | 5.06 | 4.95 to 5.17 | 4.0 |
| E | 16.7 | 16.4 to 17.1 | 7.0 |
| F | 97 | 83 to 117 | 11.3 |
| G | 891 | 591 to 1791 | 16.8 |

- **The claim holds, roughly.** The three rates for a secondary hydrogen are 3.67, 3.98 and 3.86. Rounding cannot explain all of this, because the ranges of A and C do not overlap. So either the hydrogens of butane differ a little from those of propane, or the pages took their numbers from different experiments. Be careful with row B. The rates 1 and 4 give 43 and 57 to the last digit, and in row D the rates 1 and 5 give 64 and 36. The lecture has these numbers in a homework, so they can come from a count and not from a flask. A row like this is no test of the rule. For butane, row A foretells 29.0 and 71.0, and row B foretells 27.4 and 72.6. Row C has 28 and 72, and this lies between them.
- **The size of the small share decides.** In row A half a percent more or less changes the rate by 2 %. In row G it can make it twice as large. An almost pure product is good for the chemist who needs it, and bad for the one who measures the rate. @exr:rad-how-choosy shows why.
- **The passes.** The bond energies differ by 10 kJ/mol between a primary and a secondary place, and by 19 between a primary and a tertiary one. For chlorine you found 3.2 and 4.0, a small part of both. For bromine you found 11.3 and 16.8, about as much as the whole. This is the early and the late pass again, seen in four numbers.
- **The exchange.** With its shares exchanged, row A would give 2.45, row C 0.58 and row D 16.0. Row C would look wrong at once, for a secondary hydrogen would be *slower* than a primary one. Row D would be nearly your row E, and you know that story from @sec:rad-printed. But 2.45 for row A looks possible. Without rows B and C nobody would see the mistake.

What have you shown? One number describes the secondary hydrogens of two alkanes to within about 10 %. For a tertiary hydrogen the table has only one alkane, so that number is not tested here. It is a good tool. You have also seen what a check by arithmetic can do and what it cannot. It finds a mistake when the wrong answer is far from the others. It is blind when the wrong answer is a possible one.

One question stays open. A share depends on the temperature, and not every one of these pages says at which temperature its flask was.

## Change one thing

- Foretell the three chlorides of pentane with the rate from row A. (You should get about 21 % 1-chloropentane, 52 % 2-chloropentane and 26 % 3-chloropentane.) Which two of them could a gas chromatograph confuse most easily, and does the table help you there?
- Foretell the bromides of butane with the rate 97. How would the answer change with 83 or with 117?
- Look for one more page about 2-methylpropane and chlorine, in any language. Does it print row D or row E? Write its author a polite letter with one line of arithmetic, if it is row E.
