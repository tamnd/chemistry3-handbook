---
title: The staircase from E to G
---

You have an energy with five decimals, from the end of a search. It belongs to *one* molecule with all its nuclei at rest, at the bottom of a valley. No such molecule exists. In your flask there are some $10^{23}$ of them, at 298 K, and each one shakes, turns and flies. How do you get from the one to the other?

## One number for a molecule at rest {#sec:ens-one-number}

Chapter 4 ended with $E$ at a minimum. Chemists rarely ask for it. They ask how much heat comes out, and that is $\Delta H$. They ask which side of a reaction wins, and that is $\Delta G$. Between $E$ and $G$ there are four steps, and a program climbs all of them when you ask for "frequencies" or "thermochemistry". It prints each step on a line of its own. If you can name the lines, you can check them.

::: figure fig:ens-staircase-from-e-to-g {fig=q2-06-staircase-from-e-to-g width=1}
The steps from $E$ to $G$ for one mole of water vapour, to scale. The numbers come from measured bands and constants of turning [@cccbdb2022]. The zero of the axis is the bottom of the valley.
:::

::: remark rem:ens-to-come (Numbers that are still to come)
We planned to climb this staircase with molecules that we computed. Our runs have not ended. They are the four gases of @sec:ens-four-gases with three methods and two sets of functions, and a second group, among them acetone, butane and a pair of water molecules. So you find no energy, no structure and no wave here that comes from a run of ours.

These places are open. In @sec:ens-two-staircases a computed $\Delta E$ will stand beside each $\Delta H$, and a pair of water molecules as a third case. In @sec:ens-two-gaps the waves of the methods will stand beside the measured ones. @sec:ens-misfit will show how far the constant of each method lies from the table. In @sec:ens-soft acetone will show the noise of a loose stop, and in @sec:ens-the-row butane will get its row. We put nothing into these places until then.

The numbers that you do find are of two kinds. Other people measured them, and the source stands beside them. Or they are sums of this chapter, made from such measured numbers.
:::

## Four steps {#sec:ens-four-steps}

::: law law:ens-staircase (From the energy of one molecule to the Gibbs energy of a mole) {lean="none: a sum of parts that P3 and P6 define; that a mole of thin gas behaves so is measured"}
For a mole of thin gas at the temperature $T$ and the pressure $p$,
$$ G(T) = E + E_\mathrm{zp} + [H(T) - H(0)] - TS(T). $$ {#eq:ens-staircase}
Here $E_\mathrm{zp}$ is the energy that the nuclei keep at 0 K, $H(T) - H(0)$ is the heat that the gas takes up on its way to $T$ at constant pressure, and $S(T)$ is its entropy. The sum of the first two is $E_0$, and the sum of the first three is $H(T)$.
:::

*Step one: the zero-point energy.* A spring never rests. Its lowest level lies half a step above the bottom, so a molecule keeps $\tfrac12 hc\sum\tilde\nu_i$ even at 0 K (@sec:nmd-count tells how many waves there are). This step needs only the waves.

*Step two: the heat.* From 0 K to $T$ the molecules take up energy. Each direction of flight and each axis of turning takes $\tfrac12RT$, and each spring takes what its levels allow. This step needs the waves and the temperature.

*Step three: the push.* A gas at constant pressure pushes the air away. For a mole of thin gas $pV = RT$, which is 2.48 kJ/mol at 298.15 K. Many programs add it silently to step two, and then you see one line in place of two.

*Step four: the entropy.* $-TS$ goes down, and it goes far down. This step needs all that the program has: the mass, the shape, the waves, the temperature and the pressure. It is the largest step for each small gas, and it is the step where the errors live.

::: example ex:ens-zero-point (Two waves at 0 K)
One wavenumber is worth $\qty{0.011963}{kJ/mol}$, and the zero-point energy has half of it.

*A stretch at 3000 cm⁻¹:* $\tfrac12\times0.011963\times3000 = \qty{17.9}{kJ/mol}$.

*A twist at 100 cm⁻¹:* $\tfrac12\times0.011963\times100 = \qty{0.6}{kJ/mol}$.

*Look back.* A reaction that breaks a bond to hydrogen loses a stretch, and that one stretch moves $\Delta E_0$ by some 18 kJ/mol. The stiff waves rule step one. In step four it is the other way round: there the soft ones rule.
:::

## Two staircases {#sec:ens-two-staircases}

For a reaction we subtract the staircase of the reactants from that of the products. A part that both sides have cancels. How much is left depends on one thing more than on any other: does the number of molecules change?

::: figure fig:ens-same-staircase-two {fig=q2-06-same-staircase-two-reactions width=1}
The heat, the entropy and the Gibbs energy of two reactions at 298.15 K and 1 bar, from measured heats and tables of entropies [@cox1989]. Left, the number of molecules stays the same. Right, four molecules become two. The place for a computed $\Delta E$ is open (@rem:ens-to-come).
:::

The first reaction is $\ce{CO + H2O -> CO2 + H2}$. Two molecules go in and two come out. Its heat is $-41.2$ kJ/mol, and the entropy takes back 12.5 of it. The second reaction makes ammonia, $\ce{N2 + 3 H2 -> 2 NH3}$. Its heat is more than twice as large, $-91.9$ kJ/mol. But four molecules become two, and the entropy takes back 59.1. In the end the two reactions have nearly the same $\Delta G$, $-28.6$ and $-32.8$ kJ/mol. If you look only at the heats, you will not guess this.

Both reactions start with a $\Delta H$ here and not with a $\Delta E$. There is a reason. No molecule lies at rest at the bottom of its valley, so nobody can measure $\Delta E$. It exists only in a calculation. The zero-point energy and the heat stand between the two.

Each molecule that flies free has about 150 J/(mol K) from its flight, and as much as 40 more from its turning. At room temperature this is some 50 kJ/mol in $TS$. When two molecules become one, half of that is lost. So $\Delta G$ lies tens of kJ/mol above $\Delta E$, whatever the method. *A pair can be bound in $E$ and fall apart in $G$.* Chemists who compare $\Delta E$ with a constant that somebody measured have forgotten the largest step.

::: misconception mis:ens-e-is-g (A negative energy means that the reaction goes)
**The idea.** $\Delta E$ from the program is negative, so the products win.

**Why it feels right.** Water runs downhill, and the valley of the products is deeper. For a reaction with equal numbers of molecules on both sides the two signs often agree.

**What is wrong.** $\Delta E$ compares two bottoms of valleys. A flask compares numbers of ways, too. When two molecules become one, the entropy takes tens of kJ/mol, and a shallow valley does not pay for that. We found no study of learners about computed energies. P3 has what is known about the Gibbs energy itself. @sec:ens-two-staircases has the two cases side by side.

**A test.** Take the reaction to ammonia. Hold $\Delta H = \qty{-91.9}{kJ/mol}$ and $\Delta S = \qty{-198}{J/(mol K)}$ fixed. Say the sign of $\Delta G$ at 298 K and at 1000 K. ($-91.9 + 59.1$ is negative, and $-91.9 + 198$ is not.)
:::

## Where the formulas hold {#sec:ens-where-it-holds}

::: law law:ens-minimum-only (Only at a place without slope) {lean="none: a condition for the use of the formulas, and a rule for reports"}
The steps hold for a structure at which the slope of the energy is zero, computed with the same method as the waves. At a minimum all $3N-6$ waves are real, or $3N-5$ for a line of atoms. An imaginary wave is no spring: it has no levels, and the program leaves it out of all sums. If there is one, the report says so.
:::

A pass has one imaginary wave, and it must be left out there; Chapter 5 uses this. In a structure that you wanted to be a minimum, an imaginary wave is a message. You stand on a hill in one direction, and the $G$ that the program prints belongs to no substance.

The rule has a second half that is broken often: *the same method for the search and for the waves*. A structure from one method is no minimum for another. There the slope is not zero, and the "waves" are curvatures at the side of a valley. A better *energy* at the same place is fine, and many papers do it. Chapter 2 tells how they write it.

::: figure fig:ens-check-name-the-step {fig=q2-06-check-name-the-step width=1}
Five numbers for methane, from measured bands and constants of turning [@cccbdb2022], for the first question. Four are steps of the staircase, and one is where it ends.
:::

::: check chk:the-staircase
1. @fig:ens-check-name-the-step has five numbers for one gas. Which of them is which step, and which one is the end?
2. A program prints "thermal correction to $H$". Which of the four steps are in it?
3. For $\ce{H2 + I2 <=> 2 HI}$ in the gas, is $\Delta G - \Delta E$ a few kJ/mol or some fifty? How do you know it without a computer?
:::
