---
title: Problems
---

You need $F = \qty{96485}{C/mol}$, $RT/F = \qty{25.7}{mV}$ at 25 °C, and the bricks of @sec:mob-bricks for the ions. The border of a metal and water holds 20 µC on a square centimetre for each volt. All cells here are cells on paper, and all readings are invented unless a source stands beside them.

## Short ones {#sec:sit-short-ones}

::: exercise exr:sit-from-calomel {level=1 kind=computation}
A paper gives −0.55 V "vs SCE". What is the number on the hydrogen scale, and what would somebody read against silver chloride with 0.210 V?
:::

::: exercise exr:sit-fill-the-staircase {level=1 kind=data}
@fig:sit-problem-staircase shows a staircase with one step left out. The voltage of the cell is 1.10 V. How high is the missing step? Which of the heights in the drawing can a meter confirm? The copper solution is made ten times thinner. What is the missing step now, and what does the meter say?
:::

::: figure fig:sit-problem-staircase {fig=p7-02-problem-staircase width=0.95}
For @exr:sit-fill-the-staircase. The potential through a cell of zinc and copper with two copper wires. The heights inside are invented.
:::

::: exercise exr:sit-four-pairs {level=1 kind=computation}
In a pile each pair of zinc and copper with wet paper gives 0.72 V at rest. What do two pairs give, and what do four? How many pairs do you need for at least 2 V? Volta's column of 40 pairs began and ended with an extra disc. What did the two extra discs add?
:::

::: exercise exr:sit-silver-and-copper {level=1 kind=computation}
A cell stands in one line as Ag | AgCl | Cl⁻ || Cu²⁺ | Cu. Compute its standard voltage from the table on the page "Any two rungs". Which way do the electrons go in the wire? Write the reaction.
:::

::: exercise exr:sit-a-fifth-of-a-volt {level=1 kind=estimation}
How much charge sits on 1 cm² at a step of 0.20 V? How many electrons is this, and for how many of the $1.77\times10^{15}$ surface atoms of copper is there one? How many nanograms of zinc have to leave a zinc strip for it?
:::

## Two ideas in each {#sec:sit-two-ideas}

::: exercise exr:sit-salt-meets-salt {level=2 kind=computation}
Table salt of 0.10 mol/L touches table salt of 0.010 mol/L at 25 °C. How large is the step between the two waters, and which side is negative? Then somebody makes the thin side a hundred times thinner still. By what factor does the step grow?
:::

::: exercise exr:sit-two-papers {level=2 kind=data views=true}
One paper has 0.155 V for a couple X, measured against saturated calomel with 0.244 V. Another paper has −0.620 V for a couple Y, against silver chloride with 0.210 V. Draw one line with the five marks on it: hydrogen, the two references, X and Y. What is the voltage of a cell of Y and X? What would you get if you forgot the zeros?
:::

::: exercise exr:sit-one-pair-wrong {level=2 kind=computation}
Somebody builds a pile of four pairs and puts one of them upside down. Each pair has 0.72 V and takes 500 ohm. What is the voltage at rest? What is the current through 100 ohm, and what would it be without the mistake? Is it better to turn the wrong pair round, to take it out, or to leave it?
:::

::: exercise exr:sit-ten-hours {level=2 kind=estimation}
A silver chloride electrode has 5.0 mL of solution with 3.0 mol/L of chloride. Its coat is 1.0 mg of $\ce{AgCl}$ (143.3 g/mol). By mistake a current of 10 µA runs through it for ten hours, so that $\ce{AgCl}$ takes electrons. By how much does its potential change? How much of the coat is gone? What breaks first if nobody notices the mistake?
:::

::: exercise exr:sit-hidden-junction {level=2 kind=data views=true}
Two equal wires of silver with silver chloride stand in hydrochloric acid. The left one has 0.10 mol/L and the right one 0.010 mol/L. If the two acids touch, the meter shows 97.3 mV. If a bridge with full potassium chloride joins them, it shows 59.2 mV. Both numbers are computed. (a) Which of the two is the difference between the two electrodes? (b) Draw both staircases, one above the other. (c) Find the transport number of $\ce{H+}$ from the first number.
:::

## Longer ones {#sec:sit-longer-ones}

::: exercise exr:sit-common-ion {level=3 kind=derivation}
Hydrochloric acid and potassium chloride have the same concentration, and they touch. In the layer between them the chloride is the same everywhere, and $\ce{H+}$ gives way to $\ce{K+}$. (a) Show with the condition "no current" that $\mathrm{d}\varphi = -\frac{RT}{F}\,\mathrm{d}\ln\kappa$ at each place. (b) Conclude that $\varphi_2 - \varphi_1 = \frac{RT}{F}\ln\frac{\Lambda_1}{\Lambda_2}$, however the two waters mix in the layer. (c) Compute it for hydrochloric acid against sodium chloride, both 0.1 mol/L, with $\Lambda = 391.1$ and $106.7\times10^{-4}$ S m²/mol. Two wires with silver chloride gave 33.1 mV [@mesmer1991].
:::

::: exercise exr:sit-other-charges {level=3 kind=derivation}
Extend @der:sit-junction to a salt whose ions have the charge numbers $z_+$ and $z_-$. Show that
$$ \varphi_2 - \varphi_1 = \left(\frac{t_-}{\lvert z_-\rvert} - \frac{t_+}{z_+}\right)\frac{RT}{F}\ln\frac{c_2}{c_1}. $$
Compute it for calcium chloride that gets ten times thinner. The brick of $\ce{Ca^2+}$ is $120\times10^{-4}$ S m²/mol.
:::

::: exercise exr:sit-dry-ring {level=3 kind=context}
A wire of zinc and a wire of copper are joined at both ends to a ring. No water is near. (a) Say what $\varphi$ does on a walk around the ring, and what $\tilde\mu_\mathrm{e}$ does. (b) Why does no current run? Give one reason from the steps and one from the energy. (c) You cut one joint and put a drop of salt water in the gap. What changes for the electrons? (d) A friend says: "Then the drop makes the electricity." Volta says: "The metals do." Correct both in two sentences.
:::

::: exercise exr:sit-slow-meter {level=3 kind=computation}
A cell has an unknown voltage $E$ and an unknown resistance $r$ inside. A meter with 1.0 megohm between its sockets shows 0.350 V. A meter with 10 megohm shows 0.636 V. (a) Find $E$ and $r$. (b) What would a meter with 100 megohm show? (c) A school buys the first kind of meter, because "all meters show volts". For the pile in @lab:sit-stack-by-stack this does no harm. Why not?
:::

::: exercise exr:sit-planet-without-hydrogen {level=3 kind=context}
On a planet with little hydrogen the chemists choose copper in a solution of its ions as their zero. (a) Write their numbers for zinc, hydrogen and silver. (b) Which of these change, and which stay? They are the voltage of zinc with silver, its constant of balance, the sign of zinc, and a rule. The rule says: "a metal with a negative number gives hydrogen in an acid". (c) Our table lists the hydrogen electrode with 0 V at each temperature. What does theirs say about hydrogen when it gets warm? (d) They send us their whole table by radio. Which one measurement do we have to make before we can read it?
:::
