---
title: Eight bonds and two errors
---

**A lab on paper.** You need squared paper, a ruler and a calculator. A program computed the strengths and the lengths by one determinant, and the others are measured. No person has done this lab for us yet.

## The question {#sec:mis-data-question}

One determinant makes bonds too weak and too short. Is there a rule in the two errors, so that you could repair them in advance?

::: lab lab:mis-on-trial (Eight bonds and two errors) {kind=data data=bonds-hf}

**The table.** One determinant with the set cc-pVTZ, beside the measured depth of the valley and the measured length [@cox1989; @huberherzberg2026]. The new pairs are the pairs that the molecule has more than its two atoms. In $\ce{O2}$ two electrons stay single.

| Molecule | New pairs | Strength, computed | Strength, measured | Length, computed | Length, measured |
| --- | --- | --- | --- | --- | --- |
| $\ce{H2}$ | 1 | 3.63 eV | 4.75 eV | 73.4 pm | 74.1 pm |
| $\ce{HF}$ | 1 | 4.15 eV | 6.13 eV | 89.8 pm | 91.7 pm |
| $\ce{HCl}$ | 1 | 3.31 eV | 4.62 eV | 126.7 pm | 127.5 pm |
| $\ce{Cl2}$ | 1 | 0.76 eV | 2.51 eV | 198.4 pm | 198.8 pm |
| $\ce{O2}$ | 1 | 1.41 eV | 5.21 eV | 115.9 pm | 120.8 pm |
| $\ce{F2}$ | 1 | −1.61 eV | 1.66 eV | 132.9 pm | 141.2 pm |
| $\ce{CO}$ | 2 | 7.54 eV | 11.24 eV | 110.4 pm | 112.8 pm |
| $\ce{N2}$ | 3 | 4.96 eV | 9.90 eV | 106.7 pm | 109.8 pm |

**Your work.**

1. **A guess first.** Which error can be repaired better with one simple rule: the one of the strength or the one of the length? Write it down with a reason.
2. **The errors.** For each molecule subtract the computed strength from the measured one. Then do the same with the lengths.
3. **The graph.** Draw the number of new pairs to the right and the missing strength up. Lay a line through zero and through the middle of the points.
4. **The slope.** How many electronvolts belong to one new pair?
5. **The worst molecules.** Which two points lie farthest above your line? What do they have in common?
6. **The lengths.** Give the error of each length in percent of the length. What is the usual size? Which molecules fall out?
7. **The repair.** Repair the strengths of $\ce{N2}$ and $\ce{F2}$ with your slope. Is $\ce{F2}$ bound now? How far off are the two still?
8. **Your verdict.** Write three sentences: a rule for the strength, a rule for the length, and what your rules may be used for.

:::

## Compare {#sec:mis-data-compare}

Do your own work first. @fig:mis-data-lab-errors has the missing strengths.

::: figure fig:mis-data-lab-errors {fig=q1-14-data-lab-errors width=1}
What is missing in the eight bonds, by one determinant and by coupled clusters, both with the set cc-pVTZ. Under each name stands the number of new pairs.
:::

*The errors.* Take these numbers for a check. The errors are "measured minus computed" for the strength, and "computed minus measured" for the length.

| Molecule | Missing strength | For each new pair | Error of the length | In percent |
| --- | --- | --- | --- | --- |
| $\ce{H2}$ | 1.12 eV | 1.1 eV | −0.7 pm | −0.9 % |
| $\ce{HF}$ | 1.98 eV | 2.0 eV | −1.9 pm | −2.1 % |
| $\ce{HCl}$ | 1.31 eV | 1.3 eV | −0.8 pm | −0.6 % |
| $\ce{Cl2}$ | 1.75 eV | 1.8 eV | −0.4 pm | −0.2 % |
| $\ce{O2}$ | 3.80 eV | 3.8 eV | −4.9 pm | −4.1 % |
| $\ce{F2}$ | 3.27 eV | 3.3 eV | −8.3 pm | −5.9 % |
| $\ce{CO}$ | 3.70 eV | 1.9 eV | −2.4 pm | −2.1 % |
| $\ce{N2}$ | 4.94 eV | 1.6 eV | −3.1 pm | −2.8 % |

*The slope.* A line through zero and through the middle of the points rises by about 1.9 eV for each new pair. If yours is between 1.6 and 2.2, it is a good line. The points leave you that much freedom.

*The worst.* $\ce{O2}$ and $\ce{F2}$ lie far above it. Both have a short bond between two small atoms that are full of lone pairs. $\ce{Cl2}$ has as many lone pairs as $\ce{F2}$, and it lies on the line. Its atoms are larger, and there is more room.

*The lengths.* All eight are too short. Six of them miss by less than 3 percent, and again $\ce{O2}$ and $\ce{F2}$ fall out, with 4 and 6 percent. $\ce{Cl2}$ looks nearly perfect. Do not praise the method for that: with the same set the better method makes this bond 3 pm too *long*. The set is a poor one for chlorine, and two faults hide each other.

*The repair.* With 1.9 eV for each new pair, $\ce{N2}$ gets $4.96 + 5.7 = 10.7$ eV. It was 4.9 eV too weak, and now it is 0.8 eV too strong. $\ce{F2}$ gets $-1.61 + 1.9 = 0.3$ eV. It is bound now, and still 1.4 eV too weak.

**The reason.** A new pair brings its own rest with it, and one determinant does not have it. So the number of new pairs is the first thing that counts for the strength. How crowded the pairs are is the second, and a rule with one number cannot know that. For a length nothing new is formed, and most of the rest falls out (@sec:mis-how-long).

**What the data cannot tell.** They are eight small molecules, and only two of them have more than one new pair. The line is held up by $\ce{CO}$ and $\ce{N2}$. Nothing here says how the rule does for a bond of a metal, or for a bond that is half broken.

**What would you measure next?** Look for one new pair between small atoms full of lone pairs. Pull hydrogen peroxide apart into two halves $\ce{OH}$, and one pair is broken. The same holds for hydrazine and its two halves $\ce{NH2}$, with only one lone pair on each side. If crowding is the reason, their points should lie between the line and $\ce{F2}$.
