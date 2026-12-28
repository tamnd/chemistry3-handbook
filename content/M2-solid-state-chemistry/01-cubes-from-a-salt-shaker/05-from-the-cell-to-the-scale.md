---
title: From the cell to the scale
---

A cell of salt is so small that $5.6 \times 10^{18}$ of them fit into one cubic millimetre. A kitchen scale is so coarse that it does not notice a single grain. Between these two there is a bridge, and one line of arithmetic goes over it. It is the most useful test in the whole volume. Somebody shows you a cell, with colours and balls, and says that a solid looks like this. You take a pencil and ask: *would it have the right weight?*

## One number that both can give {#sec:cub-one-number}

The density is the same for a cell and for a spoonful, because the spoonful is made of cells and of nothing else. So compute it for one cell.

- What is in it? $Z_\mathrm{f}$ formula units. In many papers this number is called $Z$. We add the small f, because $Z$ is already the number of protons in a nucleus.
- What do they weigh? One mole of formula units has the mass $M$. So one unit has $M/N_\mathrm{A}$, and the cell has $Z_\mathrm{f}$ times as much.
- How large is the cell? A cube has $V = a^3$. A box with three right angles has $V = abc$. If one angle $\beta$ is slanted, it is $V = abc\sin\beta$.

Divide the mass by the volume:
$$ \rho = \frac{Z_\mathrm{f}\,M}{N_\mathrm{A}\,V}. $$ {#eq:cub-density}

::: figure fig:cub-cell-to-scale {fig=m2-01-cell-to-scale width=1}
From the cell to the density in five boxes, with the numbers of salt. Everything on the left side comes from X-rays and from the table of masses, and the last box can be tested with a balance.
:::

::: example ex:cub-density-of-salt (The density of salt, without a scale)
**A weight from a length.** *The cube of salt has the edge 564.01 pm and holds four NaCl. Which density follows?*

*Solution.* With $M = \qty{58.44}{g/mol}$ and $a = \qty{564.01}{pm}$ and with $Z_\mathrm{f} = 4$ we get
$$ \rho = \frac{Z_\mathrm{f}M}{N_\mathrm{A}a^3} = \qty{2.16}{g/cm^3}. $$

*Check.* The Handbook of Mineralogy gives 2.168 g/cm³ for a measured piece of rock salt [@handbookhalite], and we computed 2.164. The two agree within two parts in a thousand. No scale was used for the one, and no X-rays for the other.
:::

W. L. Bragg went over this bridge in the other direction. In 1913 nobody knew the edge of any cell, because nobody knew the length of an X-ray wave. But he knew the density of salt, the molar mass and the number $N_\mathrm{A}$. When he had found that four NaCl sit in the cube, @eq:cub-density gave him $a$, and from $a$ he had the wavelength [@bragg1922]. The first ruler for atoms was made with a balance.

## A table, and an old unit {#sec:cub-a-table}

Here are the cells that you will meet again and again. In the records the edges stand in ångström, a unit that is as old as the first cells and is still in use. One ångström, 1 Å, is 100 pm or 0.1 nm. In this volume all lengths stand in picometres. Only this table has both.

| Solid | Record | Edge in Å, as in the record | Edge in pm | $Z_\mathrm{f}$ | Density from the cell, g/cm³ |
| ---------------- | ---------- | ------------ | ------------ | ----- | ------------ |
| NaCl | 9003308 | 5.6401 | 564.01 | 4 | 2.164 |
| KCl | 9003112 | 6.2879 | 628.79 | 4 | 1.992 |
| CsCl | 9008789 | 4.123 | 412.3 | 1 | 3.989 |
| CaF₂ | 2300449 | 5.4632 | 546.32 | 4 | 3.180 |
| ZnS, sphalerite | 9000107 | 5.4093 | 540.93 | 4 | 4.089 |
| TiO₂, rutile | 9004141 | 4.593; 2.959 | 459.3; 295.9 | 2 | 4.249 |
| Cu | 5000216 | 3.615 | 361.5 | 4 | 8.935 |
| Si | 9011998 | 5.4309 | 543.09 | 8 | 2.329 |
| C, diamond | 9011997 | 3.5670 | 356.70 | 8 | 3.516 |

The records are open to everybody in the Crystallography Open Database, under the numbers of the table [@cod9003308; @cod9003112; @cod9008789; @cod2300449; @cod9000107; @cod9004141; @cod5000216; @cod9011998; @cod9011997].

Rutile is no cube. Its box has a square base with $a = b$, and a shorter height $c$, so $V = a^2c$. A cell of this form is called *tetragonal*.

Look at sodium chloride and potassium chloride. K⁺ is heavier than Na⁺, and yet potassium chloride is the lighter solid. The larger ion makes the box larger, and the box has the third power of the edge. This happens often, and a table of molar masses does not tell you.

## When the two do not agree {#sec:cub-do-not-agree}

A test is worth something only when it can fail. Here are three solids. For each of them one person computed the density from the cell and another one measured it. The measured densities are from the Handbook of Mineralogy [@handbookcopper; @handbookrutile].

| Solid | From the cell, g/cm³ | Measured, g/cm³ | Cell against scale |
| ---------------- | ------------ | ------------ | ------------ |
| copper | 8.94 | 8.95 | −0.2 % |
| rutile | 4.25 | 4.23 | +0.4 % |
| an invented oxide MO | 6.02 | 5.78 | +4.1 % |

::: figure fig:cub-fails {fig=m2-01-the-solid-that-fails width=1}
The density from the cell divided by the measured one. Copper and rutile lie on the line at 1. The oxide MO is invented, and its cell is four percent too heavy.
:::

Copper and rutile pass. For the oxide something is wrong, and now you are a detective. Four things can be guilty, and each of them leaves its own trace.

*The edge.* The density has $a^3$ in it. If the edge is 1 percent too short, the density is 3 percent too large. An X-ray record is usually good to a few parts in ten thousand, so an edge that is wrong by more than 1 percent means a mistake, or another sample.

*The number of formula units.* If you count 4 and there are 2, the density is not off by a few percent. It is off by a factor of two. So a small misfit is never a wrong count in a simple cell.

*The piece on the scale.* It can have small holes with air in them, or some dirt. Then the scale shows too little, and nothing is wrong with the cell.

*The cell is not full.* Perhaps one ion out of twenty is missing, here and there, without a pattern. X-rays look at billions of cells at once, so they show the mean of all cells and hide the gap. The scale does not hide it.

The last one sounds like an excuse. It is a real case, and an important one. There is an oxide of iron whose crystals always lack some of their iron, so its formula is not exactly FeO. You will find the missing ions in Chapters 9 and 10. There a density with three good figures will tell you more than a picture.

::: check chk:from-the-cell-to-the-scale
1. Which of the four would you test first for the invented oxide, and how?
2. A record has an edge that is 0.1 percent too long. How far off is the density?
3. A pupil finds 1.08 g/cm³ for salt. What did he most likely do?
:::
