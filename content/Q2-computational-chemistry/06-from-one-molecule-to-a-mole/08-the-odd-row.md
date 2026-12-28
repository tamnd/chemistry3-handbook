---
title: Six gases and one odd row
---

The opening of this chapter showed a table with one bad row, and @sec:ens-the-row explained it. Now you do it yourself, from the waves up. All inputs are measured. You will find that the arithmetic is the easy part.

**Not yet tested by a person.** We checked the numbers with a program, and nobody has done this lab with a pocket calculator. Plan an hour, and do the first lab before this one. There is no substance in it.

*Your guess.* You know the odd gas already. Which of the three parts will be guilty, and how large is $TS$ of its fault in kJ/mol? ______

::: lab lab:ens-the-odd-row (Find it, repair it, and doubt the repair) {kind=activity kit=kitchen materials="paper 2 pieces"}

**The inputs.** Nitrogen and carbon monoxide are done in @lab:ens-with-a-calculator. These four are left. The numbers are measured [@cccbdb2022], and the waves above 1700 cm⁻¹ are left out, because they give less than 0.02 J/(mol K).

| | $M$ in u | constants in cm⁻¹ | $s$ | waves in cm⁻¹ |
| --- | ---: | --- | ---: | --- |
| $\ce{H2O}$ | 18.015 | 27.877, 14.512, 9.285 | 2 | 1595 |
| methane | 16.043 | 5.2412, three times | 12 | 1306 three times, 1534 twice |
| $\ce{CO2}$ | 44.009 | 0.39021 | 2 | 667 twice, 1333 |
| ethane | 30.070 | 2.5197, 0.6834, 0.6834 | 6 | 289, and all others together 2.74 J/(mol K) |

**1. Flight.** Use @eq:ens-fly-handy for each gas.

**2. Turning.** For $\ce{CO2}$ take the form for a line of atoms, as in the first lab. For the other three, the second form of @eq:ens-turn shrinks at 298.15 K to
$$ S_\mathrm{turn} = \qty{8.3145}{J/(mol K)}\times\left[\ln\frac{\qty{5287.2}{}}{s\sqrt{B_1B_2B_3}} + \qty{1.5}{}\right]. $$

**3. Shaking.** Use @eq:ens-shake for each wave of the table. For ethane do only the wave at 289 cm⁻¹ and add 2.74 for the others.

**4. Draw.** Add the three parts. Put a point into @fig:ens-lab-measured for each of the six gases. Which one lies off the line?

**5. Repair.** Take the entropy of the odd wave out and put 6.92 J/(mol K) in, the value from the levels in the true curve (@sec:ens-twist). Draw the new point.

**6. Doubt.** Put 12.09 in, the value for a free turn. Then put 6.21 in, the value of the mixing rule. You now have four sums for one gas. Without the table, how would you know which one to believe?

**One line for your notebook.** What did you have to know about the *molecule* to choose the right repair?

::: figure fig:ens-lab-measured {fig=q2-06-lab-measured-entropies width=1}
Your graph for the lab. Each gas has the entropy of the tables under its name [@cccbdb2022; @cox1989]. Put in a point for your value minus the table. The heavy line is a perfect hit. For the free turn you need a place above the graph.
:::
:::

## Compare {#sec:ens-odd-compare}

Do not read on before your points are in the graph.

| gas | flight | turning | shaking | sum | minus table |
| --- | ---: | ---: | ---: | ---: | ---: |
| water | 144.91 | 43.77 | 0.03 | 188.72 | −0.12 |
| methane | 143.47 | 42.43 | 0.42 | 186.32 | −0.05 |
| $\ce{CO2}$ | 156.05 | 54.72 | 3.01 | 213.79 | 0.00 |
| ethane | 151.30 | 68.18 | 8.93 | 228.41 | −0.75 |

Your last digit may differ by one or two. With 6.92 for the twist ethane has 229.14, and the misfit is $-0.02$. That is closer than the inputs allow (@sec:ens-the-row). With the free turn it is $+5.1$, and with the mixing rule $-0.73$.

The answer to step 6 is the heart of this lab. The size of the numbers does not tell you which one is right. But you know that the hill between two valleys is 12.25 kJ/mol high, five times $RT$. So the group cannot turn freely, and 12.09 is out. You also know that the curve has a top, so the spring is not right either. *You chose with a fact about ethane and not with a rule for low waves.*

## Change one thing {#sec:ens-odd-change}

Take $s = 3$ for ethane in place of 6, a slip that a program makes when a structure is a little bent. By how much does its point move, and to which side? Now you have two faults that you can tell apart: a forgotten $s$ makes the entropy too *high*, and a twist that is taken for a spring made it too *low* here. (The point moves up by $R\ln2 = 5.76$, from $-0.75$ to $+5.0$.)

::: misconception mis:ens-small-correction (Entropy is a small correction)
**The idea.** The energy is the real result. The entropy is a detail that one adds at the end, if one has time.

**Why it feels right.** The program prints $E$ with ten digits, and it takes hours for it. The entropy comes in a moment, in a small table at the end. And for reactions with equal numbers of molecules on both sides it *is* often small.

**What is wrong.** $TS$ of nitrogen at room temperature is 57 kJ/mol. When two molecules become one, about half of all this is lost, more than ten times $RT$. We found no study of learners about it. @sec:ens-two-staircases has the numbers of two reactions.

**A test.** Cover the numbers of @fig:ens-same-staircase-two and say for each of the two reactions whether $\Delta G$ lies near $\Delta H$. Then say what you would answer for a reaction in which one molecule falls into three.
:::
