---
title: The acid that nobody can make
---

**A lab on paper.** You need the table below, a calculator and graph paper, or a spreadsheet. A program typed the numbers from pictures of the printed pages, and a second typing, also by a program, agrees with it. No person has compared them with the paper yet.

## The question

Each voltage of the ladder belongs to solutions of 1 mol/L. That sounds easy: weigh the acid, fill up with water, read the meter. But @sec:the-potential-table left something open. The table does not mean a real solution of 1 mol/L. In a real one the ions crowd, and each of them has more ions of the other sign near it than of its own. That holds them back a little. The table means a solution in which no ion feels another, and no bottle holds such a liquid.

In 1954 Roger Bates and Vincent Bower gave the voltage for it to a hundredth of a millivolt [@bates1954]. How do you measure a liquid that does not exist?

@fig:ele-bower-cell shows their cell. Hydrogen gives electrons on the left, silver chloride takes them on the right, and both stand in the same hydrochloric acid. So it needs no bridge, and a bridge would have added an error of its own.

::: figure fig:ele-bower-cell {fig=p2-11-bower-cell width=0.8}
The cell of Bates and Bower, simplified. The reaction is $\ce{1/2 H2 + AgCl -> Ag + H+ + Cl-}$, with one electron. A drawing, not a photograph.
:::

::: lab lab:ele-bates-bower (The voltages of 1954) {kind=data data=bates-bower-1954}

Do not build this cell. Hydrogen from a bottle can explode in air. All the work here is with numbers.

The amounts are in moles for one kilogram of water, the [molality]{.idx} $m$. In such thin acid this is almost the same number as mol/L, and it does not change when the cell gets warm. The hydrogen has 1 atm.

| $m$, mol/kg | $E$ at 0 °C, V | $E$ at 25 °C, V | $E$ at 60 °C, V |
| --- | --- | --- | --- |
| 0.001 | 0.56330 | 0.57909 | 0.59525 |
| 0.002 | 0.53131 | 0.54418 | 0.55628 |
| 0.005 | 0.48931 | 0.49840 | 0.50517 |
| 0.01 | 0.45787 | 0.46412 | 0.46694 |
| 0.02 | 0.42669 | 0.43019 | 0.42909 |
| 0.05 | 0.38588 | 0.38579 | 0.37969 |
| 0.07 | 0.37094 | 0.36957 | 0.36174 |
| 0.1 | 0.35505 | 0.35233 | 0.34275 |

These are smoothed values. The authors measured many cells, 81 of them at 25 °C, and calculated this table from their lines.

**Your work.** Use the column of 25 °C.

1. **The law.** The cell makes one $\ce{H+}$ and one $\ce{Cl-}$ for one electron. Show that the equation of Nernst gives $E = E^\circ - 2 \times \qty{0.05916}{V} \times \log m$, if the ions do not feel each other.
2. **The easy way.** Plot $E$ against $\log m$ and draw a line. Read it at $\log m = 0$, which is 1 mol/kg. Is the slope what the law asks?
3. **Take the logarithm away.** Compute $y = E + \qty{0.11832}{V} \times \log m$ for each row. If the law of step 1 held, all eight numbers would be the same. Are they?
4. **Go to thin acid.** In an endless amount of water the ions are far apart, and there $y$ is $E^\circ$. Plot $y$ against $m$. Can you read it at $m = 0$?
5. **A better axis.** Plot $y$ against $\sqrt{m}$. Draw a line through all eight points, and then one through the four thinnest acids. Where does each meet the axis?
6. **Your value.** Write down $E^\circ$ and how wrong it can be. Do this before you read on.
:::

## Compare

Do your own work first.

**The easy way.** The line of step 2 has the slope −0.113 V and not −0.118 V, and it gives 0.238 V. It looks good on the left of @fig:ele-bower-emf. No point is more than 1 mV away from it. All the same it is wrong by 16 mV, because it hides a small bend in a long scale.

**The rest.** Without the logarithm, $y$ goes from 0.22413 V in the thinnest acid to 0.23401 V in the thickest. So the thick acid behaves as if it had fewer ions than somebody weighed in. The right side of the figure shows the trouble of step 4. The curve is steepest beside the axis, where there is no reading.

::: figure fig:ele-bower-emf {fig=p2-11-bower-emf width=1}
The eight cells at 25 °C. Left: the voltage against the logarithm, with a line that goes on to 1 mol/kg. Right: the voltage with the logarithm taken away, on a scale 25 times finer [@bates1954, Table 2].
:::

**The root.** Why should $\sqrt{m}$ do better? Peter Debye and Erich Hückel calculated what the crowd of ions does. In thin solutions it grows with the root of the molality. In @fig:ele-bower-extrapolation the thin acids do lie nearly on a line. All eight points give 0.2236 V, the four thinnest 0.2226 V and the three thinnest 0.2225 V. The value moves down as you leave out the thick acids, so the end has not come yet.

::: figure fig:ele-bower-extrapolation {fig=p2-11-bower-extrapolation width=1}
The same eight cells against the root of the molality. Right: the part in the dashed frame, with three ways to the axis. The straight and the bent line through the four points differ by 0.2 mV there.
:::

Their theory also says how the line bends: put $\sqrt{m}/(1+\sqrt{m})$ on the axis. Now the four thinnest acids give 0.22245 V and the three thinnest 0.22240 V, almost the same. Bates and Bower used a longer form of this theory and found 0.22234 V.

**Which uncertainty is honest?** The lines of a spreadsheet promise less than 0.1 mV. But your value moved by 0.2 mV when you changed the way to the axis, and no error of a fit tells you that. The professionals have the same trouble. An older set of readings was worked out by three groups, and they got 0.22246, 0.22230 and 0.22254 V [@bates1954, Table 7]. So "0.2224 V, and a few tenths of a millivolt" is a good answer. The ladder has 0.222 V, and for each use in this chapter that is enough.

**What did you gain?** Now you can turn around and ask each real acid how many ions it seems to have. In 0.1 mol/kg the voltage fits only 0.080 mol/kg. This is why @eq:ele-nernst is good in thin solutions and a little wrong in the solutions of a school laboratory.

## Change one thing

- Do steps 3 and 5 at 0 °C, where the factor is 0.10840 V in place of 0.11832 V. The authors have 0.23655 V.
- At 60 °C the factor is 0.13221 V, and the authors have 0.19649 V. Which of the three temperatures gives you the best value?
- At 10 °C the factor is 0.11237 V, and one voltage of the paper is a misprint. In the order of our table the paper has 0.57019, 0.53701, 0.49351, 0.46091, 0.42853, 0.38636, 0.37089 and 0.35444 V. Which one is wrong, and what should it be? A hint: subtract each from the value at 25 °C. The difference should change evenly with $\log m$.
- Leave out the thinnest acid. It is the hardest one to measure, because a trace of dirt counts most there. How far does your value move?

## Our answers

Do your own work first, here too.

**Three temperatures.** A line through the four thinnest acids gives these values.

| | 0 °C | 25 °C | 60 °C |
| --- | --- | --- | --- |
| $\sqrt{m}$ on the axis, V | 0.23678 | 0.22263 | 0.19687 |
| $\sqrt{m}/(1+\sqrt{m})$ on the axis, V | 0.23662 | 0.22245 | 0.19666 |
| Bates and Bower, V | 0.23655 | 0.22234 | 0.19649 |

The best value is the one at 0 °C, by a little. With the first axis you end 0.2, 0.3 and 0.4 mV too high, and with the second one 0.1, 0.1 and 0.2 mV. The curve is steeper in warm water, so the last step to the axis is larger there.

**The misprint at 10 °C.** It is 0.42853 V at 0.02 mol/kg, and 0.42863 V fits. The voltage at 25 °C less the one at 10 °C is 3.21 mV at 0.01 mol/kg and −0.57 mV at 0.05. On a smooth way between them it should be close to 1.56 mV, and the printed value gives 1.66.

**Without the thinnest acid.** A line through the next three, from 0.002 to 0.01 mol/kg, gives 0.2227 V with $\sqrt{m}$ and 0.2225 V with the bent axis. The value moves up by 0.1 mV or less. So the result does not hang on the one acid that is hardest to measure.
