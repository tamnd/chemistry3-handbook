---
title: Eighteen lengths
---

**A lab on paper.** You need a pencil, graph paper and a calculator, or a spreadsheet. The lengths are measured, and each one comes from its own page of a database of NIST.

## The question

@sec:lew-length-and-strength said that more pairs make a bond shorter, and it gave you one or two molecules for each count. That is a claim with few witnesses. Here are eighteen bonds. Can your pencil put them in order before you see a ruler? And is there a rule for *how much* shorter a bond gets, one that works for carbon and for oxygen alike?

::: lab lab:lew-lengths (Rank them, then measure them) {kind=data data=bond-lengths-18}

**The molecules.** Cover the table below. Draw each of these, and count the pairs in the bond between the two heavy atoms. When there are several good drawings, take the mean.

| Couple | Molecules |
| --- | --- |
| C and C | $\ce{C2H6}$, $\ce{C6H6}$, $\ce{C2H4}$, $\ce{C2H2}$ |
| C and O | $\ce{CH3OH}$, $\ce{H2CO}$, $\ce{CO2}$, CO |
| N and N | $\ce{H2NNH2}$, $\ce{N2O}$, $\ce{N2}$ |
| O and O | $\ce{H2O2}$, $\ce{O3}$, $\ce{O2}$ |
| N and O | $\ce{H2NOH}$, $\ce{N2O}$, $\ce{NO2}$, HNO |

**The lengths,** in picometres. All are from [@nistgeometry2022], except the one of $\ce{H2O2}$ [@herberth2021].

| C and C | | C and O | | N and N | | O and O | | N and O | |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\ce{C2H6}$ | 153.6 | $\ce{CH3OH}$ | 142.7 | $\ce{H2NNH2}$ | 144.6 | $\ce{H2O2}$ | 145.2 | $\ce{H2NOH}$ | 145.3 |
| $\ce{C6H6}$ | 139.7 | $\ce{H2CO}$ | 120.5 | $\ce{N2O}$ | 112.8 | $\ce{O3}$ | 127.8 | $\ce{N2O}$ | 118.4 |
| $\ce{C2H4}$ | 133.9 | $\ce{CO2}$ | 116.2 | $\ce{N2}$ | 109.8 | $\ce{O2}$ | 120.8 | $\ce{NO2}$ | 119.3 |
| $\ce{C2H2}$ | 120.3 | CO | 112.8 | | | | | HNO | 120.9 |

**Your work.**

1. **Rank.** In each couple put the bonds in order by their number of pairs, the fewest first. Then uncover the lengths. In which couples does the length fall whenever the count goes up?
2. **Shorten.** In each couple subtract every length from that of the single bond. This is the number of picometres that the extra pairs took off.
3. **Draw.** Plot the shortening against the number of pairs, for the first four couples only. Use one sign for each couple. Do the couples lie on four different curves, or near a common one?
4. **Make a rule.** Take the mean shortening for one and a half, for two and for three pairs. Does the third pair take off as much as the second?
5. **Test it.** Use your rule to foretell the lengths in the fifth couple from its single bond, 145.3 pm. Which bonds hit, and which miss?

:::

## Compare {#sec:lew-eighteen-compare}

Do your own work first.

- **Rank.** In the first four couples each step up in the count makes the bond shorter. The fifth couple breaks the order: HNO has more pairs than $\ce{N2O}$ and $\ce{NO2}$ have between N and O, and it is longer. Two bonds with the same count can still differ: $\ce{H2CO}$ and $\ce{CO2}$ have two pairs each, and 4.3 pm lie between them.
- **Shorten.** The numbers are in the table. The last line has the means.

| Couple | 1½ pairs (pm) | 2 pairs (pm) | 2½ pairs (pm) | 3 pairs (pm) |
| --- | --- | --- | --- | --- |
| C and C | 13.9 | 19.7 | | 33.3 |
| C and O | | 22.2 and 26.5 | | 29.9 |
| N and N | | | 31.8 | 34.8 |
| O and O | 17.4 | 24.4 | | |
| Mean | 15.7 | 23.2 | 31.8 | 32.7 |

- **The rule.** The second pair takes off about 23 pm and the third only about 10 more. Half a pair takes off 16, more than half of the 23. So the curve is steep at first and then gets flat, as in @fig:lew-lab-lengths. Each new pair pulls the nuclei closer, and the closer they are, the harder they push back.
- **The test.** The rule foretells 122 pm for HNO, and 120.9 pm is measured. That is a hit. For $\ce{N2O}$ and $\ce{NO2}$, with one and a half pairs, it foretells 130 pm. Measured are 118.4 and 119.3 pm. Both miss by 10 pm or more, much more than any point of the first four couples.

::: figure fig:lew-lab-lengths {fig=p1-10-lab-lengths width=1}
How many picometres the extra pairs take off a single bond. Filled points: fourteen bonds of four couples. The line joins their means at 1, 1½, 2 and 3 pairs. Open circles: the three bonds between N and O, which had no part in the line. Data [@nistgeometry2022; @herberth2021].
:::

**What does the miss mean?** Look at your drawings of $\ce{N2O}$ and $\ce{NO2}$. In both a nitrogen atom with a plus stands beside an oxygen atom with a minus. HNO has no formal charges. Could the pull between unlike charges make the bond shorter than the count of the pairs says? Two other molecules warn you to be careful. Ozone and carbon monoxide have a plus beside a minus too, and both lie within 3 pm of the mean. So this is a guess that fits two bonds and fails at two others. The dots found the two strange bonds. They do not explain them.

**How good are the numbers?** The molecules vibrate, and so there are several ways to say what "the length" is: the lowest point of the curve of @sec:bon-two-numbers, or a mean over the vibration. The pages of the database do not use one way for all. For $\ce{N2}$ and $\ce{O2}$ they give the lowest point. The differences are mostly under one picometre. The worst case is hydrogen peroxide: an older value on the page of the database is 147.5 pm, and we took a younger one, 145.2 pm. That is a gap of 2.3 pm. The two misses are more than four times as large.

## Change one thing

- Take the ring of six carbon atoms out of the data. How much does the mean for one and a half pairs move? What does this tell you about a mean of two numbers?
- The nitrate ion has 4/3 pairs in each bond and a length of 124.2 pm. Read the value for 4/3 off the line. Is nitrate a hit, or does it join the two that miss?
- Fluorine has a single bond of 141.2 pm. Can you use the rule to foretell a double bond between two fluorine atoms? First draw it.
