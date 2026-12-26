---
title: Each ion for itself
---

One mole of hydrochloric acid carries less when it has less water around it. Why? And does it stop to grow when there is enough water? The second question is the easier one. You make the acid thinner and thinner and watch $\Lambda$.

| $c$, mol/L | 0.1 | 0.01 | 0.001 | 0.0001 |
| --- | --- | --- | --- | --- |
| $\Lambda$, $10^{-4}$ S m²/mol | 391.1 | 411.9 | 421.2 | 424.5 |

These are four rows from the table of Hamer and DeWane at 25 °C [@hamer1970, page 24]. Look at the steps: 20.8, then 9.3, then 3.3. Each step is roughly a third of the one before, although the concentration falls by a factor of ten each time. A third is close to $1/\sqrt{10} = 0.316$. This smells of a square root.

## A straight line {#sec:mob-root-line}

@fig:mob-root-line-hcl has $\Lambda$ against $\sqrt{c}$. The points at the thin end lie on a straight line. Follow the line to the left edge, where no acid is left at all, and it has a height: $426.0\times10^{-4}$ S m²/mol. No experiment stands there, for in pure water there is nothing to measure. But the line leads there, and the four rows of the table come closer to 426.0 with each step.

::: figure fig:mob-root-line-hcl {fig=p7-01-root-line-hcl width=1}
The molar conductivity of hydrochloric acid at 25 °C against the square root of the concentration. The line goes through the first three points. Data from Table 11 of [@hamer1970], a work of the United States government, drawn by us.
:::

::: law law:mob-root-line (The line of the square root) {lean="none: a law of measurement; Chapter 3 gives its reason"}
In a thin solution of a substance that falls apart completely into ions, the molar conductivity falls in a straight line with the root of the concentration:
$$ \Lambda = \Lambda^\circ - S\sqrt{c}. $$ {#eq:mob-root}
$\Lambda^\circ$ is the *limiting molar conductivity*. $S$ is a positive number for each salt, each solvent and each temperature.
:::

Friedrich Kohlrausch found this law with patient measurements in the last decades of the 19th century [@wikipediamolarconductivity2026]. He had no reason for the root. Neither do we, yet. We can say what kind of reason to look for. In salty water each ion has others near it, and on average the near ones have the opposite charge. They hold it back. The more salt, the closer they are. Chapter 3 computes how close, and there the root comes out by itself.

Until then the line is a tool to get rid of the crowd. At $c = 0$ each ion has nothing but water around it. What it carries there, it carries for itself.

::: pitfall pit:mob-all-points (All points are not better than three)
You have twenty rows of numbers, so why not lay the line through all of them? Because the law is a law for thin solutions. With the first nine rows, up to 1 mol/L, the best line starts at 422.7 and not at 426.0. More points made the answer worse. The rows above 0.01 mol/L do not scatter about the line, they leave it. @lab:mob-hcl-of-1970 lets you find the place.
:::

## The acid that falls off a cliff {#sec:mob-cliff}

Now the same with a weak acid. The table of 1920 has ethanoic acid at 18 °C, and hydrochloric acid beside it [@fowle1920, page 350].

| $c$, mmol/L | 100 | 80 | 30 | 10 |
| --- | --- | --- | --- | --- |
| ethanoic acid, $\Lambda$ in $10^{-4}$ S m²/mol | 4.67 | 5.22 | 8.50 | 14.50 |
| part of the molecules that are ions | 0.0135 | 0.0150 | 0.0245 | 0.0418 |
| $K_\mathrm{a}$ from this, $10^{-5}$ mol/L | 1.84 | 1.84 | 1.85 | 1.82 |

Hydrochloric acid with 100 mmol/L has 350.6 in the same table. So the vinegar acid has about a seventy-fifth of it. And where the strong acid gains 5 percent on the way from 100 to 10 mmol/L, the weak one becomes three times as good. In @fig:mob-strong-and-weak the strong acid walks on a gentle slope. The weak one lies flat on the ground and then goes up a cliff, so close to the edge of the picture that no ruler can follow it.

::: figure fig:mob-strong-and-weak {fig=p7-01-strong-and-weak width=1}
Two acids at 18 °C. The points are from Table 422 of [@fowle1920], free of copyright in the United States. The line for the weak acid is computed from its constant. A ruler on its points would lead to a wrong limit.
:::

The reason is in the second row of numbers. Only ions carry, and in a weak acid most molecules are no ions. When you add water, more of them fall apart (@sec:pro-more-water). So here $\Lambda$ counts how many ions there are, and the crowd hardly matters. If each ion carried the same as at the limit, the part $\alpha$ of the molecules that fell apart would be
$$ \alpha = \frac{\Lambda}{\Lambda^\circ}. $$ {#eq:mob-degree}
Svante Arrhenius used this ratio in 1887, when he claimed that salts and acids fall apart in water without any current [@arrhenius1887, pages 49 to 52]. The third row of the table tests it. From $\alpha$ you get the acid constant, $K_\mathrm{a} = c\,\alpha^2/(1-\alpha)$, and it should not care how thin the acid is. From 100 to 10 mmol/L it stays within 2 percent.

But the test needs $\Lambda^\circ$ of ethanoic acid, 347.0 at 18 °C, and we said that no ruler can find it. Where did the number come from?

## A wall of bricks {#sec:mob-bricks}

Make a guess: at the limit each ion has only water around it. Then it cannot know which partner it came with. A chloride ion from potassium chloride and one from hydrochloric acid are the same chloride ion in the same water. So $\Lambda^\circ$ of a salt must be a sum of two parts, one for each ion, and the parts can be used again.

A guess like this can be tested, and @fig:mob-bricks-of-ions shows how. Exchange $\ce{K+}$ for $\ce{Na+}$ in chloride salts. By the table for 18 °C the limit falls from 130.1 to 109.0, by 21.1. If the bricks are real, each other exchange must fit as well. The next table has five sums, with the bricks of page 352 and the limits of pages 349 and 350 of the same book.

::: figure fig:mob-bricks-of-ions {fig=p7-01-bricks-of-ions width=1}
Four walls of two bricks each, at 25 °C. The brick of $\ce{H+}$ in ethanoic acid is the one from hydrochloric acid, and that of ethanoate is the one from its sodium salt. Values from Table 424 of [@fowle1920].
:::

| 18 °C, $10^{-4}$ S m²/mol | $\ce{NaCl}$ | $\ce{AgNO3}$ | $\ce{CH3COONa}$ | $\ce{HCl}$ | $\ce{HNO3}$ |
| --- | --- | --- | --- | --- | --- |
| sum of the two bricks | 109.0 | 116.0 | 78.1 | 379.5 | 375.7 |
| limit of the salt from its own line | 109.0 | 115.8 | 78.1 | 379.0 | 377.0 |

The largest gap is 1.3 in 377. That is how good the numbers of that time are, and the bricks hold.

::: law law:mob-independent-ions (Independent ions) {lean="none: a law of measurement"}
In an endlessly thin solution each kind of ion adds its own part to the molar conductivity, and this part does not depend on the partner:
$$ \Lambda^\circ = \sum_\mathrm{B} \nu_\mathrm{B}\,\lambda^\circ_\mathrm{B}. $$ {#eq:mob-sum}
$\nu_\mathrm{B}$ is the number of ions of the kind B in the formula, and $\lambda^\circ_\mathrm{B}$ is the *limiting molar conductivity of the ion*.
:::

This law is Kohlrausch's as well, from the years 1875 to 1879 [@wikipediamolarconductivity2026]. These are the bricks that we need, at 25 °C, all from page 352 of [@fowle1920]:

| Ion | $\ce{H+}$ | $\ce{OH-}$ | $\ce{Cl-}$ | $\ce{K+}$ | $\ce{NO3-}$ | $\ce{Ag+}$ | $\ce{Na+}$ | $\ce{CH3COO-}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\lambda^\circ$, $10^{-4}$ S m²/mol | 350 | 192 | 75.5 | 74.5 | 70.6 | 63.5 | 50.9 | 40.8 |

They are more than a hundred years old, and newer tables differ a little: 73.5 for potassium, 50.1 for sodium and 76.4 for chloride [@wikipediamolarconductivity2026]. For $\ce{OH-}$ the same page has 198.6, which is 3 percent more. We keep the old table, because we could read all of it at its source. So trust two digits of what we compute from it, and the third one with care.

Two rules for reading other tables. An ion with two charges carries twice for the same speed, so some tables print one *half* of $\lambda^\circ$ and call it "equivalent". The table of 1920 does this: its 60 for calcium means $\lambda^\circ = 120$. And the sums can never tell you how to split a wall into two bricks. Make each positive brick 10 larger and each negative brick 10 smaller, and all sums are what they were. The split needs an experiment of another kind, and it comes in @sec:mob-border.

::: example ex:mob-acid-by-addition (A limit that nobody can measure)
What is $\Lambda^\circ$ of ethanoic acid at 25 °C?

*By bricks.* $\lambda^\circ(\ce{H+}) + \lambda^\circ(\ce{CH3COO-}) = 350 + 40.8 = 390.8$, in $10^{-4}$ S m²/mol.

*A second way, without any single ion.* Take three strong substances at 18 °C, each with a line that a ruler can follow. Hydrochloric acid has the $\ce{H+}$ that we want, and a chloride that we do not want. Sodium ethanoate has the right negative ion, and a sodium too many. Table salt has exactly the two that are too many. So
$$ \Lambda^\circ = \qty{379.0}{} + \qty{78.1}{} - \qty{109.0}{} = \qty{348.1}{}. $$
The table has 347.0, in brackets, because the authors computed it. Our two numbers differ from each other by 43, and there the temperature speaks: seven degrees.
:::

Now you have all that the opening question needs.

::: example ex:mob-vinegar (Vinegar, and ten times thinner)
The system is food vinegar with 5 g of ethanoic acid in 100 mL, at 25 °C. That is 0.83 mol/L. How large is its conductivity, and what happens with nine parts of water?

*The ions.* With $K_\mathrm{a} = 1.74\times10^{-5}$ from volume P2 the quadratic gives $c(\ce{H+}) = 3.79\times10^{-3}$ mol/L, and as much ethanoate. Only one molecule in 220 is split.

*The conductivity.* $\kappa = 3.79 \times 390.8\times10^{-4} = \qty{0.148}{S/m}$, with $c$ in mol/m³.

*Ten times thinner.* 0.083 mol/L gives $c(\ce{H+}) = 1.19\times10^{-3}$ mol/L and $\kappa = \qty{0.0466}{S/m}$.

*The ratio.* $0.0466/0.148 = 0.31$. So B was right: about a third. The water took nine tenths of the acid away from each litre, and made the rest fall apart three times as well. In short, $\sqrt{1/10} = 0.316$, because $c(\ce{H+}) \approx \sqrt{K_\mathrm{a}c}$.

*What we left out.* Real vinegar has other things in it than acid, and salts among them carry too. In 0.83 mol/L the acid also changes the water itself. So do not expect the second digit.
:::

::: check chk:ions-that-walk-alone
1. @fig:mob-check-missing-brick shows three walls. How high is the fourth one?
2. From 1 mmol/L to 0.25 mmol/L, how much closer does $\Lambda$ of a salt come to its limit?
3. Which has the larger conductivity: 1 mmol/L of hydrochloric acid, or 0.83 mol/L of ethanoic acid?
4. A classmate finds $\Lambda = 180\times10^{-4}$ S m²/mol for an acid with $\Lambda^\circ = 390\times10^{-4}$ at 1 mmol/L. Is it a strong acid? Compute $K_\mathrm{a}$.
:::

::: figure fig:mob-check-missing-brick {fig=p7-01-check-missing-brick width=0.9}
For question 1. Three walls and a fourth without its height, at 25 °C. The numbers are the limiting molar conductivities in $10^{-4}$ S m²/mol.
:::
