---
title: A Thermometer with Two Sides
---

You can read the temperature of a gas from the side, without touching it. You need only two faint lines, one on each side of the lamp, and the question which of them is weaker.

## No level in the middle {#sec:ram-no-level}

In Raman light two photons take part, one that comes and one that goes. Books draw this with two arrows. The first one goes up from the lowest state to a dashed line. The second one goes down from the dashed line, and it ends one step higher than the first one began.

::: figure fig:ram-no-level {fig=p5-07-no-level-in-the-middle width=1}
Nitrogen in violet light and in blue light, with the energies to scale. The dashed lines are not levels of the molecule. They only say how much energy the light and the molecule have together. The next real level of the electrons is far above the picture, and the higher steps of the dance are left out.
:::

What is this dashed line? It is *not* a state. No molecule ever stands there. It is a help for the drawing, and its name is a virtual state. We put it where the arrow of the lamp ends, and that is all.

How can we be so sure? Change the lamp. If the molecule took the photon, it would need a level at 24,712 cm⁻¹ for violet light. For blue light it would need another one at 22,945. For each lamp in the world there would have to be a level that fits. But nitrogen has no level of the electrons at any place in the visible light. That is why it has no colour. And still *every* lamp gives a new line, and always at the same distance.

So the two arrows are one single event. The cloud swings with the field, and it breathes with the dance. No photon is stored in between.

There is a real process with a stop in the middle. A dye takes a photon, stays up for a while and sends out another one. This is fluorescence (Chapter 8), and it behaves in the opposite way: change the lamp, and the colour of the glow *stays*. With two lamps you can tell the two apart.

## Light that gained, light that lost {#sec:ram-gain-and-loss}

The formula of the three notes had two new lines, one slower and one faster. Rasetti's table has only the slower one. Where is the other?

::: definition def:ram-stokes-side (The two sides) {lean="none: two names"}
Light that lost energy stands on the *Stokes side* of the lamp, with a positive shift. Light that gained energy stands on the *anti-Stokes side*, with a negative shift. We say *loss side* and *gain side*.
:::

(The names are older than this chapter's light. They come from George Gabriel Stokes and his work on bodies that glow in ultraviolet light. Their glow has less energy than the light that falls on them. Volume A3 tells this story.)

::: figure fig:ram-gain-loss {fig=p5-07-loss-and-gain width=1}
Left: the molecule begins in the lowest state and ends one step higher. The light has lost this step. Right: the molecule begins one step up and ends in the lowest state. The light has gained the step.
:::

Light can only gain a step from a molecule that already has one. At room temperature nearly no molecule of nitrogen does. The share is
$$ \mathrm{e}^{-hc\tilde\nu/kT} = \mathrm{e}^{-2330/207} = \qty{1.3}{}\cdot10^{-5}. $$
So behind each photon on the gain side there are tens of thousands on the loss side. After two days Rasetti's plate had just enough light for the loss side.

For small steps it is different. The turning steps of a gas are smaller than $kT/hc$, and then both sides are strong. You see this in the next section.

## What the ratio tells {#sec:ram-ratio}

::: proposition prop:ram-two-sides (Two sides, one temperature) {lean="none: the crowd of two levels and the power of a swinging dipole"}
Light of the wavenumber $\tilde\nu_0$ falls on a sample of the temperature $T$. For a step of the size $\tilde\nu$ the two sides have the ratio
$$ \frac{I_\mathrm{gain}}{I_\mathrm{loss}} = \left(\frac{\tilde\nu_0+\tilde\nu}{\tilde\nu_0-\tilde\nu}\right)^4 \mathrm{e}^{-hc\tilde\nu/kT}. $$ {#eq:ram-two-sides}

*Limits:* the sample has one temperature, no light is absorbed on its way, and the machine is equally good for both colours. If a machine counts photons and not energy, the power is 3 and not 4.
:::

There are two factors, and each has a simple reason.

*The crowd.* The step up and the step down belong to the same pair of states, and they are equally easy. So the ratio is the ratio of the crowds, $\mathrm{e}^{-hc\tilde\nu/kT}$. What about molecules with two or three steps? For a round spring they change nothing. A molecule that has $v$ steps loses one with the strength $v$ and takes one more with the strength $v+1$. If you add up all of them, the same factor comes out (@exr:ram-all-the-steps).

*The power.* A dipole that swings twice as fast sends out sixteen times as much energy [@wikipediaramanspectroscopy2026]. The gain side is a little faster than the loss side, so it gets a small bonus. This is also why the sky is blue and not red.

::: figure fig:ram-two-temperatures {fig=p5-07-two-sides-two-temperatures width=1}
Computed lines of an invented substance with steps of 220, 310 and 460 cm⁻¹, for a green lamp of 532 nm. Above at 298 K, below at 600 K. In the hot sample the gain side grows.
:::

::: example ex:ram-two-sides (How strong is the other side?)
A lamp of 488 nm shines on a sample at 298 K. What is the ratio of the two sides for a step of 100 cm⁻¹ and for one of 1388 cm⁻¹?

A guess first. Compare both steps with 207 cm⁻¹, the heat of the room. One is half of it, the other nearly seven times as large.

The sum. The lamp has $10^7/488 = 20{,}492$ cm⁻¹, and $hc/k$ = 1.4388 cm K. For 100 cm⁻¹
$$ \left(\frac{\qty{20592}{}}{\qty{20392}{}}\right)^4 \mathrm{e}^{-\qty{143.88}{}/298} = \qty{1.040}{} \cdot \qty{0.617}{} = \qty{0.64}{}. $$
For 1388 cm⁻¹
$$ \left(\frac{\qty{21880}{}}{\qty{19104}{}}\right)^4 \mathrm{e}^{-1997/298} = \qty{1.72}{} \cdot \qty{0.00123}{} = \qty{0.0021}{}. $$

*Look back.* For the small step the gain side is nearly as strong as the other. For the large one it is 500 times weaker. The bonus from the colour is not small there: 1.72. If you forget it, your temperature is wrong.
:::

Turn @eq:ram-two-sides around, and you have a thermometer:
$$ T = \frac{hc\tilde\nu/k}{4\ln\dfrac{\tilde\nu_0+\tilde\nu}{\tilde\nu_0-\tilde\nu} - \ln\dfrac{I_\mathrm{gain}}{I_\mathrm{loss}}}. $$ {#eq:ram-thermometer}
It needs no second sample for comparison, because one sample gives both lines. It needs no constant of the substance either.

## Which step is the best one? {#sec:ram-which-step}

Not each step makes a good thermometer.

::: figure fig:ram-thermometer {fig=p5-07-thermometer-curve width=1}
The ratio of the two sides against the temperature for three steps, computed for a lamp of 532 nm. A good step has a curve that is steep at the temperature that you want to read, and high enough that light is there.
:::

If the step is much smaller than $kT/hc$, both sides are nearly equal at all temperatures. The curve is flat, and a small mistake in the ratio becomes a large mistake in $T$. If the step is much larger, the curve is steep, but on the gain side there is hardly any light. The best place is between them, at two or three times $kT/hc$.

You can put a number on it. A mistake of 5 percent in the ratio gives a mistake in $T$ of 5 percent times $kT/hc\tilde\nu$. At 298 K this is 10 percent for 100 cm⁻¹, but only 2 percent for 500 cm⁻¹.

What does this thermometer *not* tell? If the lamp heats the sample, you read the temperature of the hot spot. And if one line lies under a glow of the sample, the ratio says nothing. So a careful person takes several steps of the same sample. If they give the same temperature, one may trust it.

::: figure fig:ram-check-warmer {fig=p5-07-check-which-is-warmer width=1}
For the check: computed Raman lines of the same invented substance in three samples.
:::

::: check chk:ram-warmer (Check yourself)
1. Put the three samples of @fig:ram-check-warmer in order, from cold to warm. What did you look at?
2. The loss side of a second sample is twice as strong as that of the first one, and its gain side is twice as strong as well. Which one is warmer?
3. A spectrum has a line at −300 cm⁻¹ and none at +300 cm⁻¹. What do you think?
:::
