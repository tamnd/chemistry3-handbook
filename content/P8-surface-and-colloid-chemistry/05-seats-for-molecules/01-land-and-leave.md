---
title: Land and Leave
---

A surface at rest looks like the most boring thing in the world. *What would you see if you could watch one place of it for a second?*

## A cover that nobody sees {#sec:sts-cover}

Langmuir found out where the gas went. The hot wire splits some molecules of hydrogen into atoms. The atoms fly to the glass and stick there. When he put the bulb into liquid air, the glass took up more. When he warmed the glass, a part of the gas came back, and the rest came at 300 °C [@langmuir1932]. So the gas was not used up. It was *on the glass*.

He also measured how much. At most $1.5\times10^{15}$ atoms sat on each square centimetre [@langmuir1932]. That number says a lot. Atoms that lie side by side in one layer give a value of this size. If the glass soaked up gas as a sponge soaks up water, there would be no reason for just one layer.

::: figure fig:sts-look {fig=p8-05-look-here-first width=1}
Look here first. The surface is a row of places. One molecule lands, one leaves, and the others sit.
:::

We call such a place a *seat*. (Papers say "site".) A solid holds the atoms in its inside from all sides. At the surface one side is open. This is what an edge costs, and a molecule that sits down pays a part of it back.

::: definition def:sts-adsorption (Adsorption and desorption) {lean="none: a definition"}
**Adsorption** is the process in which molecules from a gas or a liquid come to be held on a surface. **Desorption** is the way back. The share of the seats that are taken is the **surface coverage** $\theta$. It has no unit and lies between 0 and 1.
:::

One letter makes a large difference. In *ab*sorption the molecules go into the inside. Carbon dioxide in water is absorbed. Butane on carbon is adsorbed (@fig:sts-ad-and-ab). When nobody knows which of the two it is, people say *sorption*, as in @def:jam-sorption-isotherm for water in food.

::: figure fig:sts-ad-and-ab {fig=p8-05-words-ad-and-ab width=1}
Left, adsorption: the molecules are on the surface and none is inside. Right, absorption: they spread through the whole body. An amount that is adsorbed grows with the area. An amount that is absorbed grows with the volume.
:::

A hand's breadth of glass has few seats. So whoever wants to hold much gas needs much surface in little space. Carbon with fine holes has it. One gram can have more surface than a tennis court, and Chapter 6 shows how one measures this.

## How often does somebody knock? {#sec:sts-knock}

Think of one seat of $0.1\ \mathrm{nm^2}$ in a room full of nitrogen. How often is it hit? P6 gives the number of hits on a wall (@law:top-flux):
$$ \text{hits per area and time} = \frac{p}{\sqrt{2\pi m k T}}. $$

::: example ex:sts-hits (Knocks on one seat)
*Question.* Nitrogen has 1 bar and 25 °C. How often does a molecule hit one seat of $0.1\ \mathrm{nm^2}$? And at $10^{-7}$ Pa?

*Plan.* Hits per square metre, then times the area of a seat.

*Work.* One molecule has the mass $m = 0.02801/(6.022\times10^{23}) = 4.65\times10^{-26}$ kg, and $kT = 4.12\times10^{-21}$ J. So
$$ \frac{10^{5}}{\sqrt{2\pi\times\qty{4.65}{}\times10^{-26}\times\qty{4.12}{}\times10^{-21}}} = \qty{2.9}{}\times10^{27}\ \text{hits per m}^2\text{ and second}. $$
A seat has $10^{-19}\ \mathrm{m^2}$, so it is hit $2.9\times10^{8}$ times in a second. That is once in 3.5 ns.

At $10^{-7}$ Pa the pressure is $10^{12}$ times lower. The seat waits $3.5\times10^{-9}\times10^{12} = 3500$ s, about an hour.

*Check.* @ex:top-nitrogen-wall has the same number for a wall. The number of hits goes up with $p$ in proportion, as it must when the molecules do not see each other.

*What it means.* In air no surface is bare. A clean surface that keeps what hits it is covered within some nanoseconds. Whoever wants to study a clean metal needs a vacuum like the second case, and even there the hour runs.
:::

::: figure fig:sts-hits {fig=p8-05-hits-on-one-seat width=1}
One seat at four pressures. From the first line to the last the pressure falls by a factor of $10^{12}$, and the wait grows by the same factor. The drawn crowds are symbols and not to scale.
:::

Not each hit is a landing. Some molecules bounce off like a ball. The share that stays is called the *sticking share* $s$. It differs from pair to pair, and we do not need its size now. We only need that it belongs to an *empty* seat.

## A hold and a wall {#sec:sts-hold}

Why does a molecule stay? Because its energy is lower there. When it comes near, the solid pulls it. When it comes too near, the electrons push it back. Between the two lies a well, and the depth of the well is the *hold* $q$ (@fig:sts-well).

::: figure fig:sts-well {fig=p8-05-well-and-ladder width=1}
Energy against distance for two kinds of hold. The shallow well lies farther out: the molecule stays whole and is only pulled. The deep well lies near: atoms share electrons with the solid. Both curves are drawn as an idea, with depths that we chose.
:::

So there are two kinds of hold. In the first one the molecule is held by the same weak forces that make a gas a liquid. It is the *weak hold*. In the second one a real bond is formed, and often the molecule breaks for it, as hydrogen does on the hot wire. We come back to the two in @sec:sts-weak-or-bond.

## How long does it stay? {#sec:sts-stay}

A molecule on a seat shakes. Take $\tau_0 = 10^{-13}$ s for one swing, which is a usual size for an atom in a solid. Each swing is one try to get out. A try works if the molecule has the energy $q$ at this moment, and the chance for this is $\mathrm{e}^{-q/(RT)}$. So on average it needs $\mathrm{e}^{q/(RT)}$ tries.

::: definition def:sts-stay-time (Stay time) {lean="none: a definition with a model for its size"}
The *stay time* $\tau$ is the mean time that a molecule sits on its seat. For a hold $q$ per mole it is about
$$ \tau = \tau_0\,\mathrm{e}^{q/(RT)}. $$ {#eq:sts-stay}
The rate at which a full seat gets empty is $1/\tau$.
:::

This is the law of Arrhenius, read the other way round (@law:war-arrhenius). The barrier of leaving is the depth of the well.

::: example ex:sts-stay (From picoseconds to years)
*Question.* How long does a molecule stay at 25 °C if the hold is 10, 40, 80 and 120 kJ/mol?

*Plan.* $RT = 2.479$ kJ/mol. Then @eq:sts-stay four times.

*Work.* For 40 kJ/mol the power is $40/2.479 = 16.1$, and $\mathrm{e}^{16.1} = 1.0\times10^{7}$. So $\tau = 10^{-13}\times10^{7} = 10^{-6}$ s.

| Hold, kJ/mol | $\mathrm{e}^{q/(RT)}$ | Stay time | In words |
| ---: | ---: | ---: | :--- |
| 10 | 56 | $5.6\times10^{-12}$ s | some swings, then off |
| 40 | $1.0\times10^{7}$ | $1.0\times10^{-6}$ s | a microsecond |
| 80 | $1.0\times10^{14}$ | 10 s | two or three breaths |
| 120 | $1.1\times10^{21}$ | $1.1\times10^{8}$ s | three years |

*Check.* Each step of 40 kJ/mol multiplies by the same $10^{7}$. The table does this.

*What it means.* The energy goes up twelvefold, and the time by a factor of nearly $10^{20}$. A small error of the energy is a large error of the time. With this $\tau_0$ we know only the size of each number, not its second digit.
:::

::: figure fig:sts-stay {fig=p8-05-time-to-stay width=1}
Stay time against hold, on a scale where each step is a factor. Warm the surface from 25 to 100 °C and all times get shorter, the long ones most.
:::

At 100 °C the molecule with 120 kJ/mol stays for less than two hours, and not for three years. That is why people heat a glass vessel while they pump the air out of it. They do not want to wait for the water on its walls.

::: check chk:sts-stay
1. Carbon dioxide is *in* a glass of lemonade, and the smell of smoke sticks *to* the fibres of a coat. Which one is absorption, and which one is adsorption?
2. The pressure of nitrogen is 1 Pa. How long does a seat wait for a knock?
3. A closed tube holds carbon and a little gas at 25 °C. Somebody warms it to 75 °C (@fig:sts-check-warm). What happens to the number of molecules on the seats, and what happens to the pressure?
:::

::: figure fig:sts-check-warm {fig=p8-05-check-warm-the-tube width=1}
For question 3. Draw the right side before you go on.
:::
