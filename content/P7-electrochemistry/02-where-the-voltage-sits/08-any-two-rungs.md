---
title: Any two rungs
---

**A lab on paper.** You need the table below and a calculator or a spreadsheet. The numbers come from the data set of Volume P2. No person has compared them with the pages of the report yet.

## The question

Ten numbers can predict 45 cells. That sounds like something for nothing. It works only if each electrode brings its own part to every cell, and never cares who the partner is. You compute the 45 voltages, and then you lay a second table beside them. Where the two disagree, you find out *which electrode* is to blame, without going near a cell.

::: lab lab:sit-any-two-rungs (Ten numbers and forty-five cells) {kind=data data=P2/nbs-270 materials=none}

The Gibbs energies of formation are for 25 °C, from the tables of the National Bureau of Standards [@wagman1968]. For a metal, for $\ce{Br2}$ as a liquid and for $\ce{Cl2}$ the value is zero.

| Couple | Taking electrons | $\Delta_\mathrm{f}G^\circ$, kJ/mol |
| ------------ | ------------------------ | ------------------------ |
| magnesium | $\ce{Mg^2+ + 2e- -> Mg}$ | $\ce{Mg^2+}$ −454.8 |
| zinc | $\ce{Zn^2+ + 2e- -> Zn}$ | $\ce{Zn^2+}$ −147.06 |
| iron | $\ce{Fe^2+ + 2e- -> Fe}$ | $\ce{Fe^2+}$ −78.90 |
| lead | $\ce{Pb^2+ + 2e- -> Pb}$ | $\ce{Pb^2+}$ −24.43 |
| silver chloride | $\ce{AgCl + e- -> Ag + Cl-}$ | $\ce{AgCl}$ −109.79, $\ce{Cl-}$ −131.23 |
| copper | $\ce{Cu^2+ + 2e- -> Cu}$ | $\ce{Cu^2+}$ 65.49 |
| two irons | $\ce{Fe^3+ + e- -> Fe^2+}$ | $\ce{Fe^3+}$ −4.7, $\ce{Fe^2+}$ −78.90 |
| silver | $\ce{Ag+ + e- -> Ag}$ | $\ce{Ag+}$ 77.11 |
| bromine | $\ce{Br2 + 2e- -> 2Br-}$ | $\ce{Br-}$ −103.96 |
| chlorine | $\ce{Cl2 + 2e- -> 2Cl-}$ | $\ce{Cl-}$ −131.23 |

**Your work.**

1. Compute $E^\circ = -\Delta G/(zF)$ for each couple, with $F = \qty{96.485}{kJ/(V mol)}$. Round to a millivolt. Watch the signs of the last two.
2. Move all ten numbers to the ruler of silver chloride.
3. Make a triangle: the couples in their order at the left and along the top, and in each field the voltage of the cell. Do it once with the first ruler and once with the second.
4. In how many of the 45 cells does zinc give the electrons? Which cell has the largest voltage, and which the smallest?
5. The second table is below [@wikipediastandardpotentials2026]. Compute the cells zinc with copper, zinc with silver, iron with silver chloride and magnesium with copper from it. Compare.
6. Decide which couples the two tables do not agree on. Say how you know that it is this couple and not its partner.

| Couple | Mg | Zn | Fe | Pb | AgCl | Cu | two irons | Ag | $\ce{Br2}$ | $\ce{Cl2}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| second table, V | −2.372 | −0.7618 | −0.44 | −0.126 | 0.2223 | 0.337 | 0.771 | 0.7996 | 1.066 | 1.36 |

:::

Do your own work first. The rest of the page has our results.

## Compare

| Couple | against hydrogen, V | against silver chloride, V |
| --- | --- | --- |
| magnesium | −2.357 | −2.579 |
| zinc | −0.762 | −0.984 |
| iron | −0.409 | −0.631 |
| lead | −0.127 | −0.349 |
| silver chloride | 0.222 | 0 |
| copper | 0.339 | 0.117 |
| two irons | 0.769 | 0.547 |
| silver | 0.799 | 0.577 |
| bromine | 1.077 | 0.855 |
| chlorine | 1.360 | 1.138 |

::: figure fig:sit-any-two-rungs {fig=p7-02-any-two-rungs width=1}
The 45 voltages that ten couples can give with each other, in volts, from [@wagman1968]. The couple at the left gives the electrons. The fields with a frame differ by more than 10 mV from the second table.
:::

**The triangle.** Both rulers give the same 45 numbers. If yours differ by a millivolt, you rounded before you subtracted. Zinc gives the electrons in eight of its nine cells, in all but the one with magnesium. The largest voltage is that of magnesium and chlorine, 3.717 V. The smallest is that of the two irons with silver, 0.030 V.

**The second table.**

| Cell | from ten Gibbs energies, V | from the second table, V | difference, mV |
| --- | --- | --- | --- |
| zinc with copper | 1.101 | 1.099 | 2 |
| zinc with silver | 1.561 | 1.561 | 0 |
| iron with silver chloride | 0.631 | 0.662 | −31 |
| magnesium with copper | 2.696 | 2.709 | −13 |

**Who is to blame?** (The table subtracts the printed numbers.) Look at the frames in @fig:sit-any-two-rungs. They do not lie about at random. They stand in rows and columns: iron, magnesium and bromine. Zinc agrees with silver, silver with chlorine and chlorine with lead. As soon as iron comes in, about 30 mV are off. So it is iron, and not its nine partners. If you leave these three couples out, 21 cells remain, and all of them agree within 5 mV.

**Which table is right about iron?** We do not know, and the triangle cannot tell. It says only that the two differ. We also do not know how far they are independent, because the second one collects its values from several handbooks. A new measurement with a source and a date would help. A third table would not, if it copied one of the two.

**What does 31 mV cost?** For two electrons it is $2 \times 96.485 \times 0.031 = \qty{6.0}{kJ/mol}$. In a constant of balance it is a factor of 11. A difference that looks small on a ruler of volts is large in chemistry.

## Change one thing

- Change the value of $\ce{Zn^2+}$ by 1 kJ/mol. How many of the 45 cells change, and by how much? What if you change $\ce{Cl-}$ by 1 kJ/mol?
- Take copper as the zero. Which couples are negative now?
- Find the pair of cells in the triangle whose voltages add up to that of a third cell. How many such sets of three are there? You need no list. Count the ways to pick three couples from ten.
