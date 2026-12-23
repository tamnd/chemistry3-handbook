---
title: Five Old Solvents and Fire Gases
---

This lab is made of numbers. The five substances were once in cans of solvent, in the machines of dry cleaners and in fire extinguishers. Two of them, tetrachloromethane and bromochlorodifluoromethane, stand on the list of substances that destroy ozone high in the air [@epaods2026]. All five are bad for people who breathe them: tetrachloromethane and trichloromethane are toxic, and dichloromethane and trichloromethane are suspected of causing cancer [@pubchem2026].

You have only their spectra. *Nobody opens an old fire extinguisher or an old can of solvent.* If one stands in a cellar, it stays closed, and the place for dangerous waste in your town tells you how it is collected.

How such gases destroy ozone is a matter for volume E6.

## The question {#sec:twp-halons-question}

Can you find the halogens in each group of peaks without looking at the names? And how far can a good instrument be from the computed heights?

::: lab lab:twp-five-halons (Five records, five signatures) {kind=data data=empa-ei}

The heights are in percent of the tallest peak in the record [@empaei2025]. We left out some of the smaller peaks, also a few that belong to a group.

| Record | Peaks, as $m/z$ (height) |
| --- | --- |
| A, $\ce{CH2Cl2}$ | 47 (16.1), 49 (88.8), 51 (29.0), 84 (100), 86 (63.7), 88 (10.1) |
| B, $\ce{CHCl3}$ | 47 (16.8), 49 (6.0), 83 (100), 85 (64.8), 87 (10.5) |
| C, $\ce{CCl4}$ | 47 (13.0), 49 (4.1), 82 (21.2), 84 (13.6), 86 (1.9), 117 (99.6), 119 (100), 121 (31.7), 123 (3.1) |
| D, $\ce{CH2Br2}$ | 79 (13.2), 81 (11.0), 93 (79.6), 95 (77.2), 172 (51.8), 174 (100), 176 (53.1) |
| E, $\ce{CBrClF2}$ | 79 (8.0), 81 (8.0), 85 (100), 87 (32.2), 129 (23.0), 131 (23.4), 145 (6.8), 147 (8.8), 149 (2.1) |

1. *Look.* Put a bracket around each group whose peaks are two units apart. How many groups do you find?
2. *Compare.* Write the halogens beside each group. Use @fig:twp-family.
3. *Calculate.* The mass of the lightest peak less the halogens leaves a rest. Which atoms are in the rest?
4. *Look.* Which records do not have their molecular ion in this table?
5. *Calculate.* Set the *first* peak of each group to 100. Compute how high the others in the group should be. Where is the measured height more than two points away on this scale?
6. *Decide.* Do the large misses go up or down? What would you expect if only chance in counting made them?

:::

## Compare {#sec:twp-halons-compare}

**The groups.** Record A has two groups, B two, C three, D three and E four. That makes fourteen. One place needs care. In A, 47 and 49 are no pair: 49 is much taller than 47, and with 51 it makes the group of one chlorine atom. So 47 is a bar whose partner is hidden under 49.

**The signatures.**

| Group | Ion | Ratio, measured | Ratio, computed |
| --- | --- | --- | --- |
| A 49, 51 | $\ce{CH2Cl^+}$ | 100 : 32.6 | 100 : 32.0 |
| A 84, 86, 88 | $\ce{CH2Cl2^{.+}}$ | 100 : 63.7 : 10.1 | 100 : 64.0 : 10.2 |
| B 83, 85, 87 | $\ce{CHCl2^+}$ | 100 : 64.8 : 10.5 | 100 : 64.0 : 10.2 |
| C 82, 84, 86 | $\ce{CCl2^{.+}}$ | 100 : 64.2 : 9.2 | 100 : 64.0 : 10.2 |
| C 117 to 123 | $\ce{CCl3^+}$ | 100 : 100.4 : 31.8 : 3.1 | 100 : 96.0 : 30.7 : 3.3 |
| D 93, 95 | $\ce{CH2Br^+}$ | 100 : 97.0 | 100 : 97.3 |
| D 172, 174, 176 | $\ce{CH2Br2^{.+}}$ | 51.8 : 100 : 53.1 | 51.4 : 100 : 48.6 |
| E 85, 87 | $\ce{CClF2^+}$ | 100 : 32.2 | 100 : 32.0 |
| E 129, 131 | $\ce{CBrF2^+}$ | 100 : 101.6 | 100 : 97.3 |
| E 145, 147, 149 | $\ce{CBrClF^+}$ | 77.3 : 100 : 24.1 | 77.4 : 100 : 24.1 |

**The rests.** $83 - 70 = 13$ is CH. $117 - 105 = 12$ is C. $85 - 35 = 50$ is $\ce{CF2}$. $145 - 79 - 35 = 31$ is CF.

**The missing molecules.** Trichloromethane has 118 for its lightest molecule, and tetrachloromethane has 152. Neither is in the table. The record of trichloromethane has a few weak peaks near 118, each below 2 percent, and one of the problems peels them. Record E lacks its molecule as well, with 164. So the answer to question 4 is B, C and E.

**The misses.** With the first peak of the group at 100, three peaks are off by more than two points. In C, 119 has 100.4 in place of 96.0. In D, 176 has 102.5 in place of 94.6. In E, 131 has 101.6 in place of 97.3. All three are too *high*, and we do not know the cause. That they are heavier than the first peak says nothing: we set the first peak to 100, so it cannot miss. Chance in counting would push some up and some down. Three times up is no strong sign, but it is a reason to ask the people at the instrument. For your work it means that a ratio can be wrong by four to eight points in a good record. The number of halogen atoms does not change by that.

## Change one thing {#sec:twp-halons-change}

Take the group C 117 to 123, and pretend that you have never seen the name. Give reasons against one bromine atom, against two chlorine atoms, and against four. Which of the three reasons is the weakest?
