---
title: Thirty Bands of Iodine
---

Now we open the real spectrum. It has more bands than fingers, and none of them has a number written on it. Which one is which?

## A cell, a lamp and a table {#sec:fcp-the-spectrum}

::: experiment xp:fcp-iodine-in-a-cell (Iodine in a closed cell)
In 2004 a group in England published how strongly iodine vapour takes light, for each wavelength from the ultraviolet to the red. The vapour was in a closed cell at 295 K, mixed with air, and the instrument could tell two lines apart that are 4 cm⁻¹ away from each other [@saizlopez2004]. The numbers are open, in an atlas in Mainz [@kellerrudek2013]. The strongest place is at 533.0 nm. There one molecule is a target of 4.24 × 10⁻¹⁸ cm² for the light, with an uncertainty of 0.50 × 10⁻¹⁸ cm².
:::

@fig:fcp-iodine is drawn from this table. To the right the energy grows, as in all pictures of this volume that explain a law. On the left the light is yellow and orange, and the bands stand far apart. To the right they come closer. The last one that we can tell from its neighbours is at 507.9 nm.

::: figure fig:fcp-iodine {fig=p5-08-iodine-measured width=1}
Iodine vapour at 295 K, from 580 to 500 nm. Measured [@saizlopez2004]. The numbers are $v'$, the shaking steps of the upper state, for the row that begins in the lowest state.
:::

Where do the numbers come from? The first band on the red side is *not* the band with $v' = 0$. We saw why: the weight of $v' = 0$ is a few parts in a thousand million. The first bands of the row are missing, and nobody can count from the beginning.

So the numbers have a history of their own. One way uses light that comes from hot vapour, another one two kinds of the same atom with different masses. Today one has constants that describe *all* measured levels of the upper state [@huberherzberg2026]. From them a program computes where each band must begin. The measured maximum next to this place gets the number. This works well: the tops stand within 7 cm⁻¹ of the computed places, and the bands are more than 30 cm⁻¹ apart.

::: example ex:fcp-how-far-is-iodine (Is the strongest band where we expect it?)
The bond of iodine grows from 266.6 to 302.5 pm, by 35.8 pm. The cloud of the lowest state has $\sigma = 3.53$ pm. *Which band should be the strongest?* Take the two valleys as equal springs:
$$ \bar v = \left(\frac{\qty{35.8}{}}{2 \cdot \qty{3.53}{}}\right)^2 = \qty{5.07}{}^2 \approx 26. $$

*Look back.* The upper valley is not an equal spring. It is softer, and its walls are not alike. The full computation with both curves has its largest weight, 0.032, at $v' = 30$. The rough formula is close to it. And no weight is larger than about 3 percent: one jump is shared by more than thirty bands.
:::

## The bands between the bands {#sec:fcp-hot-bands}

Look at @fig:fcp-iodine near 560 nm. Between the tall bands stand smaller ones. They are not weak members of the row. They have a row of their own.

Iodine has a soft bond, and its first step is only 213 cm⁻¹. At room temperature many molecules have it already before the light comes. These molecules jump too. They start one step higher, so they need *less* light energy to reach the same upper level. Each of them makes a *hot band*.

::: example ex:fcp-hot-row (Two rows, one step apart)
*First, the distance.* The band to $v' = 20$ from the lowest state has its top at 559.0 nm, which is 17,889 cm⁻¹. The band to the same $v' = 20$ from the state $v'' = 1$ is at 565.8 nm, 17,674 cm⁻¹. The difference is 215 cm⁻¹. For eleven such pairs the mean is 214 cm⁻¹, and the table has 213.3 for the first step of the lower valley.

*Second, the strength.* How many molecules have one step at 295 K? Heat gives $k_\mathrm{B}T/hc = \qty{205}{cm^{-1}}$. So
$$ \frac{N_1}{N_0} = \mathrm{e}^{-\qty{213.3}{}/\qty{205.0}{}} = \qty{0.353}{}. $$

*Look back.* For each hundred molecules in the lowest state there are 35 with one step, and 12 with two. That is a large hot crowd. The difference of two bands with the same end tells the step at the *start*. The difference of two bands with the same start tells the step at the *end*. So one spectrum measures both valleys.
:::

::: figure fig:fcp-two-rows {fig=p5-08-two-rows width=1}
The bands near 560 nm, sorted. Above, the row from $v'' = 0$. Below, the row from $v'' = 1$. The curve is measured.
:::

Is it sure that these are hot bands? There is a test. Cool the vapour, and the second row must fade, and the first must not. @fig:fcp-cold-warm shows the computed spectrum for two temperatures. The same test tells hot bands from others in every spectrum.

::: figure fig:fcp-cold-warm {fig=p5-08-cold-and-warm-iodine width=1}
The same part of the spectrum, computed for 200 K and for 400 K. For each molecule in the lowest state there are 0.22 with one step at 200 K, and 0.46 at 400 K.
:::

## Why a band has an edge {#sec:fcp-edge}

One more thing in @fig:fcp-iodine has a reason. Each band is steep on the side of high energy and has a long foot on the other side. It looks like a wave that breaks.

The molecule turns, and each band is thousands of lines close together. Chapter 5 found how the lines run when the bond gets longer in the jump. The step of the turning gets smaller in the upper state, because a longer stick turns with less energy. The first lines go up a little and turn back at once. All others go down, and the more the molecule turns, the further down they are. So the lines pile up at one side, and there the band has an *edge* (@fig:fcp-edge).

::: figure fig:fcp-edge {fig=p5-08-edge-of-a-band width=1}
The lines of the band to $v' = 30$. Upwards: the turning number $J$. Each dot is one line, computed, and below is their sum. The lines run back to the red, and at the edge they pile up.
:::

For $v' = 30$ the turning constant belongs to a bond of 341 pm, and in the lower state to one of 267 pm. This is a large change, so the foot is long. The most common molecules at 295 K have $J$ near 52, and their lines stand 40 cm⁻¹ below the edge. Beyond $v' = 45$ the bands themselves are not more than 40 cm⁻¹ apart. There the foot of each band lies under the next one.

::: check chk:fcp-hot-row
@fig:fcp-check-hot has six bands from the real spectrum. The first row begins in $v'' = 0$.

1. Which three bands belong to the hot row?
2. Which band has the same upper level as the one at 17,979 cm⁻¹?
3. The vapour is cooled to 200 K. By what factor do the hot bands get weaker, compared with the others?
:::

::: figure fig:fcp-check-hot {fig=p5-08-check-hot-row width=0.95}
For the question. The places are measured, and the heights are those of the maxima.
:::
