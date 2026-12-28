---
title: One Force, Two Parts
---

## Two reasons to come back {#sec:mtc-two-reasons}

An H⁺ stands outside. Why should it want to come in? It has two reasons, and they are of different kinds.

*The crowd.* Outside there are more H⁺ in each litre than inside. This is a difference of pH.

*The charge.* H⁺ is positive. The chain has carried positive charge out, so the inside is negative. This is a voltage.

The two seem hard to add. One is a number without a unit, the other one is in volts. How do you add a crowd and a voltage? You do it as with two bills in different currencies. You ask what each one is *worth*.

:::: remark rem:mtc-electrochemical (A look back at P7)
A charged particle has a chemical part and an electric part, and what counts is their sum. For H⁺ in a place with the potential $\varphi$ it is $\tilde\mu = \mu + F\varphi$ (@def:sit-electrochemical-potential). If a wall has a passage, H⁺ goes to the side with the lower $\tilde\mu$. That is all you need of P7 today.
::::

::: definition def:mtc-proton-motive-force (Proton motive force) {lean="none: a definition, with nothing to prove"}
The **proton motive force** $\Delta p$ is the difference of the electrochemical potential of H⁺ between the two sides of a wall, divided by the Faraday constant:
$$ \Delta p = \frac{\tilde\mu_\text{outside} - \tilde\mu_\text{inside}}{F} . $$
It is a voltage. It is positive when H⁺ is pushed *in*. One mole of H⁺ that comes in can do work up to $F\Delta p$.
:::

## Put it on one axis {#sec:mtc-one-axis}

::: derivation der:mtc-energy-of-a-proton (Crowd and voltage in one number) {lean="none: algebra with the electrochemical potential of P7"}
The chemical part of an ion in water is $\mu = \mu^{\circ} + RT \ln [\ce{H+}]$. The pH is a logarithm with base ten, so $\ln [\ce{H+}] = -2.303\,\mathrm{pH}$. Hence

$$ \tilde\mu = \mu^{\circ} - \qty{2.303}{}\,RT\,\mathrm{pH} + F\varphi . $$

Subtract the inside from the outside. The $\mu^{\circ}$ is the same in both waters and goes out:

$$ \tilde\mu_\text{outside} - \tilde\mu_\text{inside} = F(\varphi_\text{outside} - \varphi_\text{inside}) + \qty{2.303}{}\,RT\,(\mathrm{pH}_\text{inside} - \mathrm{pH}_\text{outside}) . $$

Divide by $F$. Write $|\Delta\psi|$ for the voltage, with the inside negative, and $\Delta\mathrm{pH}$ for the pH inside minus the pH outside.
:::

What comes out is the sentence of this chapter:

$$ \Delta p = |\Delta\psi| + \frac{\qty{2.303}{}\,RT}{F}\,\Delta\mathrm{pH} . $$ {#eq:mtc-size}

The factor in front of the pH is the exchange rate. At 37 °C it is 61.5 mV, and at 25 °C it is 59.2 mV. *One unit of pH is worth about 60 mV.* If you keep one number from this page, keep this one.

::: example ex:mtc-size (How hard do the protons push?)
A mitochondrion at work has 150 mV across its inner wall, with the inside negative. The pH is 7.3 outside and 7.8 inside. How large is the force, and what is a mole of H⁺ worth? Take 37 °C.

*Estimate.* Half a unit of pH is worth about 30 mV. So the answer should be near 180 mV.

*Solution.* $\Delta p = 150 + 61.5 \times 0.5 = 181$ mV. In energy it is

$$ F\Delta p = \qty{96.485}{} \times \qty{0.1808}{} = \qty{17.4}{}\ \text{kJ/mol} . $$

*Check.* Do it a second way, without volts. The crowd is $10^{0.5} = 3.16$ times larger outside, and $RT\ln 3.16 = 2.579 \times 1.151 = 2.97$ kJ/mol. The charge is worth $96.485 \times 0.150 = 14.47$ kJ/mol. The sum is 17.4 kJ/mol.
:::

There it is, the 17.4 that you had to take on trust in Chapter 10. The 150 mV and the half unit are round values that we chose, and they are not one measurement. They lie in the right place. A general article gives 170 mV for the voltage by itself, and it computes with a force of 173.5 mV for an animal [@wikipediachemiosmosis2026].

::: figure fig:mtc-one-force {fig=b2-11-one-force-two-parts width=1 interactive=mix-the-two-parts}
Two parts on one axis, for a mitochondrion, for the acid bath and for a leaf in the light. The numbers for the leaf are a model. On the site you move the voltage and the two pH values yourself, and the worth of a mole of H⁺ follows.
:::

Look at the three bars of @fig:mtc-one-force. In a mitochondrion most of the push is *voltage*. In the acid bath it was all pH. In a leaf in the light it is mostly pH, because other ions move and take away the voltage [@wikipediachemiosmosis2026]. The wheel in the wall does not ask. It gets the sum.

In a real cell you can even see the two parts trade. A group compared two lines of mouse cells. In one of them the voltage was *higher*, and the difference of pH was *smaller*. The sum was the same in both [@tyrakis2017].

::: example ex:mtc-acid-bath (The acid bath in numbers)
The sacs had pH 4 inside, and the water outside had pH 8. We take 25 °C and no voltage. What is a mole of H⁺ worth?

*Solution.* Four units of pH at 59.2 mV are 237 mV. That is $96.485 \times 0.2366 = 22.8$ kJ/mol.

*Check.* The crowd is $10^4$ times larger inside, and $RT \ln 10^4 = 2.479 \times 9.21 = 22.8$ kJ/mol.

*Look at it.* This is *more* than in a mitochondrion at work. The bath was no weak imitation. It pushed harder than the real thing.
:::

Did you notice that the sides have changed? In the bath the acid was *inside* the sac, and H⁺ went out. In a leaf it is the same. A wheel turns the way the push goes, and it is built into the wall with its head on the side where H⁺ arrives.

## Fifty thousand are enough {#sec:mtc-few-make-much}

How many H⁺ must a chain pump to make such a voltage? Write down a guess. Then let us count.

::: example ex:mtc-few-protons (How many protons make the voltage?)
A small mitochondrion has an inner wall of 5 µm² around 0.5 µm³ of water. A wall of lipids takes about 1 µC for each square centimetre and each volt [@bionumberscharge2026]. How many charges make 160 mV? And how many free H⁺ are inside at pH 7.8?

*Solution.* 5 µm² are $5 \times 10^{-8}$ cm². The charge is $10^{-6} \times 5 \times 10^{-8} \times 0.16 = 8.0 \times 10^{-15}$ C. One H⁺ has $1.60 \times 10^{-19}$ C, so it is $5 \times 10^{4}$ charges.

At pH 7.8 there are $1.6 \times 10^{-8}$ mol of free H⁺ in a litre. In $0.5 \times 10^{-15}$ L they are $7.9 \times 10^{-24}$ mol, and that is about 5 ions.

*Check.* The units: µC/cm²·V times cm² times V is µC. And five ions in a mitochondrion? At pH 7 a whole µm³ of water has 60. At pH 7.8 the crowd is a sixth of that, and the room is half as large. That leaves five.
:::

::: figure fig:mtc-few-make-much {fig=b2-11-few-make-much width=1}
A small sac and its charges. Fifty thousand H⁺ more on one side make the full voltage. In the water inside only five are free at this moment.
:::

Five free H⁺! Then where do the 50,000 come from? From the *buffers* and from water itself. Nearly each H⁺ of the inside sits on some phosphate, some acid group or some protein. When one free H⁺ is pumped, another one lets go. "Free H⁺" is a snapshot, and the stock behind it is large.

Now you can see why the voltage does most of the work in a mitochondrion. A voltage needs only a few charges. To move the pH, the chain has to move all the H⁺ that the buffers give back. *Volts are cheap, and pH is expensive.* Only when other ions run along and take away the voltage does a large difference of pH build up.

## A field that air could not stand {#sec:mtc-field}

::: example ex:mtc-field (How strong is it in there?)
160 mV sounds like nothing. A small battery has ten times as much. But how thick is the wall?

*Solution.* About 5 nm. The field is voltage divided by distance:
$$ \frac{\qty{0.160}{}\ \mathrm{V}}{5 \times 10^{-9}\ \mathrm{m}} = \qty{3.2}{} \times 10^{7}\ \mathrm{V/m} . $$

*Check.* That is 32 million volts for a metre. Air breaks down at about 3 million volts for a metre, and then a spark jumps [@wikipediadielectric2026]. The wall in you stands ten times as much.
:::

::: figure fig:mtc-field {fig=b2-11-field-in-a-thin-wall width=1}
The voltage of a wall of 5 nm, beside the voltage that air can stand over the same distance.
:::

The oil of the wall holds. But a protein in such a field feels it. A charge in the middle of the wall is pushed with a force that no charge in a glass of water will ever know. Keep that in mind for the next section, where a machine has charges *in the middle*.

## One is not enough {#sec:mtc-one-not-enough}

One mole of H⁺ is worth 17.4 kJ, and a mole of ATP costs about 50 kJ. So one H⁺ cannot make one ATP. Two cannot do it either, for 34.8 is too little. Three just can, with 52.

Here a chemist gets stuck. Three H⁺ would have to come at the same moment and push one ATP out *together*. How often do three particles meet at one place at one time? You need a machine that takes them one by one and *saves up*. A person who winds up a clock does that. What is the spring here?

::: check chk:mtc-force
@fig:mtc-check-force has three invented cells with their voltage and their two pH values, at 37 °C.

1. In which cell is the force the largest?
2. Which cell gets the largest part of its force from the pH?
3. In one of them the pH works *against* the voltage. Which one, and which way would an H⁺ go there?
:::

::: figure fig:mtc-check-force {fig=b2-11-check-force width=1}
For @chk:mtc-force. The voltage is given with the inside negative.
:::
