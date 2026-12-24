---
title: Eight sulfur atoms
---

Anfinsen's group needed years to find out which cysteine is bonded to which. With the places of the atoms you can do it in ten minutes. Then you find out what each bridge is worth. You need a pencil and a calculator, and you touch no substance.

::: lab lab:fld-ribonuclease (Which bridge matters most?) {kind=data data=ribonuclease-bridges}

**Part one: the pairs.** The table gives the distance in ångström between each two of the eight sulfur atoms of cysteine in ribonuclease, computed from the file 7RSA [@wlodawer1988].

| Cys | 40 | 58 | 65 | 72 | 84 | 95 | 110 |
| ---- | ----: | ----: | ----: | ----: | ----: | ----: | ----: |
| 26 | 13.1 | 23.6 | 23.4 | 22.1 | 2.0 | 12.4 | 23.3 |
| 40 | | 29.6 | 26.8 | 26.2 | 12.7 | 2.0 | 28.9 |
| 58 | | | 10.7 | 9.5 | 21.9 | 29.1 | 2.0 |
| 65 | | | | 2.0 | 21.7 | 27.0 | 8.7 |
| 72 | | | | | 20.3 | 26.4 | 7.6 |
| 84 | | | | | | 11.9 | 21.6 |
| 95 | | | | | | | 28.5 |

Table: Distances between the sulfur atoms of the cysteines of ribonuclease, in ångström.

1. Which pairs are bonded? How large is the smallest distance of a pair that is *not* bonded? Is there any doubt?
2. For each bridge count the residues of the loop that it closes, from the first cysteine to the second one, without the first.
3. A chain is open, and its SH groups meet by accident. Which pair would you expect to meet most often? Is it a right one?

**Part two: take one bridge away.** Klink and co-workers made four new forms of ribonuclease. In each one, two cysteines had been replaced by alanine, so that one bridge was missing. All four still folded and still cut RNA. Then they measured the melting temperature and the heat that unfolding takes up [@klink2000].

| Protein | $T_\mathrm{m}$ / K | heat of unfolding / kJ/mol |
| ------------------------ | ----: | ----: |
| all four bridges | 335 | 476 |
| without 65-72 | 316 | 384 |
| without 40-95 | 312 | 323 |
| without 26-84 | 300 | 294 |
| without 58-110 | 299 | 190 |

Table: Melting of ribonuclease with one bridge missing, at pH 6, rounded from the values of the paper.

4. Compute $\Delta G$ of folding at 25 °C (298.15 K) for all five with @eq:fld-stability. Take care with the sign of $\Delta H$.
5. Compute the open share with @eq:fld-unfolded-share.
6. Put a cross for each of the four bridges on squared paper (@fig:fld-lab-plot): the size of the loop from question 2 to the right, and upwards the number of degrees by which $T_\mathrm{m}$ fell. What do you see?

:::

::: figure fig:fld-lab-plot {fig=b1-05-lab-melt-by-hand width=0.85}
The empty plot for question 6. One centimetre to the right is 10 residues, and one centimetre upwards is 10 degrees.
:::

## Compare {#sec:fld-data-compare}

*Question 1.* 26 with 84, 40 with 95, 58 with 110, 65 with 72, all at 2.0 Å. The next distance is 7.6 Å, between 72 and 110. There is no doubt at all.

*Question 2.* The loops have 58, 55, 52 and 7 residues.

*Question 3.* 65 and 72 are only seven places apart. They meet far more often than two that are 80 places apart. This pair is a right one. The next near ones are 58 and 65, also seven apart, and this pair is wrong. So nearness in the chain does not choose the right bridges.

*Questions 4 and 5.*

| Protein | $\Delta G$ at 25 °C / kJ/mol | open share |
| ------------------------ | ----: | ----: |
| all four bridges | −52 | $7 \times 10^{-10}$ |
| without 65-72 | −22 | 0.016 % |
| without 40-95 | −14 | 0.3 % |
| without 26-84 | −1.8 | 32 % |
| without 58-110 | −0.5 | 45 % |

Your numbers may differ in the second digit. For the first line the formula is outside its limit, because 25 °C is 37 degrees below $T_\mathrm{m}$. The better value is −42 (@sec:fld-melting). For the last two it is good, because there 25 °C is close to $T_\mathrm{m}$. These two proteins are half open on your table.

*Question 6.* The bridge with the small loop costs 19 degrees, and the three with large loops cost 23, 35 and 36. So the small loop matters least. That is what the balance lets you expect: a bridge helps because it takes freedom away from the *open* chain, and a large loop takes away more. But the three large loops are nearly the same size and differ by 13 degrees. So the size of the loop is not the whole story. Four crosses are few, and nobody should draw a line through them.

*And the main point.* Each of the four forms still folds. A bridge makes the native shape firmer, and it does not choose it. You have seen this twice now, once from Anfinsen's side and once from this one.
