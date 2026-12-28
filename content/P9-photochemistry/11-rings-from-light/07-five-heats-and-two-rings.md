---
title: Five Heats and Two Rings
---

**Not yet tested by a person.** We planned this lab on paper and with a program, and no class has done it. It uses numbers and no substance.

::: lab lab:rcl-heats-of-a-ring (Five heats and two rings) {kind=data data=P9/heats-of-rings materials=none}

*The question.* Two rings of four carbon atoms, two reactions. Does the sign of the energy tell you which of them goes in a warm flask?

*Before you start.* Cyclobutane and cyclobutene are both under strain. Two molecules of ethene can become the first, and butadiene can become the second. Write down for each reaction: up or down?

| Molecule | What was measured | Value, kJ/mol | Doubt, kJ/mol |
| :--- | :--- | ---: | ---: |
| ethene | formation of the gas | 52.47 | not given |
| ethene | formation of the gas | 52.4 | 0.5 |
| buta-1,3-diene | formation of the gas | 108.8 | 0.79 |
| buta-1,3-diene | formation of the gas | 111.9 | 0.96 |
| cyclobutene | formation of the gas | 157 | 2 |
| cyclobutane | formation of the *liquid* | 3.0 and 3.1 | not given |
| cyclobutane | from the liquid to the gas | 23.2, 23.3 and 23.92 | 0.4 for the second |

: Heats of formation at 25 °C, single values from the web book of the National Institute of Standards and Technology [@linstrom2026]. The file names the first source of each one.

*What you do.*

1. Cyclobutane has no value for the gas. Make one: add the step from the liquid to the gas. Use the smallest pair and the largest pair, and write down both sums.
2. Compute the energy of the reaction from two ethene to cyclobutane, once with each of your two sums.
3. Compute the energy of the reaction from butadiene to cyclobutene, once with each value for butadiene.
4. Draw both reactions as steps, with the energy upwards. Mark the doubt as a grey band.

*Questions.*

- *(a)* The two values for butadiene are 3.1 kJ/mol apart. Do their doubts explain this?
- *(b)* Which of the two rings lies lower than its open molecules?
- *(c)* Which of the two rings can you make in a warm flask from its open molecules? Which one opens there?
- *(d)* Which number in the table would you measure again, if you want to know the second energy better?

*What we found with a program.* Step 1 gives 26.2 and 27.0 kJ/mol. Step 2 gives −78.7 and −77.9 kJ/mol with 52.45 for ethene. Step 3 gives +48.2 and +45.1 kJ/mol. *(a)* No. The doubts are 0.79 and 0.96, and together they reach about 1.2 kJ/mol. At least one of the two has an error that its authors did not see. *(b)* Cyclobutane, by 78 kJ/mol. *(c)* Neither. The first ring lies low and does not form in warmth, because the signs do not fit (@sec:rcl-one-end-fails). The second lies high, and it opens. *(d)* The value of cyclobutene has the largest doubt, 2 kJ/mol. But the gap between the two values of butadiene is larger still, so both need a second look.

*What it does not show.* These are heats and not free energies. The entropy is missing, and it counts when two molecules become one. And no table of heats has a column for the height of the pass.
:::
