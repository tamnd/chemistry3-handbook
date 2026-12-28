---
title: Stirring sets a limit
---

In still water the layer grows for as long as you wait. With a spoon it does not. Why not? And how thick is it then?

## The still layer {#sec:way-still-layer}

Far from the metal the flow mixes everything, and the concentration is $c^*$ everywhere. Close to the metal the water hardly moves, and there the partner has to walk. So the layer grows as before, until it reaches the water that is moving. There the flow brings new partners, and the layer stops.

::: figure fig:way-still-layer {fig=p7-09-still-layer width=1}
Water flows past a metal. Its speed is zero at the metal and grows outward. We replace this smooth change by a simple picture: a still layer with the thickness $\delta$, and mixed water behind it.
:::

This *still layer* is a model. The real speed grows smoothly, and there is no sharp edge. But the model is good at one thing: it turns all the difficult flow into one length. For water that nobody stirs, small currents of warm and cold water make a layer of some tenths of a millimetre. Hard stirring makes it about ten micrometres thin.

## The ceiling {#sec:way-ceiling}

After a short time nothing in the layer changes any more. By the second law the profile is then straight (@sec:way-bend). It goes from $c_\mathrm{s}$ at the metal to $c^*$ at the edge of the layer, so
$$ j = zFD\,\frac{c^* - c_\mathrm{s}}{\delta}. $$ {#eq:way-straight}
The largest current belongs to the emptiest metal, $c_\mathrm{s} = 0$. Less than nothing cannot be there.

::: definition def:way-limiting-current (Limiting current) {lean="none: a definition"}
The **limiting current** is the current of an electrode that uses up each partner as soon as it arrives. For a still layer of the thickness $\delta$ its density is
$$ j_\mathrm{lim} = \frac{zFDc^*}{\delta}. $$ {#eq:way-limit}
:::

There is no voltage in it, no metal and no exchange current. It has only the partner, its way and its number of electrons. Compare it with @eq:way-cottrell: the formula is the same. Before the layer reaches the moving water, $\delta$ grows. After that it stands.

::: figure fig:way-limit-in-the-curve {fig=p7-09-limit-in-the-curve width=1}
The curve of Chapter 7 with a ceiling, for two speeds of a turning disc. The dashed line is the promise without a limit. Computed for an exchange current of 0.01 mA/cm² and $\alpha = 0.5$; the way back is left out.
:::

## Iron and the oxygen that must walk {#sec:way-iron}

A limit is not always a nuisance. A piece of iron in water gives its electrons to oxygen that is dissolved there. There is little of it, and it has to walk.

::: example ex:way-oxygen (The most that iron can lose)
Iron lies in water at 25 °C. The water in contact with air holds 0.258 mmol/L of oxygen [@usgs2011], and oxygen has $D = \qty{2.1e-9}{m^2/s}$ [@wikipediadiffusivity2026]. The still layer is 0.5 mm thick; this is an assumption for water that nobody stirs. Each $\ce{O2}$ takes four electrons, and iron goes into the water as $\ce{Fe^2+}$. How many millimetres can it lose in a year at most?

*The stream.* $Dc^*/\delta = 2.1\times10^{-9}\times0.258/(5\times10^{-4}) = \qty{1.08e-6}{mol/(m^2 s)}$ of oxygen.

*The current.* Times $4F$ this is $\qty{0.418}{A/m^2}$, or 42 µA/cm².

*The iron.* Four electrons are two atoms of iron, so $\qty{2.17e-6}{mol/(m^2 s)}$. One mole of iron has 55.8 g, and one cubic centimetre 7.87 g. So the metal goes back by $1.54\times10^{-11}$ m in each second.

*A year.* It has $3.16\times10^7$ s, and this gives 0.49 mm.
:::

::: figure fig:way-oxygen-to-iron {fig=p7-09-oxygen-to-iron width=1}
The most that iron can lose in a year against the thickness of the still layer, if oxygen dissolved in water is its only partner. The dot is @ex:way-oxygen. Computed.
:::

This is an upper limit and no prediction. A layer of rust makes the way longer. In a drop or a thin film of water the way is shorter, and more can be lost. If the water has other partners for the electrons, such as an acid, the limit does not hold for them. Chapter 12 has the whole story.

## A disc that turns {#sec:way-disc}

"Stirred hard" is no measure. For numbers one needs a flow that is the same each time and everywhere on the metal. A flat round disc that turns gives such a flow. It throws the water that touches it outward, and new water comes up from below along the axis [@wikipediadiscelectrode2026].

::: figure fig:way-spinning-disc {fig=p7-09-spinning-disc width=1}
A disc electrode. Only the round face at the lower end is metal, and the sleeve around it does not conduct. The motor turns the rod. The arrows show the way of the water.
:::

The equation of the flow can be solved for this case. We do not do it here; we take the result.

::: law law:way-rotating-disc (Limiting current of a turning disc) {lean="none: a law from the theory of flow, taken from a source"}
A smooth disc that turns with $\omega$ radians in a second has
$$ j_\mathrm{lim} = \qty{0.620}{}\,zF\,D^{2/3}\,\nu_\mathrm{k}^{-1/6}\,\omega^{1/2}\,c^*. $$ {#eq:way-levich}
Here $\nu_\mathrm{k}$ is the viscosity divided by the density, in m²/s [@wikipedialevich2026]. It holds as long as the water flows smoothly, without eddies.
:::

It is also called the equation of Levich. A turn is $2\pi$ radians, so $n$ turns in a minute are $\omega = 2\pi n/60$. The important part is $\omega^{1/2}$: four times the speed gives only two times the current.

::: example ex:way-disc (From turns to micrometres)
Our partner meets a disc in water at 25 °C with $\nu_\mathrm{k} = \qty{0.89e-6}{m^2/s}$. How large is the limit for 900 turns in a minute, and how thick is the still layer?

*Speed.* $\omega = 2\pi\times15 = 94.2$ rad/s, and its root is 9.71.

*Powers.* $D^{2/3} = 7.88\times10^{-7}$ and $\nu_\mathrm{k}^{-1/6} = 10.2$ in SI units.

*Limit.* $0.620\times96{,}485\times7.88\times10^{-7}\times10.2\times9.71\times1 = \qty{4.67}{A/m^2}$, or 0.467 mA/cm².

*Layer.* $\delta = zFDc^*/j_\mathrm{lim} = 6.75\times10^{-5}/4.67 = 1.45\times10^{-5}$ m. That is 14 µm.

*Others.*

| turns in a minute | limit, mA/cm² | still layer, µm |
| ------ | ------ | ------ |
| 400 | 0.311 | 22 |
| 900 | 0.467 | 14 |
| 1600 | 0.622 | 11 |
| 2500 | 0.778 | 8.7 |
:::

In still water the layer had 14 µm after a tenth of a second. A motor holds it at that moment for as long as it runs. @fig:way-opening-stir-and-jump is explained: after 20 s of rest the layer was 0.21 mm, the disc cut it down to 14 µm, and the current grew by a factor of about 14.

::: figure fig:way-spin-the-disc {fig=p7-09-spin-the-disc width=1 interactive=p7-spin-the-disc}
The still layer and the limit of the current for one speed. In the moving picture you change the speed of the disc. Its second slider makes the crossing slow; you will want it in @sec:way-two-in-a-row.
:::

Does a real disc do this? In 2026 a group in Hungary, Estonia and Switzerland published open data of a gold disc in weakly alkaline water [@hideg2026]. At a high enough potential $\ce{OH-}$ gives its electrons and becomes oxygen:
$$ \ce{4OH- -> O2 + 2H2O + 4e-}. $$ {#eq:way-hydroxide}
At pH 10 there is only about 0.1 mmol/L of $\ce{OH-}$, so the metal is soon hungry.

::: figure fig:way-root-of-the-speed {fig=p7-09-root-of-the-speed width=1}
The limiting current of a gold disc against the root of its speed, for three values of pH. Dots: read by us from the open data at the flattest place of each curve. Lines: through zero and the mean of the dots. Data: Hideg and others, 2026, CC BY 4.0 [@hideg2026]; we took means and divided by the area of the disc.
:::

The dots lie on lines through zero, within 8 percent for these three. Between the lowest and the highest line the concentration grows by a factor of 6.4, and so does the current: 6.5. The metal does not matter either. On platinum, in the same water, the ceiling is within 6 percent of that on gold, although platinum reaches it more than a tenth of a volt earlier.

## Two waits in a row {#sec:way-two-in-a-row}

Below the ceiling both things count, the way and the crossing. They follow each other, as two doors in one corridor.

::: derivation der:way-two-waits (Two waits add up)
*The crossing.* Far from rest the way back does not count. The current is proportional to the concentration at the metal. Call it $j_\mathrm{k}$ when this concentration is the full one: $j = j_\mathrm{k}\,c_\mathrm{s}/c^*$.

*The way.* From @eq:way-straight and @eq:way-limit, $j = j_\mathrm{lim}(1 - c_\mathrm{s}/c^*)$.

*Both at once.* What arrives also crosses, so the two are equal. From the first, $c_\mathrm{s}/c^* = j/j_\mathrm{k}$. Put it into the second and divide by $j\,j_\mathrm{lim}$:
$$ \frac1j = \frac{1}{j_\mathrm{k}} + \frac{1}{j_\mathrm{lim}}. $$ {#eq:way-two-waits}
:::

One over a current is a kind of waiting time for each charge, and waiting times in a row add up. Volume P4 found the same rule for two molecules that must first meet and then react (@law:cro-way-and-act).

Only the second wait depends on the speed. So plot $1/j$ against $1/\sqrt\omega$. The way gives the slope. What is left at the end of the line, for an endlessly fast disc, is the crossing.

::: figure fig:way-two-parts-two-lines {fig=p7-09-two-parts-two-lines width=1}
One over the current density of the gold disc at pH 10.1, for seven speeds. Filled dots, lower line: on the ceiling. Filled squares, upper line: 0.10 V below that potential, where the current has not reached the ceiling. Both lines have about the same slope, but the upper one does not end at zero. Data: Hideg and others, 2026, CC BY 4.0 [@hideg2026]; means and reciprocals are ours.
:::

For the upper line the wait that remains is about 1.0 cm²/mA, so $j_\mathrm{k}$ is about 1 mA/cm². The lower line ends a little below zero, at −0.3, because the measured ceiling grows slightly faster than the root. The squares bend a little away from their line. So the model of two waits is good here, but not perfect. The authors themselves use a richer one.

Now you can say what a spoon does. It makes $j_\mathrm{lim}$ larger and leaves $j_\mathrm{k}$ as it is. If stirring changes a current, the way was slow. If it changes nothing, the crossing was slow.

## A disc too small to notice {#sec:way-tiny}

There is a second way to a thin layer, without a motor. Make the metal tiny.

::: figure fig:way-flat-and-round {fig=p7-09-flat-and-round width=1}
Left: partners come to a wide plate from one direction. Right: partners come to a tiny disc from all sides of a half ball. The farther out you look, the more partners there are, so the current stops falling.
:::

A wide plate empties the liquid in front of it, farther and farther. A tiny disc collects from a half ball, and there is always enough at the next shell.

::: derivation der:way-sphere (The steady stream to a ball)
*Shells.* Take a small ball with the radius $r_0$ that eats all partners. In a steady state the same amount $S$ passes each shell in a second, whatever its radius $r$:
$$ S = 4\pi r^2\,D\,\frac{\mathrm{d}c}{\mathrm{d}r}. $$

*Solve.* $\mathrm{d}c/\mathrm{d}r = S/(4\pi Dr^2)$, so $c = c^* - S/(4\pi Dr)$.

*At the ball.* $c = 0$ at $r_0$ gives $S = 4\pi Dr_0c^*$. For one square metre of the ball that is $Dc^*/r_0$.

*The layer.* Compare with @eq:way-limit: the thickness is $\delta = r_0$.
:::

::: lean der:way-sphere
**A computer checked this.** Lean checked that the same stream through each shell, the concentration zero at the ball and $c^*$ far away leave room for one answer only: $S = 4\pi Dr_0c^*$ and $c = c^*(1 - r_0/r)$. This answer has all these properties. Lean also checked the algebra of @der:way-two-waits, in both directions. The law of Fick, the steady state and the two straight lines of the two waits went in as they are.
:::

At the beginning the layer is thin, the ball looks flat, and Cottrell's law holds. Later the steady part remains. For a ball the two parts simply add up (@exr:way-ball-in-time):
$$ j = zFDc^*\Bigl(\frac{1}{\sqrt{\pi Dt}} + \frac{1}{r_0}\Bigr). $$ {#eq:way-sphere}
A flat disc with the radius $r$ in an insulating wall is similar. Its steady current is $I = 4zFDc^*r$ [@wikipediaultramicro2026].

::: example ex:way-small-disc (Five micrometres)
A disc has a radius of 5 µm. Which steady current has it with our partner? How long does it take to reach it? What does stirring do?

*Current.* $I = 4\times96{,}485\times7\times10^{-10}\times1\times5\times10^{-6} = 1.35\times10^{-9}$ A, or 1.35 nA.

*Density.* The area is $7.85\times10^{-7}$ cm², so $j$ = 1.7 mA/cm². A large plate has this only in the first hundredth of a second.

*Time.* About $r^2/D = 0.036$ s.

*Stirring.* $\delta = zFDc^*/j = \pi r/4 = 3.9$ µm. This is thinner than the still layer of a disc at 2500 turns. The moving water does not come near enough to matter.
:::

::: figure fig:way-small-disc-stands-still {fig=p7-09-small-disc-stands-still width=1}
Current density after a step, on two axes with powers of ten. The large disc, 0.5 mm in radius, follows the root of the time (dashed) for about a second, and then its edge helps. The tiny one, 5 µm, soon keeps its current. Computed with the two parts of @eq:way-sphere, where $\pi r/4$ stands in place of $r_0$.
:::

Tiny discs have a second gift. A current of a nanoampere loses almost no voltage in the liquid. Volumes P12 and A7 use them as tools.

## What a lack costs in volts {#sec:way-lack}

We said that no voltage helps against the ceiling. The other way round: how much voltage does a current lose because the partner is rare at the metal? Take a metal in a solution of its own ions, with a crossing so quick that it costs nothing.

::: derivation der:way-voltage-of-a-lack (The voltage of a lack) {lean="none: the law of Nernst with the concentration at the metal"}
*At the metal.* The crossing is at balance with the concentration that is there, $c_\mathrm{s}$. So the potential of the metal differs from the one at rest by the [[nernst-equation>|Nernst equation]]:
$$ \eta = \frac{RT}{zF}\ln\frac{c_\mathrm{s}}{c^*}. $$

*The profile.* When ions are deposited, @eq:way-straight gives $c_\mathrm{s}/c^* = 1 - |j|/j_\mathrm{lim}$.

*Together.*
$$ \eta = \frac{RT}{zF}\ln\Bigl(1 - \frac{|j|}{j_\mathrm{lim}}\Bigr). $$ {#eq:way-lack}
It is negative, as it should be for a reduction. Concentrations stand in place of activities.
:::

::: example ex:way-lack-in-volts (Half, nine tenths, ninety-nine hundredths)
How many millivolts are lost at 50, 90 and 99 percent of the limit, for $z = 1$ and 25 °C?

*Compute.* $25.7\times\ln0.5 = -17.8$ mV. $25.7\times\ln0.1 = -59.2$ mV. $25.7\times\ln0.01 = -118$ mV.

*Look.* The first half of the limit costs 18 mV. The last hundredth has no price that you can pay: at 100 percent the logarithm has no end.
:::

::: figure fig:way-lack-in-volts {fig=p7-09-lack-in-volts width=1}
The voltage that a lack of the partner costs, against the part of the limiting current. Computed for one electron at 25 °C.
:::

::: check chk:stirring-sets-a-limit
1. A limiting current is 0.30 mA/cm² at 500 turns in a minute. What is it at 2000 turns?
2. You raise the voltage of a disc by 0.1 V, and the current does not change. You stir faster, and it grows. Which part was slow?
3. In @eq:way-two-waits let $j_\mathrm{k}$ be a hundred times $j_\mathrm{lim}$. What is $j$, about? And the other way round?
4. Why does a limiting current not depend on the metal?
:::
