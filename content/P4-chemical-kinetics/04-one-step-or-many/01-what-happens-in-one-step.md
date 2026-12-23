---
title: What happens in one step
---

A bill from a restaurant says two soups, one fish, one coffee. It does not say who ate what, or in which order. An equation is such a bill. $\ce{2N2O5 -> 4NO2 + O2}$ says what is gone and what has come when all is over.

An elementary step is another kind of sentence. It says what happens in one event, to these few particles, now. P2 has the definition (@def:fas-elementary-step). The trouble is that both look the same on paper: formulas, plus signs, an arrow. @fig:ste-three-views shows one step and one sum at the same time, for the gas of the pupil.

::: figure fig:ste-three-views {fig=p4-04-three-views-step-and-sum width=1}
One gas in three views. In the bulb the brown colour grows. Among the particles, one $\ce{N2O5}$ breaks into two parts: this is one step. On the page stands the sum of all the steps. The particles are not to scale.
:::

So this volume puts a frame round each step. A line of a mechanism stands in a box, with the number of the step beside it. A sum stands free. When you see no frame, do not ask who met whom.

::: figure fig:ste-frame {fig=p4-04-frame-for-a-step width=1}
How this volume draws the two. A step has a frame and a number, and its picture shows one event. A sum has no frame and no picture of an event.
:::

## One, two, and hardly ever three {#sec:ste-one-two-three}

How many particles can take part in one event? Count those that must come together before anything happens.

::: definition def:ste-molecularity (Molecularity) {lean="none: a definition, with nothing to prove"}
The **molecularity** of an elementary step is the number of particles that take part in its event, counted on the left side. A step with one particle is *unimolecular*, a step with two is *bimolecular*, and a step with three is *termolecular*.
:::

One: a molecule breaks, or it bends into another form, and no partner is needed at this moment. Two: a partner arrives, and something changes hands. Three: three particles must be in the same small place at the same time.

::: figure fig:ste-partners {fig=p4-04-one-two-three-partners width=1}
Three events. By itself, a bromine molecule opens. With a partner, a hydrogen atom takes one atom of $\ce{Br2}$. With two partners, two bromine atoms join, and a third particle M flies off with the energy. The balls are not to scale.
:::

The word belongs to steps only. "The molecularity of $\ce{2N2O5 -> 4NO2 + O2}$" is a question without an answer, as you cannot ask in which second a bill was eaten. The *order* is another thing again. It comes from an experiment, and any reaction with a simple law has one.

How rare is the third kind? You can estimate it with a sphere.

::: example ex:ste-three-that-meet (How often is a third one near?)
Two molecules of a gas have met. How large is the chance that a third one is there at the same time, at 1 bar and 25 °C?

Say that "there" means closer than one diameter of a small molecule. We take $d = \qty{0.37}{nm}$, our round number for a molecule such as $\ce{N2}$. The gas has
$$ n = \frac{p}{\const{k_B}\,T} = \frac{\qty{1.00e5}{Pa}}{\qty{1.381e-23}{J/K} \times \qty{298}{K}} = \qty{2.43e25}{m^{-3}} $$
molecules in a cubic metre. The sphere with the radius $d$ has the volume $\tfrac{4}{3}\pi d^3 = \qty{2.12e-28}{m^3}$. The product is 0.0052.

So a third one is near in about 1 of 190 meetings. This is a rough number. With 0.30 nm for $d$ it is 1 of 370, and with 0.40 nm it is 1 of 150. But it is not one half, and it is not one in a million.
:::

Two things follow. A step with three partners is rare and still possible. When two atoms join, they need the third one, because somebody has to carry the energy away. Chapter 9 is about this. And the number goes with the pressure: at a tenth of the pressure a third partner is ten times as rare. For four partners you multiply by such a factor once more. We know of no step with four, and an equation with five molecules on the left is a sum.

::: figure fig:ste-three-at-once {fig=p4-04-three-at-once width=0.8}
The chance that a third molecule is within 0.37 nm when two have met, at 25 °C, against the pressure. Both scales go in steps of ten. Computed as in @ex:ste-three-that-meet, for an ideal gas.
:::

## The law of a step {#sec:ste-law-of-a-step}

For a sum you must measure the law. For a step you can write it down, and here is why. Take a step $\ce{A + B -> C}$, and put twice as many A into the vessel. Nothing about a single event has changed. There are twice as many pairs of an A and a B, and so twice as many events in each second.

::: law law:ste-rate-of-a-step (The rate of an elementary step) {evidence=lab:ste-the-iodide-of-1899 lean="none: a statement about nature, for a mixture in which the partners are spread at random"}
The rate of an elementary step is a constant times the concentration of each particle that takes part, each counted as often as it takes part. For steps with one and with two particles:
$$ \ce{A ->}:\; r = k\,[\mathrm{A}], \qquad \ce{A + B ->}:\; r = k\,[\mathrm{A}][\mathrm{B}], \qquad \ce{2A ->}:\; r = k\,[\mathrm{A}]^2. $$ {#eq:ste-rate-of-a-step}
The constant depends on the temperature, and not on the concentrations.
:::

In one sentence: in a step the coefficients are the orders. This is the rule that pupils use for every equation. It is a good rule in the wrong place.

::: figure fig:ste-order-of-a-step {fig=p4-04-order-of-a-step width=1}
Three steps, their laws, and the rate when you add more A. All numbers are compared with the start. Twice the A gives twice the rate in the first two, and four times the rate when two A have to meet.
:::

Two remarks about the last form. For $\ce{2A -> P}$ the rate $r$ counts events, and each event uses two A. So A falls at $2r = 2k\,[\mathrm{A}]^2$. Some authors put the 2 into the constant. When you copy a constant of such a step, look which way the author counts (@sec:rat-two-equations).

The second remark is about the condition. The partners must be spread at random, and the events must not disturb the crowd. In a thick liquid, where partners need a long time to find each other, the law has to be looked at again (Chapter 12). For a molecule that breaks by itself in a thin gas, $k$ falls with the pressure (Chapter 9). For the steps of this chapter the law is good.

## Can it be one step? {#sec:ste-can-it-be}

Look at a line with an arrow, and ask three questions. Do at most two particles meet, or three when one of them only carries the energy away? Can the change happen in one event, with one or two bonds that open or close? Is each product there at once, or does it need another partner first?

$\ce{H + Br2 -> HBr + Br}$ passes. One bond opens and one closes. $\ce{2H2 + O2 -> 2H2O}$ fails at the first question and again at the second.

::: figure fig:ste-step-judge {fig=p4-04-step-judge width=1 interactive=step-judge}
Eight lines with an arrow. Which of them can be one step, and which can only be a sum? In the moving figure you decide first, and then the figure answers.
:::

A line that passes *can* be a step. It need not be one. $\ce{H2 + I2 -> 2HI}$ passes all three questions, and for seventy years people took it for one step. @sec:what-a-law-cannot-say tells what became of it.

::: check chk:what-happens-in-one-step
1. What is the molecularity of each of the four steps in @fig:ste-check-molecularity?
2. In a step $\ce{A + B -> C}$ you halve the volume of the vessel, and nothing else changes. By which factor does the rate change?
3. The law of a reaction $\ce{2A + B -> C}$ is $r = k\,[\mathrm{A}]^2[\mathrm{B}]$. Does this show that three particles meet?
4. Somebody says: "This reaction has the order one half, so its molecularity is one half." What is wrong?
:::

::: figure fig:ste-check-molecularity {fig=p4-04-check-molecularity width=1}
For the check question 1. Four steps of a gas.
:::

One step is a short story with one or two people in it. The gas of the pupil has three such stories, and together they must give the bill. How do you add stories?
