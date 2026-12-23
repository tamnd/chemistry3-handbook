---
title: An equation with 1399 in it
---

**A lab on paper.** You need this page, a pencil and half an hour. No person has tested it yet.

## The question

There is an old puzzle that chemists give each other. Nine substances have to be balanced, and the first one is a monster:

$$ \ce{[Cr(N2H4CO)6]4[Cr(CN)6]3}, \quad \ce{KMnO4}, \quad \ce{H2SO4} \quad \text{go in,} $$
$$ \ce{K2Cr2O7}, \quad \ce{MnSO4}, \quad \ce{CO2}, \quad \ce{KNO3}, \quad \ce{K2SO4}, \quad \ce{H2O} \quad \text{come out.} $$

Nobody claims that this reaction runs in any flask. It is a puzzle about counting. The largest number in the answer has four digits, and trying numbers will not get you there in a lifetime. With a table it takes ten lines.

Before you start, write down two guesses. How many numbers are free? And how large is the number in front of $\ce{H2SO4}$?

::: lab lab:bal-long (An equation with 1399 in it) {kind=activity materials=none}

1. **Read the monster.** Call it G. Count its atoms of Cr, N, H, C and O. The number 6 outside the round bracket multiplies all that is in it, and so does the 4 outside the square bracket.
2. **Write the table.** One row for each element, one column for each substance. How many rows are there? Is a row for the charge needed?
3. **How many answers?** Suppose that each row says something new. How many numbers are free?
4. **Follow the elements.** Let $g$ molecules of G and $m$ of $\ce{KMnO4}$ go in. Chromium, carbon and nitrogen each sit in one product only. Write the numbers of $\ce{K2Cr2O7}$, $\ce{CO2}$ and $\ce{KNO3}$ with $g$. Then do manganese, potassium, sulfur and hydrogen, in this order.
5. **Close it.** One row is still unused, the oxygen. It gives $m$ from $g$.
6. **Make them whole.** What is the smallest $g$ for which all nine numbers are whole?
7. **Test it.** Count the oxygen on both sides of the arrow, from the formulas and not from your lines.

If four of you do it together, let two do the lines and two do the test, and do not talk until both are ready.

:::

::: figure fig:bal-long-table {fig=f1-03-long-table width=1}
The whole puzzle as a table. Red: a row that meets one product only. Begin with these.
:::

## Compare

**The monster.** Four times six units of $\ce{N2H4CO}$ are 24 units, with 48 N, 96 H, 24 C and 24 O. Three times six $\ce{CN}$ are 18 C and 18 N. There are $4 + 3 = 7$ Cr. So G is $\ce{Cr7N66H96C42O24}$, a formula with 235 atoms.

**The free numbers.** There are eight elements, no charges and nine substances. In @fig:bal-long-table each of the eight rows says something new, so the rank is 8, and $9 - 8 = 1$. There is one answer up to a factor.

**The lines.** They are the same steps as in @sec:row-by-row, only in words:

| Element | What it says | Number |
| --- | --- | --- |
| Cr | half of the chromium atoms | $\ce{K2Cr2O7}$: $3.5g$ |
| C | all the carbon | $\ce{CO2}$: $42g$ |
| N | all the nitrogen | $\ce{KNO3}$: $66g$ |
| Mn | all the manganese | $\ce{MnSO4}$: $m$ |
| K | $m = 2 \times 3.5g + 66g + 2k$ | $\ce{K2SO4}$: $k = \tfrac12(m - 73g)$ |
| S | $m + k$ | $\ce{H2SO4}$: $s = \tfrac12(3m - 73g)$ |
| H | $\tfrac12(96g + 2s)$ | $\ce{H2O}$: $48g + s$ |

::: derivation der:bal-long (The last row)
The oxygen that goes in is $24g + 4m + 4s$. The oxygen that comes out is $7 \times 3.5g + 4m + 2 \times 42g + 3 \times 66g + 4k + (48g + s)$. The $4m$ stands on both sides and goes out. The multiples of $g$ on the right are $24.5 + 84 + 198 + 48 = 354.5$, so
$$ 24g + 4s = \qty{354.5}{}g + 4k + s. $$
The sulfur row says $k = s - m$. Put it in, and collect: $4m = 330.5g + s$. Now use $s = 1.5m - 36.5g$:
$$ \qty{2.5}{}m = 294g, \qquad m = \qty{117.6}{}g. $$
:::

**Whole numbers.** $117.6$ is $588/5$, so $g$ must be a multiple of 5. The $3.5g$ needs an even $g$. The smallest number that is both is 10. That is where the 10 comes from. With it,

$$ \nu = (-10,\ -1176,\ -1399,\ 35,\ 1176,\ 420,\ 660,\ 223,\ 1879). $$ {#eq:bal-long}

**The test.** @fig:bal-long-check adds up the oxygen. Both sides have 10,540 atoms.

::: figure fig:bal-long-check {fig=f1-03-long-check width=1}
The oxygen atoms of the long equation, substance by substance. The two bars have the same length.
:::

We did the puzzle a second time with a program that does row steps with fractions. It gives the same nine numbers.

::: lean der:bal-long
**A computer checked this.** Lean checked that nine whole numbers balance the table in @fig:bal-long-table exactly when they are a whole multiple of the nine numbers in @eq:bal-long. So no smaller whole numbers do it. The table went in as it is. That somebody has counted the atoms of G in the right way, and that such a reaction runs, is not a part of the proof.
:::

How near was your guess for $\ce{H2SO4}$? Most people think that the numbers in an equation stay small. They do, as long as the formulas are small.

## Change one thing

- Suppose you miscount the monster and find 95 H in place of 96. Go through the lines again with $47.5g$ for the hydrogen. You get $m = 117.4g$, and with $g = 10$ the numbers are whole again: 1174 of $\ce{KMnO4}$ and 1396 of $\ce{H2SO4}$. Your test of the oxygen will be perfect. What does that say about such a test?
- Leave the $\ce{CO2}$ out of the list. How many numbers are free now? What does the row of carbon say?
- Put $\ce{NO2}$ on the list as a tenth substance. How many numbers are free, and who has to choose?
