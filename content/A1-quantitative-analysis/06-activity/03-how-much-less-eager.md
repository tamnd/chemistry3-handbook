---
title: How Much Less Eager?
---

You have a picture and a number for the crowd. Now the ion in the middle of the crowd is asked to react. What does it lose when it leaves?

## An ion in a hollow {#sec:act-hollow}

A minus charge near a plus charge lowers the energy of both. The ion in the middle has a small surplus of minus around it, in the mean, so it lies lower than an ion that has no neighbours. It sits in a hollow that its neighbours have made (@fig:act-less-eager). To come out and react, it must pay for the way up.

::: figure fig:act-less-eager {fig=a1-06-less-eager width=1}
The energy of an ion in salt water of 0.1 mol/L, against the same ion in water with no other ions. Computed with the rule of Davies, for one, two and three charges. At the right, for comparison, the energy of the heat, $RT$.
:::

How low is the hollow? For an ion with one charge in 0.1 mol/L it is 0.6 kJ for each mole, a quarter of the energy $RT$ of the heat. That is a small hollow. For two charges it is 2.4 kJ and for three 5.5 kJ. Here the charge counts squared again, and for the same two reasons: the ion makes a cloud with twice the surplus, and each part of this surplus pulls at twice the charge.

A small energy has a large effect when it stands in an exponent, and in a constant it does. The hollow of 5.5 kJ/mol gives a factor of $e^{5.5/2.48} = 9$. @fig:act-three-views puts the hollow into a sign.

::: figure fig:act-three-views {fig=a1-06-three-views-crowd width=1}
One litre of salt water, three views. You see a clear liquid. The particles have a crowd. The equation has a new sign, γ.
:::

The factor by which an ion counts for less is written $\gamma$, the Greek letter gamma. If $c$ is the concentration, then the ion acts like a lonely one with the concentration $\gamma c$. This product, divided by 1 mol/L so that it has no unit, is the activity of the last section. When $\gamma = 1$, the ion has no crowd. When $\gamma = 0.78$, a hundred of them act like 78.

Can we measure $\gamma$ for the sodium ion? No. Nobody can fill a bottle with sodium ions only. Each experiment has a plus ion and a minus ion in it, and gives one number for the pair.

::: definition def:act-mean-activity-coefficient (Mean activity coefficient) {lean="none: a definition, with nothing to prove"}
The **mean activity coefficient** $\gamma_\pm$ of a salt is the factor for its ions together, as an experiment gives it. For a salt with one plus ion and one minus ion in its formula, $\gamma_\pm = \sqrt{\gamma_+\gamma_-}$.
:::

The single $\gamma_+$ and $\gamma_-$ come from a theory. For table salt the simplest theory gives both the same value, because it sees only the charges, and both have one.

## The limiting law {#sec:act-limiting-law}

In 1923 Peter Debye and Erich Hückel computed the cloud [@wikipediadebyehuckel2026]. The long way through their paper is for volume P7. But you can guess the form of their result from two facts that you have:

- the thickness of the cloud goes with $1/\sqrt I$ (@eq:act-thickness), and the energy of two charges goes with one over their distance, so the depth of the hollow goes with $\sqrt I$;
- the depth goes with the square of the charge.

::: law law:act-limiting-law (Limiting law of Debye and Hückel) {evidence=lab:act-salt-that-turns lean="none: a law of nature with a measured range"}
In thin solutions, the activity coefficient of an ion with the charge $z$ is
$$ \log_{10}\gamma = -A z^2 \sqrt{I/(\qty{1}{mol/L})}, \qquad A = \qty{0.509}{} \text{ in water at 25 °C.} $$ {#eq:act-limiting}
:::

There is nothing in it about the kind of ion. Sodium, potassium, nitrate: only the charge counts. This is what makes the law so useful, and it cannot go on for ever (@fig:act-limiting-line). It is called a limiting law because it becomes right as $I$ goes to zero. For table salt it is right to 1 percent up to about 0.006 mol/L, and no farther.

::: figure fig:act-limiting-line {fig=a1-06-limiting-line width=0.98}
The limiting law for ions with 1, 2 and 3 charges, against the root of the ionic strength. Three straight lines, and their slopes are as 1 to 4 to 9. The dots are measured values for table salt. Data: [@hamer1972].
:::

## The rule of Davies {#sec:act-davies}

Cecil W. Davies wanted a rule for the solutions of real laboratories. In 1938 he published one that he had found by trying, and in 1962 he gave it the form of today [@wikipediadavies2026]:
$$ \log_{10}\gamma = -A z^2 \left( \frac{\sqrt I}{1+\sqrt I} - \qty{0.30}{}\, I \right), \qquad I \text{ in mol/L.} $$ {#eq:act-davies}

The rule has two corrections. The $1 + \sqrt I$ under the line comes from theory: ions have a size, so the cloud cannot come nearer than their skin. The $0.30\,I$ comes from no theory. It bends the curve up again, as the measurements do (@fig:act-davies), and 0.30 is the number that fits many salts not too badly.

::: figure fig:act-davies {fig=a1-06-davies-bends interactive=gamma-slider width=0.98}
Solid: the rule of Davies for 1, 2 and 3 charges. Dashed: the limiting law. Dots: table salt, measured. In the web edition you choose the charge and the ionic strength. Data: [@hamer1972].
:::

| $I$ in mol/L | bracket times $A$ | $\gamma$, one charge | two charges | three charges |
| --- | --- | --- | --- | --- |
| 0.001 | 0.015 | 0.965 | 0.867 | 0.726 |
| 0.01 | 0.045 | 0.902 | 0.662 | 0.396 |
| 0.05 | 0.085 | 0.822 | 0.455 | 0.170 |
| 0.1 | 0.107 | 0.782 | 0.373 | 0.109 |
| 0.2 | 0.127 | 0.747 | 0.311 | 0.072 |
| 0.5 | 0.134 | 0.734 | 0.290 | 0.062 |

Look at the row for 0.1 mol/L. An ion with three charges counts for a ninth of itself. And keep the number 0.107 in mind. We call it one *step*, and with it you can correct most constants of this book without a computer.

::: example ex:act-limiting-law-fails (Three numbers for one salt)
What is $\gamma_\pm$ of table salt at 0.1 mol/L?

*Limiting law:* $10^{-0.509 \times 0.316} = 10^{-0.161} = 0.690$.

*Davies:* $0.316/1.316 - 0.030 = 0.210$, and $10^{-0.509 \times 0.210} = 10^{-0.107} = 0.782$.

*Measured:* 0.779 [@hamer1972].

The limiting law is wrong by 11 percent, and Davies by less than 1 percent. In a table of this kind the salt is given for each kilogram of water and not for each litre. At 0.1 the two differ by less than 1 percent.
:::

## Correct a constant {#sec:act-correct}

Take any acid HA. We write its table constant with activities and then sort the letters:
$$ K = \frac{a_{\ce{H3O+}}\, a_{\ce{A}}}{a_{\ce{HA}}} = 10^{-\mathrm{pH}} \cdot \frac{[\ce{A}]}{[\ce{HA}]} \cdot \frac{\gamma_{\ce{A}}}{\gamma_{\ce{HA}}}. $$

At half way the two concentrations are equal and drop out. The meter reads $10^{-\mathrm{pH}}$ as an activity, so it needs no correction. What is left is the last factor. In logarithms, with one step $s = 0.107$ at 0.1 mol/L for each unit of $z^2$:
$$ \mathrm{pH}_\text{half way} = \mathrm{p}K_\mathrm{a} - s\,(z_{\ce{A}}^2 - z_{\ce{HA}}^2). $$ {#eq:act-half-way}

So count charges, square them, and subtract. For phthalate, the acid form has one charge and the base form two: $4 - 1 = 3$ steps.

::: example ex:act-phthalate (The gap of 1955)
At half way the flask has 25 mmol/L of the acid form, 25 mmol/L of the base form and 75 mmol/L of plus ions, because the plus charges must balance $25 + 2 \times 25$. So $I = \tfrac12(0.025 + 4 \times 0.025 + 0.075) = 0.100$ mol/L, and the step is 0.107.

$$ \mathrm{pH} = \qty{5.41}{} - 3 \times \qty{0.107}{} = \qty{5.09}{}. $$

Bower and Bates found 5.08.
:::

Try it on the whole curve and not only on one point: @fig:act-repaired has the nineteen measured points again. The line is computed with the ionic strength of each point. It changes from 0.055 to 0.137 mol/L, because more and more ions with two charges come into the flask. No measured point is more than 0.02 away from the line. That is as good as their measurement.

::: figure fig:act-repaired {fig=a1-06-curve-repaired width=0.98}
The points of 1955 with two computed curves. The upper one has the constant from the table as it is. The lower one has the same constant, corrected for the crowd at each point. Data: [@bower1955].
:::

And the opening? The thin buffer has $I = 0.004$ mol/L and a step of 0.030, so the meter says $7.20 - 3 \times 0.030 = 7.11$. With the salt, $I = 0.104$, the step is 0.108, and the meter says $7.20 - 3 \times 0.108 = 6.88$. The salt did it, and the meter was right all the time. @fig:act-correct has the way in four stations.

::: figure fig:act-correct {fig=a1-06-correct-a-constant width=1}
From the table to the glass: the four stations of a correction, with the numbers of the phthalate.
:::

## What the meter reads {#sec:act-ph}

In P2 the pH was the logarithm of a concentration, and a note said that this is an approximation (@def:pro-ph). Here is the better sentence: *the pH is the negative logarithm of the activity of the hydronium ion*, $\mathrm{pH} = -\log_{10} a_{\ce{H3O+}}$. In the flask of 1955 the activity is $10^{-5.08} = 8.3 \times 10^{-6}$. The concentration is larger, $8.3 \times 10^{-6}/0.782 = 1.06 \times 10^{-5}$ mol/L (@fig:act-ph).

::: figure fig:act-ph {fig=a1-06-ph-is-activity width=1}
Two questions about one flask. The meter answers the first one. For the balance of charge in Chapter 4 you need the second.
:::

This is why tables have two kinds of "constants in 0.1 mol/L of salt". Some count the hydronium ion as an activity, as the meter gives it. Others count it as a concentration, and then the $\mathrm{p}K'$ is lower by one more step. The rows for citric acid in @sec:act-three-rows are of the second kind. If you mix the two kinds, you make a mistake of 0.1, and no table will warn you.

## More dissolves {#sec:act-solubility}

Now the prediction from the first pages. A solid gives ions to the water, and ions come back to the solid. In a crowd the ions in the water count for less, so fewer come back (@fig:act-why-more). More of the solid goes into the water until the product of the *activities* is again $K_\mathrm{sp}$.

::: figure fig:act-why-more {fig=a1-06-why-more-dissolves width=1}
A solid in pure water and in salt water. The salt has no ion in common with the solid. A drawing, and the numbers of ions are not to scale.
:::

::: example ex:act-silver-chloride (Silver chloride in potassium nitrate)
For silver chloride $K_\mathrm{sp} = 1.8 \times 10^{-10}$. How much dissolves in water, and how much in 0.1 mol/L of potassium nitrate?

In water: $s = \sqrt{1.8 \times 10^{-10}} = 1.342 \times 10^{-5}$ mol/L (@ex:sto-agcl).

In the salt: $\gamma s \cdot \gamma s = K_\mathrm{sp}$, so $s = 1.342 \times 10^{-5}/0.782 = 1.72 \times 10^{-5}$ mol/L. That is 1.3 times as much.
:::

::: example ex:act-barium-sulfate (Barium sulfate, with two charges)
Here $K_\mathrm{sp} = 1.1 \times 10^{-10}$, and the simple sum gives $1.049 \times 10^{-5}$ mol/L in water. In 0.1 mol/L of potassium nitrate the two ions have $\gamma = 0.373$ each:
$$ s = \frac{\qty{1.049}{} \times 10^{-5}}{\qty{0.373}{}} = \qty{2.81}{} \times 10^{-5} \text{ mol/L.} $$

So 2.7 times as much dissolves. What did you write down?
:::

@fig:act-more-dissolves has the whole curves. For barium sulfate it shows 2.6 and not 2.7 at 0.1 mol/L. In pure water the few ions from the solid are a small crowd themselves, and the figure counts this, while the example leaves it out. There is a warning in them for everybody who weighs a precipitate, as you will in Chapter 9: a solution full of other salts keeps more of your solid. And where the salt has an ion in common with the solid, two effects pull in opposite directions. The common ion pushes most of the dissolved solid out, and the crowd lets a little of it in again.

::: figure fig:act-more-dissolves {fig=a1-06-more-dissolves width=0.98}
How much more of two solids dissolves when potassium nitrate is in the water. The solubility in pure water is 1. Computed with the rule of Davies.
:::

::: check chk:act-correct-it
1. Read $\gamma$ for one charge and for two charges at 0.05 mol/L from @fig:act-check-correct.
2. The $\mathrm{p}K_\mathrm{a}$ of ethanoic acid is 4.76. What will a meter say at half way when the ionic strength is 0.05 mol/L?
3. Ammonium, $\ce{NH4+}$, is an acid with a plus charge, and ammonia has none. In which direction does the meter move at half way when you add salt?
4. A friend corrects silver chloride and gets *less* solubility in salt water. Which step went wrong?
:::

::: figure fig:act-check-correct {fig=a1-06-check-correct-it width=0.98}
For the check. The rule of Davies for one and two charges.
:::
