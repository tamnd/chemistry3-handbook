---
title: Problems
---

You need $F/RT = 38.9$ for each volt and $RT/F = \qty{25.7}{mV}$ at 25 °C, $F = \qty{96485}{C/mol}$ and $RT = \qty{2.48}{kJ/mol}$. Where no temperature stands, take 25 °C, and where no $\alpha$ stands, take 0.5. All solutions here are solutions on paper.

## Short ones {#sec:btv-short-ones}

::: exercise exr:btv-sixty-millivolts {level=1 kind=computation}
An electrode has $j_0 = \qty{0.50}{mA/cm^2}$. Compute the current density at $\eta = +60$ mV and at −60 mV with the whole equation. How large is the way back, in percent of the way out? Would the Tafel form be good enough?
:::

::: exercise exr:btv-warm-slope {level=1 kind=computation}
How large is the Tafel slope for one electron at 0 °C and at 60 °C? A friend has measured 118 mV at 60 °C and says "so $\alpha$ is 0.5". What is it?
:::

::: exercise exr:btv-resistance-from-exchange {level=1 kind=computation}
An electrode of 2.0 cm² has $j_0 = \qty{0.20}{mA/cm^2}$. How large is its charge transfer resistance in ohm cm², and how large is the resistance that a meter would find, in ohm? Which current runs at $\eta = \qty{5}{mV}$?
:::

::: exercise exr:btv-volts-for-a-current {level=1 kind=computation}
You want 5.0 mA/cm² of hydrogen from an electrode with $j_0 = \qty{2.0}{\micro A/cm^2}$. Which overpotential do you need, with its sign? Which one do you need if $\alpha$ is 0.40?
:::

## Two ideas in each {#sec:btv-two-ideas}

::: exercise exr:btv-two-numbers-from-four-points {level=2 kind=data}
Invented readings of a reduction at 25 °C, with a small scatter:

| $\lvert j\rvert$, mA/cm² | 0.050 | 0.20 | 0.80 | 3.2 |
| --- | --- | --- | --- | --- |
| $\lvert\eta\rvert$, mV | 142 | 225 | 311 | 395 |

Draw them on an axis with powers of ten. Find $b$, $\alpha$ and $j_0$. Is the way back small enough at the first point? How many digits of your $j_0$ do you believe, if each reading can be wrong by 2 mV?
:::

::: exercise exr:btv-way-back-five {level=2 kind=derivation}
Show that the way back divided by the way out is $\mathrm{e}^{-F|\eta|/RT}$, for each $\alpha$. At which overpotential is it 5 percent, at 25 °C and at 60 °C? Give the reason in words why $\alpha$ drops out. Look at @fig:btv-tilt-the-hill for it.
:::

::: exercise exr:btv-which-part-is-slow {level=2 kind=computation}
**Which part is slow?** A cell has two electrodes of the same area. One has $j_0 = \qty{10}{mA/cm^2}$ and the other $\qty{0.0010}{mA/cm^2}$. A current of 1.0 mA/cm² goes through both. How large are the two overpotentials? You may make *one* of the electrodes rough, with ten times the true surface. How many millivolts do you save if you take the right one, and how many if you take the wrong one?
:::

::: exercise exr:btv-where-are-the-volts {level=2 kind=computation}
**Where are the volts?** @fig:btv-volts-in-a-row shows a cell with 1.10 V at rest. A current runs, and the slow electrode takes 0.35 V, the liquid 0.10 V. The other electrode is so fast that you may leave it out. (a) What does the meter show? (b) You halve the current. What do the slow electrode and the liquid take now, and what does the meter show? (c) Which of the two gave back more of its volts, and which gave back the larger *part*?
:::

::: figure fig:btv-volts-in-a-row {fig=p7-07-volts-in-a-row width=1}
For @exr:btv-where-are-the-volts. The voltage at rest and what remains of it, at the full current. The numbers are invented.
:::

::: exercise exr:btv-hill-to-curve {level=2 kind=computation views=true}
An electrode has a hill of 60 kJ/mol at rest and $\alpha = 0.70$. (a) Compute both heights at $\eta = +0.20$ V and draw the hill at rest and after the push, to scale. (b) Compute the two currents in multiples of $j_0$ and draw them as two arrows. (c) Sketch $j$ against $\eta$ from −0.1 to +0.1 V. On which side is the curve steeper? (d) Say in one sentence, for somebody who knows no formula, where the top of this hill stands.
:::

::: exercise exr:btv-dirty-lead {level=2 kind=context}
This is a problem for paper, because nobody opens a lead battery. A maker of batteries finds that some plates lose their charge ten times as fast as others. The lead of the bad plates has traces of another metal on its surface. (a) Take $\eta = \qty{-0.356}{V}$ for hydrogen on the plate, and take the values of the table in @sec:btv-ladder for lead and nickel. Which part of the surface must be nickel, so that the current of hydrogen is ten times as large? (b) Why does such a small spot matter for the whole plate? (c) Which metals of the table would be harmless as a trace?
:::

::: exercise exr:btv-heat-or-volts {level=2 kind=estimation}
A step has a hill of 90 kJ/mol. You want it a thousand times as fast. How hot must you make it? How large an overpotential does it need at 25 °C? Name one thing that the heat does and the voltage does not, and one the other way round.
:::

## Longer ones {#sec:btv-longer-ones}

::: exercise exr:btv-exchange-and-concentration {level=3 kind=derivation}
Up to now $j_0$ was a number that somebody gave you. Now let it depend on the concentrations. Write the two currents at the potential $E$, measured from the standard potential $E^\circ$, as
$$ j_\text{ox} = Fk\,c_\text{red}\,\mathrm{e}^{(1-\alpha)f(E-E^\circ)}, \qquad j_\text{red} = -Fk\,c_\text{ox}\,\mathrm{e}^{-\alpha f(E-E^\circ)}, \qquad f = \frac{F}{RT}. $$
(a) At which $E$ is the sum zero? What law did you just derive? (b) Show that $j_0 = Fk\,c_\text{ox}^{1-\alpha}c_\text{red}^{\alpha}$. (c) You make $c_\text{ox}$ ten times smaller and leave $c_\text{red}$. What happens to $E_\mathrm{eq}$ and to $j_0$ for $\alpha = 0.5$? (d) How can you measure $\alpha$ without a Tafel line?
:::

::: exercise exr:btv-rectifier {level=3 kind=computation}
An electrode has $\alpha = 0.30$. (a) Compute $j/j_0$ at +100 and at −100 mV. By which factor do the two sizes differ? (b) Now shake the electrode between +10 and −10 mV, half of the time at each. Compute the mean of $j/j_0$. Which way does the net current go, although the mean voltage is zero? (c) Do the same with $\alpha = 0.50$. (d) How does the mean current grow when you double the 10 mV? Use @fig:btv-turn-the-exchange for a guess first.
:::

::: exercise exr:btv-forty-millivolts {level=3 kind=data}
Hydrogen comes off a metal in acid at 25 °C. The slope of the Tafel line is 40 mV up to $|\eta| = \qty{80}{mV}$, and 119 mV beyond 200 mV. (a) Which apparent $\alpha$ do the two slopes have? (b) Which rows of @fig:btv-two-slopes-two-stories does the first slope exclude? (c) Find one story that has both slopes in it, and say what changes on the metal between 80 and 200 mV. (d) A colleague finds the same 119 mV on lead and says "the same mechanism". What do you ask him to measure?
:::

::: exercise exr:btv-hidden-resistance {level=3 kind=data views=true}
Invented readings of an oxidation at 25 °C:

| $j$, mA/cm² | 0.10 | 0.30 | 1.0 | 3.0 | 10 | 30 |
| --- | --- | --- | --- | --- | --- | --- |
| $\eta$, mV | 237 | 295 | 363 | 435 | 553 | 770 |

(a) Take the last two points and compute a Tafel slope and $1-\alpha$ from it. (b) Draw all points, once against $j$ and once against $\lg j$. Which end is spoiled? (c) Find the resistance and the true slope from the points at 0.10, 1.0 and 10 mA/cm². (d) Correct all readings. Compute $j_0$ and $1-\alpha$. (e) Is this resistance one of the surface or one of the liquid? What could you change in the experiment to decide it?
:::
