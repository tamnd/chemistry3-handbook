---
title: A zero that stays
---

You touch a reference electrode a hundred times a day with the wires of a meter. Each time a few electrons go in or out. By @sec:sit-few-electrons a potential is made of a few nanograms of charge. So why does the zero not walk away?

Volume A1 shows the inside of such an electrode (@def:elc-reference-electrode, @sec:elc-silver-coat). It is a silver wire with a coat of its chloride, in a small sea of its own. It says that the potential stands still. Here you compute *how* still, and you find out what it costs to break it.

## Three stores and one worker {#sec:sit-stores}

At the wire one reaction goes on, and it runs both ways without trouble:
$$ \ce{AgCl + e- <=> Ag + Cl-}. $$ {#eq:sit-silver-chloride}
Two of the three substances are solids. A solid that is there is there, and half of it is as good as all of it. The only thing that can change its strength is the chloride. The law of Nernst (@law:ele-nernst) gives for a thin solution
$$ E = E^\circ - \frac{RT}{F}\ln\frac{c(\ce{Cl-})}{c^\circ}, \qquad E^\circ = \qty{0.2223}{V}. $$ {#eq:sit-chloride}
So the potential hangs on one number, the concentration of chloride. Make it large, and nothing that you do will change it by much.

::: figure fig:sit-silver-chloride-cut {fig=p7-02-silver-chloride-cut width=1}
A silver chloride electrode as three stores. Beside each store: what one microampere takes from it, or adds to it, in one hour. The electrode in the drawing has 5 mL of solution with 3 mol/L of chloride and a coat of 1 mg. Sizes not to scale.
:::

Let one microampere run for an hour. A common voltmeter takes about as much in a year, if you look a hundred times a day for five seconds. The charge is $\qty{1.0e-6}{A} \times \qty{3600}{s} = \qty{3.6e-3}{C}$, or $3.7\times10^{-8}$ mol of electrons.

- *The coat* loses $3.7\times10^{-8}$ mol of silver chloride, 5 µg. A coat of 1 mg lasts almost 190 hours.
- *The chloride* in 5 mL with 3 mol/L is 0.015 mol. It grows by 2.5 millionths of itself.
- *The potential* falls by $25.7\ \text{mV} \times 2.5\times10^{-6} = 6.4\times10^{-5}$ mV, or 64 nV. No meter in a school shows that.

Now let the same current run into something that is no reference. Take a zinc strip in 50 mL of water with $10^{-6}$ mol/L of zinc ions. There are only $5.0\times10^{-8}$ mol of them in the cup. The current adds $1.9\times10^{-8}$ mol, and that is 37 percent more. By @eq:sit-change the step moves by 4.1 mV. This is sixty thousand times as much.

::: figure fig:sit-why-it-stays {fig=p7-02-why-it-stays width=1}
Two electrodes with one microampere for an hour. At this scale the line of silver chloride does not leave zero. The small panel has a scale fifty thousand times finer. Computed from the amounts; the price of a fast current is not in it.
:::

A good zero needs three things, and now you can name each one. *A large store* of whatever sets the potential. *A solid* that gives or takes the rest. And *a quick reaction*, so that a small current is no burden. The first two are arithmetic, and you did it. The third is not: how much voltage does speed cost? Chapter 7 gives the answer.

Test the formula on a real one. With 3 mol/L of chloride, @eq:sit-chloride gives $0.2223 - 0.0257\ln 3 = \qty{0.194}{V}$. The table for 3 mol/kg has 0.210 V [@wikipediasilverchloride2026]. The gap of 16 mV is no mistake in the arithmetic. Three moles in a litre are not a thin solution, and the number of the table has a junction in it as well. So people measure their reference and do not compute it.

What can still spoil it? Traces of bromide, for example. They make the potential more negative [@wikipediasilverchloride2026]. And the frit, a small porous plug at the end of the tube, lets the small sea leak out and yours leak in.

## The one with mercury {#sec:sit-calomel}

For a long time the zero of many laboratories was another electrode, and old papers are full of it. It has liquid mercury in place of the silver, and calomel, $\ce{Hg2Cl2}$, in place of silver chloride. The idea is the same: two insoluble partners and much chloride. With a full solution of potassium chloride it stands at 0.244 V at 25 °C and at 0.248 V at 20 °C [@wikipediasaturatedcalomel2026].

::: figure fig:sit-old-calomel {fig=p7-02-old-calomel width=0.85}
The calomel electrode, as history. Four millivolts for five degrees: the solution holds more salt when it is warm. Mercury is a poison. Nobody opens such an electrode, and a broken one is a case for the safety officer of the school.
:::

You need it in one way only: you will meet its numbers. Silver chloride has taken its place nearly everywhere, because mercury is a danger to people and to rivers.

## One asks, one works {#sec:sit-three-electrodes}

There is a limit to patience. A microampere does nothing to a reference. An ampere would empty its coat in less than a second. What do you do if you want to send a large current through an electrode and still know its potential?

You give the two jobs to two electrodes.

::: figure fig:sit-three-electrodes {fig=p7-02-three-electrodes width=1}
Three electrodes. The current goes from the counter electrode to the one that you study. The meter asks between that one and the reference, and next to nothing runs there. Arrows show electrons in the wires.
:::

The electrode that you study is one end of both loops. In the first loop runs the current, to a *counter electrode* that has no other task. In the second loop sits the meter with the reference, and in it runs next to nothing. This is the same trick as with the four strips of @lab:mob-far-and-thin: the pair that carries is not the pair that asks. Each curve in Chapters 7, 9 and 10 comes from such a set.

One millivolt or more of tilt remains, from the liquid between the reference and the electrode under study. @sec:sit-flat-step said that the liquid is flat only at rest. So people bring the tip of the reference close. Chapter 11 has a way to measure what is left.

::: check chk:a-zero-that-stays
1. A reference has a coat of 0.5 mg of silver chloride. How long can 1 µA run into it before the coat is used up?
2. Somebody fills a silver chloride electrode with 0.001 mol/L of chloride, "because then the salt cannot leak out". Name two things that get worse.
3. In a set of three electrodes the wire to the reference breaks. What does the meter show, and does the current stop?
:::
