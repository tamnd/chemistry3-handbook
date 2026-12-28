---
title: A Ladder in Volts
---

## Who takes from whom? {#sec:nad-who-takes}

Mix two substances. One can give electrons, and the other can take them. Will it happen? In P7 you learned to ask an instrument: build a cell from the two, and read the voltage. Nobody builds a new cell for each question. One gives each pair a number once, against hydrogen, and then compares numbers.

A *pair* is one substance in two forms. The form with the additional electrons is full, and the other one is empty: NAD⁺ is empty and NADH is full, $\ce{O2}$ is empty and $\ce{H2O}$ is full. The number of a pair is its potential. The rule is short:

*Electrons go by themselves from the pair with the lower number to the pair with the higher number.*

Many people stumble here, because things usually fall from high to low. The reason is a sign from the time before anybody knew the electron. An electron has a negative charge, so for an electron the high places are the negative ones. We draw the scale so that you can trust your eyes. In @fig:nad-ladder the negative numbers are at the top, and electrons fall down.

::: figure fig:nad-ladder {fig=b2-04-ladder width=1 interactive=pick-two-rungs}
The ladder of this volume at pH 7 and 25 °C, drawn to scale. Beside each rung stand the empty form and the full form. An electron falls from a rung to any rung below it. Data: the half reactions of our data set [@wikipediahalfreactions2026; @sarewicz2021; @wikipediacytochromec2026].
:::

At the top sits a pair that hardly any carrier can fill. Near the top are the carriers of this chapter, NADH and NADPH. In the middle are the fuels and what becomes of them. At the bottom, far below all others, is oxygen. Look at the empty space above it. No other substance of the table comes near to oxygen, and all that breathes lives from this gap.

::: remark rem:nad-small-stroke (The small stroke)
Tables for chemists hold for 1 mol/L of H⁺, that is, for pH 0. No cell lives there. So biochemists write $E^{\circ\prime}$, with a stroke, for the potential at *pH 7*, with all other substances in their standard states. For many pairs this makes a large difference. Hydrogen itself has 0 V at pH 0 and −0.41 V at pH 7, and oxygen goes from +1.23 V to +0.82 V. Both move by the same 0.41 V (@law:pou-water-lines). Never take one number from each table.
:::

## What is a step worth? {#sec:nad-worth-of-a-step}

Now from volts to energy. It is the same sum as with the battery. A charge falls through a voltage, and the energy is the product. For one mole of a reaction in which $n$ electrons change hands, the charge is $nF$.

::: law law:nad-volts-to-kilojoules (From volts to kilojoules) {evidence=lab:ent-one-cell-many-temperatures lean="none: a law of nature, recalled from Volume P7"}
If $n$ electrons go from a pair with the potential $E^{\circ\prime}_1$ to a pair with the potential $E^{\circ\prime}_2$, the reaction has
$$ \Delta G^{\circ\prime} = -nF\,\Delta E^{\circ\prime}, \qquad \Delta E^{\circ\prime} = E^{\circ\prime}_2 - E^{\circ\prime}_1 , $$ {#eq:nad-volts-to-kilojoules}
with $F$ = 96.485 kJ/(V mol). The taker comes first in the difference, and the giver is subtracted.
:::

You know this law from P7 (@sec:ent-volts-to-joules), where a voltmeter measured a Gibbs energy. Here is the short form for the head: *one electron, one volt, about 96 kJ/mol; two electrons, one volt, about 193 kJ/mol.* A positive $\Delta E^{\circ\prime}$ gives a negative $\Delta G^{\circ\prime}$, so the electrons fall by themselves.

::: figure fig:nad-volt-to-kilojoule {fig=b2-04-volt-to-kilojoule width=1}
From a step in volts to kJ/mol, for one electron and for two. The marks are three steps of this chapter.
:::

::: example ex:nad-top-to-bottom (From NADH to oxygen in one jump)
Two electrons go from NADH to oxygen. What is it worth, and how many ATP would that be?

*Solution.* The step is $\Delta E^{\circ\prime} = 0.82 - (-0.32) = 1.14$ V. So
$$ \Delta G^{\circ\prime} = -2 \times \qty{96.485}{} \times \qty{1.14}{} = -220\ \mathrm{kJ/mol}. $$
In a cell, ATP costs about 50 kJ/mol (Chapter 2). Four of them cost 200, and 20 are left.

*Check.* The reaction is $\ce{NADH + H+ + 1/2 O2 -> NAD+ + H2O}$. Half a molecule of $\ce{O2}$ takes two electrons, so the count agrees. And the number is a ceiling. No machine gets everything, and Chapter 11 will find about two and a half ATP.
:::

So the answer to the question at the beginning is "about four, at the best". Did you write "one or two"? Then you may have had the real cell in mind. Did you write "about ten"? Look at the price of an ATP again.

Now you can also see *why there are steps*. No reaction makes four ATP at one blow. If the two electrons fell in one jump, a machine that makes one ATP would catch 50 of the 220 kJ, and the rest would be heat. That is a flame. A stairway with several landings gives you several chances to catch something.

::: example ex:nad-succinate (A fuel that starts lower)
Succinate becomes fumarate and gives two electrons away. How much is its fall to oxygen worth? And could it fill NAD⁺ on the way?

*Solution.* From +0.03 V to +0.82 V there are 0.79 V, and
$$ \Delta G^{\circ\prime} = -2 \times \qty{96.485}{} \times \qty{0.79}{} = -152\ \mathrm{kJ/mol}. $$
To NAD⁺ the step is $-0.32 - 0.03 = -0.35$ V. This gives +67.5 kJ/mol, a climb.

*Check.* The fall from NADH and the fall from succinate differ by $220 - 152 = 68$ kJ/mol, which is exactly the climb. So succinate cannot fill NAD⁺. It needs another carrier, one that stands lower, and @sec:nad-flavin has it.
:::

::: pitfall pit:nad-volts-do-not-count (Volts do not count electrons)
A step of 0.57 V is 55 kJ/mol for one electron, 110 for two and 220 for four. A volt belongs to each unit of charge, and a kilojoule belongs to all that go together. So the first question is always: how many electrons does my equation have? Double the equation, and $\Delta G^{\circ\prime}$ doubles, while $\Delta E^{\circ\prime}$ stays.
:::

## What the ladder does not say {#sec:nad-not-said}

The ladder is a map of heights, and a map of heights does not tell you everything.

**It does not say how fast.** Sugar stands far above oxygen, and a bag of sugar lies in the air of the kitchen for years. Without a carrier and an enzyme there is no path.

**It does not say how much there is.** The numbers hold when the full form and the empty form are equally many. In a cell this is almost never true. @sec:nad-real-potential will move the rungs.

**It does not say that a rung is worth anything by itself.** "NADH has −0.32 V" is a height above the sea. Only the *way down* pays, and it needs somebody at the lower end. No oxygen, no 220 kJ. Then the next taker is much nearer, and Chapter 6 will show how little is left.

::: check chk:nad-which-runs
@fig:nad-check-which-runs has four pairs on a scale without numbers.

1. Can the full form of B give its electrons to the empty form of C? And to that of A?
2. Which two pairs give the largest $\Delta E^{\circ\prime}$?
3. From A to B is 0.10 V, and from B to D is 0.40 V, with two electrons each time. What is $\Delta G^{\circ\prime}$ from A to D?
:::

::: figure fig:nad-check-which-runs {fig=b2-04-check-which-runs width=0.97}
For @chk:nad-which-runs. Four pairs, A to D, with the most negative potential at the top.
:::
