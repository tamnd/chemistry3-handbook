---
title: How far along is each bond?
---

**A lab on paper.** You need a pencil, graph paper and a calculator, or a spreadsheet. All lengths are measured, and most of them come from a database of NIST.

## The question

A bond with one and a half pairs is between a single and a double bond. But where between? In the middle, as the number says? In this lab you ask nine bonds.

Take a road from the single bond to the double bond. At the single bond you have gone 0 % of the way, and at the double bond 100 %. For two carbon atoms the road begins at 153.6 pm and ends at 133.9 pm, so it is 19.7 pm long. A bond of 150 pm has gone $153.6 - 150 = 3.6$ pm. That is $3.6/19.7 = 18$ % of the way.

::: lab lab:rng-lengths (Between single and double) {kind=data data=bond-lengths-18}

**The ends of the roads,** in picometres.

| Bond | Single (0 %) | Double (100 %) | Length of the road |
| ---------- | -------------------------- | -------------------------- | ------------ |
| C and C | 153.6 in $\ce{C2H6}$ | 133.9 in $\ce{C2H4}$ | 19.7 |
| C and O | 142.7 in $\ce{CH3OH}$ | 120.5 in $\ce{CH2O}$ | 22.2 |
| O and O | 145.2 in $\ce{H2O2}$ | 120.8 in $\ce{O2}$ | 24.4 |
| N and O | 145.3 in $\ce{NH2OH}$ | 120.9 in HNO | 24.4 |

**The nine bonds.**

| Bond | Length (pm) | Pairs, from your drawings | Way that the count foretells (%) | Way that the ruler finds (%) |
| ------------------------------ | ------------ | ------------ | ------------ | ------------ |
| C-C in benzene | 139.7 | 1½ | 50 | |
| C-C in graphite | 142.3 | | | |
| C-O in the carbonate ion | 128.6 | | | |
| O-O in ozone | 127.8 | | | |
| N-O in the nitrate ion | 124.2 | | | |
| N-O in $\ce{NO2}$ | 119.3 | | | |
| N-O in $\ce{N2O}$ | 118.4 | | | |
| C-O in $\ce{CO2}$ | 116.2 | | | |
| long C-C in $\ce{C8H8}$ | 147.0 | 1 | 0 | |

The lengths are from [@nistgeometry2022], except these: $\ce{H2O2}$ [@herberth2021], graphite [@trucano1975], the carbonate ion in calcite [@graf1961], and the nitrate ion in sodium nitrate [@paul1972].

**Your work.**

1. **Draw.** For each molecule draw all good Lewis structures in which only the pairs change their places. Then take the mean of the pairs in the bond, as in @ex:rng-ozone. For graphite each carbon atom has four pairs for three neighbours. For $\ce{N2O}$ the atoms stand in the order N-N-O, and there are two good drawings. The molecule $\ce{NO2}$ has 17 outer electrons, an odd number. So the four steps stop there, and one electron stays single at N (@sec:shr-odd-number). It also has two good drawings.
2. **Foretell.** One pair is 0 % and two pairs are 100 %. So one and a half pairs are 50 %. Fill the fourth column.
3. **Measure.** Compute how far along each bond is, and fill the last column.
4. **Plot.** Put the way from the count on the axis that goes to the right, and the way from the ruler on the axis that goes up. Draw the line on which both are equal. Where do your points lie?

:::

::: figure fig:rng-lab-plot {fig=s14-07-data-lab-bond-lengths width=1}
Axes for your points. The line is the place where the count and the ruler agree. One point is drawn for you: the long bond in $\ce{C8H8}$.
:::

## Compare {#sec:rng-lengths-compare}

Do your own work first.

| Bond | Pairs | Count (%) | Ruler (%) |
| ------------------------------ | ------------ | ------------ | ------------ |
| C-C in benzene | 1½ | 50 | 71 |
| C-C in graphite | 1⅓ | 33 | 57 |
| C-O in the carbonate ion | 1⅓ | 33 | 64 |
| O-O in ozone | 1½ | 50 | 71 |
| N-O in the nitrate ion | 1⅓ | 33 | 86 |
| N-O in $\ce{NO2}$ | 1½ | 50 | 107 |
| N-O in $\ce{N2O}$ | 1½ | 50 | 110 |
| C-O in $\ce{CO2}$ | 2 | 100 | 119 |
| long C-C in $\ce{C8H8}$ | 1 | 0 | 34 |

- **Between.** The count says "between single and double" for seven bonds. For five of them the ruler agrees: benzene, graphite, ozone, carbonate and nitrate. In $\ce{NO2}$ and in $\ce{N2O}$ the bond is even shorter than the double bond in HNO.
- **Never the middle.** All nine points lie above the line. A part of a second pair shortens a bond more than its share. Benzene and ozone have different atoms, and both have gone 71 % of the way. With only two such bonds this can be luck.
- **Look at the last row.** The long bond in $\ce{C8H8}$ is a plain single bond in the drawing, and yet it has gone a third of the way. One reason: its two carbon atoms have three neighbours each, and those of ethane have four. So "single bond" is not one length. Your answer depends on where you let the road begin.

So what is the count good for? It tells you *which* bonds are alike and that they are *between*. It does not tell you the length.

## Change one thing

Let the road for carbon begin at 147.0 pm and not at 153.6 pm. How far along is benzene now? Which of your sentences still stand?

The new road is $147.0 - 133.9 = 13.1$ pm long, and benzene has gone $147.0 - 139.7 = 7.3$ pm of it. That is 56 %. Graphite has gone 36 %, where the count says 33 %. So for carbon "never the middle" becomes "nearly the middle". What still stands is that both bonds are between a single and a double bond.
