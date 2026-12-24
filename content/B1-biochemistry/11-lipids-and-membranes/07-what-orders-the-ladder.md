---
title: What orders the ladder?
---

**A lab on paper.** You need ten slips of paper, a pencil and the table below. No person has done this lab yet.

::: lab lab:lip-ladder (What orders the ladder?) {kind=data data=B1/lipid-ladder}

**The question.** Which property of a molecule tells best how fast it crosses a sheet of lipids: its size, or its love of oil? Guess first. I think it is ______ .

**The data.** Anne Walter and John Gutknecht measured the permeability of one kind of sheet for many small molecules at 25 °C [@walter1986]. The sheet was made of the lipids of egg yolk. All ten molecules are in their form without a charge. The number $K$ says how much goes into an oil, hexadecane, for one part in the water.

| Substance | Molar mass, g/mol | $P$, cm/s | $K$ |
| ------------------ | ------------ | ------------ | ------------ |
| ammonia | 17.03 | 0.13 | 0.0022 |
| water | 18.02 | 0.0034 | 0.000042 |
| acetic acid | 60.05 | 0.0069 | 0.00053 |
| urea | 60.06 | 0.0000040 | 0.00000028 |
| propionic acid | 74.08 | 0.035 | 0.0023 |
| propane-1,2-diol | 76.10 | 0.00028 | 0.000064 |
| butyric acid | 88.11 | 0.095 | 0.0087 |
| glycerol | 92.09 | 0.0000054 | 0.0000020 |
| hexanoic acid | 116.16 | 1.1 | 0.14 |
| benzoic acid | 122.12 | 0.55 | 0.053 |

Table: Ten substances and one sheet. The rows are ordered by mass. {#tbl:lip-ten}

**Your work.**

1. **Make the slips.** Write each substance on a slip, with its three numbers. Lay the slips in a column, the largest $P$ at the top. This is the true order. Copy it to a sheet.
2. **Order by size.** Suppose that small molecules are faster. Lay the slips with the smallest mass at the top.
3. **Count the swaps.** Bring this column into the true order. In each step you may only swap two slips that lie one above the other. How many swaps do you need?
4. **Order by oil.** Lay the slips with the largest $K$ at the top, and count the swaps again.
5. **Judge.** The worst possible column needs 45 swaps, and a column that was shuffled needs about 22. What do your two numbers say?
6. **Divide.** Compute $P/K$ for each substance. Which two stand out, and what do these two have in common?

:::

## Compare {#sec:lip-ladder-compare}

1. The true order is hexanoic acid, benzoic acid, ammonia, butyric acid, propionic acid, acetic acid, water, propane-1,2-diol, glycerol, urea.
2. By size you need 27 swaps. That is worse than shuffled slips. In this table the *large* molecules are the faster ones, for they have more oily surface.
3. By oil you need 3 swaps. Ammonia must go up over two acids, and water over propane-1,2-diol.
4. For eight of the ten $P/K$ lies between 3 and 15 cm/s. Water has 81 and ammonia 59. These two are the smallest molecules of the table.

So the love of oil sets the place on the ladder, and it does so over five powers of ten. The smallest sizes give an extra factor of about five to ten. Both parts of @eq:lip-overton are in your slips, $K$ in the order and $D$ in the rest.

::: remark rem:lip-slab (What the number behind it says)
If $P = KD/l$, then $P/K$ is $D/l$. With $l = 3 \times 10^{-7}$ cm and $P/K = 10$ cm/s this gives $D = 3 \times 10^{-6}$ cm²/s. A small molecule in water has about $10^{-5}$ cm²/s. So the inside of a sheet behaves like a liquid that is a few times thicker than water. The oil hexadecane is a good stand-in for the tails, but it is not the same thing.
:::

## What the table can and cannot say {#sec:lip-ladder-limits}

*Nobody asked about charge.* All ten molecules are neutral. Put a slip for Na⁺ with $1.6 \times 10^{-13}$ cm/s and 22.99 g/mol beside them [@vorobyov2014]. By size it comes third, after ammonia and water. In truth it comes last, seven powers of ten below urea. One charge beats everything else in this table.

*Ten is few.* Four of the ten are acids of one family. In a family the longer chain is both larger and oilier, and this makes size look worse than it is.

*The sheet is one sheet.* The lipids of egg yolk are fluid at 25 °C. With stiff tails or with cholesterol all numbers are smaller.

*We typed the numbers* from a picture of the table on BioNumbers [@bionumberspermeability2026], and we did not see the paper itself.
