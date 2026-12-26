---
title: Six Expected, Six Measured
---

**Not yet tested by a person.** The answers below come from a program. No one has done this lab for us yet.

## The question {#sec:ctl-lab-question}

You have six samples and one law. Does the law hold, and if not, *what* is wrong with it? The table is measured data from a paper [@nguyen2018]. It is not a guide, and it does not say how the samples were made. You need an hour, paper, a ruler and a calculator.

| Sample | Monomer for each agent | Starter for each agent | Used up | Measured $M_\mathrm{n}$ in g/mol |
| --- | --- | --- | --- | --- |
| 1 | 150 | 0.6 | 97.1 % | 24,300 |
| 2 | 100 | 0.4 | 96.9 % | 17,700 |
| 3 | 50 | 0.2 | 99.3 % | 9600 |
| 4 | 25 | 0.1 | 97.5 % | 5400 |
| 5 | 50 | 0.1 | 91.0 % | 9840 |
| 6 | 50 | 0.05 | 71.2 % | 7950 |

::: lab lab:ctl-four-expected-four-measured (Six expected, six measured) {kind=data data=M1/controlled-set materials=none}

One unit has 200.35 g/mol. The agent has 221.34 g/mol, and it stays in the chain.

1. *Guess first.* Will the measured masses be too large, too small, or both?
2. Compute the units that each agent could get: the second column times the share that is used up.
3. Compute the expected mass, with the agent. Divide the measured one by it.
4. Now turn it round. Take the agent off the measured mass, and divide by the mass of a unit. This is the measured length.
5. Divide the units of step 2 by the length of step 4. The result is the number of *chains for each agent*. What should it be, if the law holds?
6. Draw this number against the starter for each agent, on the axes of @fig:ctl-datalab-axes. Lay a ruler through the six points.
7. Read two numbers off the line: its height at zero starter, and how much it rises for one starter molecule.
8. Three reasons are on trial: *chains from the starter*, *a column that reads all masses wrong by the same share*, *short dead chains that the column does not see*. Which of them makes the line rise? Which ones move it up or down as a whole? Order them by their size for sample 1.

:::

::: figure fig:ctl-datalab-axes {fig=m1-10-datalab-axes width=1}
Axes for step 6. The thick grey line is the law without any other chains, one chain for each agent.
:::

## What we found {#sec:ctl-lab-found}

Do your own work first.

| Sample | Units for each agent | Expected, g/mol | Measured / expected | Measured length | Chains for each agent |
| --- | --- | --- | --- | --- | --- |
| 1 | 145.7 | 29,400 | 0.83 | 120.2 | 1.21 |
| 2 | 96.9 | 19,600 | 0.90 | 87.2 | 1.11 |
| 3 | 49.7 | 10,200 | 0.94 | 46.8 | 1.06 |
| 4 | 24.4 | 5100 | 1.06 | 25.8 | 0.94 |
| 5 | 45.5 | 9300 | 1.05 | 48.0 | 0.95 |
| 6 | 35.6 | 7400 | 1.08 | 38.6 | 0.92 |

The masses do not simply lie too low. Half of them lie too high. But in the last column there is order. The more starter there is for each agent, the more chains there are. The straight line through all six points begins at 0.91 and rises by 0.52 for each starter molecule.

*The slope is the starter.* One molecule of it brings about half a chain. Could it bring that much? In Chapter 7 a molecule of AIBN gave two radicals, and 0.64 of them got out of the cage. That makes 1.28 new chains, and about 1.0 if some of them join in the end. So about half of what is possible was found. This makes sense, if a part of the starter was still whole when the run was stopped.

*The height is the column.* At zero starter there must be exactly one chain for each agent. The line says 0.91. All masses seem to be read about a tenth too high. An error of a few percent in the constants of the column does this, or some small dead chains that nobody saw. The table cannot tell these two apart.

For sample 1 the starter adds about 0.31 chains, and the shift takes 0.09 away. So the starter is the first reason, and the column is the second one.

*How sure is it?* If the column is wrong by 5 percent in some sample, its point moves by about 0.05 up or down. The rise from 0.92 to 1.21 is much larger than that. The height 0.91 is not. And six points are few. With a second look at the sample by a method that does not need a column you would know more. Chapter 3 has some of them.

Did you see what happened? The law of the ratio came out "wrong" by up to a sixth, and the error told us how many chains the starter had made. A law that is a little wrong in an orderly way is a good instrument.
