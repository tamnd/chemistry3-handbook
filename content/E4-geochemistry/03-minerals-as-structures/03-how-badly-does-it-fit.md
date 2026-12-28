---
title: How Badly Does It Fit?
---

Sitting on a chair that is a little too narrow is unpleasant. Sitting on one of half the width is impossible. Between the two there is no line, but each centimetre costs more than the one before it. Can we say how much a misfit costs an ion, in kilojoules?

## A stiff seat {#sec:gst-stiff-seat}

Put a guest that is too large into a seat. It pushes the oxygens outward. They push their neighbours, and these push theirs. The whole crystal around the guest is strained a little, as a mattress is around a stone. A guest that is too small strains it as well, because the oxygens are now pulled closer together than their places in the frame.

::: figure fig:gst-stiff-seat {fig=e4-03-a-stiff-seat width=1}
Three guests in the same seat, as a model with circles. Too small: the neighbours are pulled inward. The right size: nobody moves. Too large: they are pushed outward. The arrows are drawn ten times longer than the shifts in a crystal.
:::

How much energy this needs depends on three things: on the misfit, on the size of the seat, and on how stiff the crystal is. For stiffness we have a number, Young's modulus $E$ (@def:tou-young-modulus). It says which pressure stretches a body by which part of its length. Rubber has a small one, and olivine a large one, about 150 GPa.

::: derivation der:gst-fit (What a misfit costs) {lean="none: a model of the seat as a ball in an elastic body, which is a choice and not a theorem"}
1. *The seat is a ball.* Let the crystal be an elastic body, the same in all directions, with a hole of the radius $r_0$. A guest with this radius strains nothing.
2. *Open it a little.* We widen the hole step by step up to the radius $r$ of the guest. When it has the radius $x$, the body presses back. This pressure grows with the stretch $(x - r_0)/x$ and with the stiffness $E$. The factor in front of $E(x-r_0)/x$ depends on how much thinner the body gets when it is stretched. For many minerals it is near 1, and we take 1.
3. *Work of one step.* Pressure times area times way: $E\,\frac{x-r_0}{x}\cdot 4\pi x^2\,\mathrm{d}x = 4\pi E\,x(x-r_0)\,\mathrm{d}x$.
4. *All steps together,* from $r_0$ to $r$:
$$ W = 4\pi E\left[\frac{r_0}{2}(r-r_0)^2 + \frac{1}{3}(r-r_0)^3\right]. $$ {#eq:gst-strain-energy}
5. *From energy to share.* A place that costs the energy $W$ is taken less often, by the factor $\mathrm{e}^{-W N_\mathrm{A}/RT}$ (@eq:why-boltzmann).

*What went in:* a seat that is round and elastic, a guest that brings the right charge, and nothing about its electrons.
:::

For a small misfit the second term in the bracket is small, and the cost grows with the *square* of the misfit. Twice the misfit costs four times the energy, on both sides of $r_0$. With the exponential the result is

$$ \frac{\text{share of the guest that enters}}{\text{share of a guest that fits}} = \exp\left\{-\frac{4\pi E N_\mathrm{A}}{RT}\left[\frac{r_0}{2}(r-r_0)^2+\frac{1}{3}(r-r_0)^3\right]\right\}. $$ {#eq:gst-fit}

"Share that enters" means this. The melt offers the crystal a hundred ions of the guest and a hundred ions that fit, and we count how many of each are found in the crystal when both are in balance.

## A curve with a top {#sec:gst-curve}

Now choose numbers. For the seat of magnesium we take $r_0 = \qty{72}{pm}$, the radius of magnesium itself. For the stiffness we take $\qty{150}{GPa}$ and for the temperature 1300 °C, which is $\qty{1573}{K}$. These are our choices, near to what is true of olivine in a melt.

::: example ex:gst-model-curve (Iron and calcium in the model)
*Iron,* $r = \qty{78}{pm}$. The misfit is 6 pm, and the bracket is
$$ \tfrac{72}{2}\times 6^2 + \tfrac{1}{3}\times 6^3 = 1296 + 72 = \qty{1368}{pm^3} = \qty{1.368e-33}{m^3}. $$
Times $4\pi E = \qty{1.885e12}{Pa}$ this is $\qty{2.58e-21}{J}$ for one ion, or $\qty{1.55}{kJ/mol}$. Here $RT$ is $\qty{13.1}{kJ/mol}$, so the share is $\mathrm{e}^{-1.55/13.1} = 0.89$.

*Calcium,* $r = \qty{100}{pm}$. The misfit is 28 pm, nearly five times as large. The energy is $\qty{40}{kJ/mol}$, twenty-six times as large, and the share is $\mathrm{e}^{-40.3/13.1} = 0.046$.

*Check.* Energy as the square of the misfit gives $(28/6)^2 = 22$. The rest of the 26 comes from the cubic term, which makes a guest that is too large pay more.
:::

| Guest | Misfit, pm | Cost in the model, kJ/mol | Share that enters, model |
| --- | ---: | ---: | ---: |
| Ni | −3 | 0.4 | 0.97 |
| Co | +2.5 | 0.3 | 0.98 |
| Fe | +6 | 1.6 | 0.89 |
| Mn | +11 | 5.4 | 0.66 |
| Ca | +28 | 40 | 0.046 |
| Sr | +46 | 123 | $8\times 10^{-5}$ |
| Ba | +63 | 257 | $3\times 10^{-9}$ |

So the model answers the prediction: nickel sits nearly as well as magnesium, and of calcium about a twentieth enters. For barium it is three in a billion. @fig:gst-curve has the whole curve. It is flat at the top, and it falls more and more steeply on both sides.

::: figure fig:gst-curve {fig=e4-03-curve-of-fit width=1 interactive=curve-of-fit}
The share that enters against the radius of the guest, from @eq:gst-fit. Each step on the upright axis is a factor of ten. The curve is a model with a chosen stiffness of 150 GPa at 1300 °C, and the rings are ions placed on it by their radii. None of them is a measured share. On the website you can change the stiffness and the temperature.
:::

Three things can be read from the shape. A *stiffer* seat makes the curve narrower, so it chooses more strictly. A *hotter* crystal makes it wider, because the energy counts for less. And the *top* of the curve is the ideal size of the seat.

## What an experiment says {#sec:gst-measured}

A model with three chosen numbers is no measurement. In 2000 Purton, Blundy and Allan published an experiment [@purton2000]. They held magnesium olivine and a melt together for 13 hours at 1590 °C, cooled them suddenly, and measured each element in the crystal and in the glass that had been the melt. The share in the crystal divided by the share in the melt is a partition coefficient (@def:mvl-partition-coefficient). Chapter 5 makes a tool of it.

| Ion | Radius, pm | Crystal over melt, measured |
| --- | ---: | ---: |
| Ni | 69 | 2.65 ± 0.18 |
| Mg | 72 | 1.550 ± 0.011 |
| Cu | 73 | 0.17 ± 0.06 |
| Zn | 74 | 0.36 ± 0.06 |
| Co | 74.5 | 1.09 ± 0.05 |
| Mn | 83 | 0.41 ± 0.05 |
| Cd | 95 | 0.082 ± 0.015 |
| Ca | 100 | 0.024 ± 0.005 |
| Sr | 118 | (1.04 ± 0.07) × 10⁻⁴ |
| Ba | 135 | (1.3 ± 0.7) × 10⁻⁶ |

::: figure fig:gst-measured {fig=e4-03-curve-against-measurement width=1}
Measured coefficients of ten ions with charge 2+ between olivine and melt [@purton2000], with the curve that the authors laid through some of them. The curve is @eq:gst-fit with a top at 63 pm and a stiffness of 143 GPa. The points of copper, zinc, nickel and barium do not lie on it.
:::

The large shape is right. From magnesium to barium the radius does not even double, and the coefficient falls by a factor of a million. Divided by the value of magnesium, calcium has 0.015 at 1590 °C. At the same temperature our model with its chosen top gives 0.074. So the model is right that calcium hardly gets in, and wrong by a factor of about five.

And look at the top. The authors find the best radius at 63 pm, and not at 72. An ion a little smaller than magnesium would sit in olivine even better than magnesium does. The host need not be the ideal guest. It only has to be there in large numbers.

::: example ex:gst-speck-of-glass (A speck of glass)
The curve of the authors gives $3.5\times 10^{-9}$ for barium, and the measurement gives $1.3\times 10^{-6}$, about 370 times more. Is the model wrong by that much?

Suppose that the point of the instrument also hit a tiny speck of glass, the old melt, and that it made up a part $x$ of what was measured. In the glass barium has its full share, so the speck by itself adds $x$ to the coefficient. To get $1.3\times 10^{-6}$ we need $x = 1.3\times 10^{-6}$, a little more than *one millionth*.

*What we learn.* A coefficient of this size is an upper limit. The authors say the same: one part of glass in a hundred thousand would raise the value for barium tenfold. A measurement near zero is a test of the cleanness of the sample.
:::

## What the size does not know {#sec:gst-electrons}

Four ions do not fit the curve, and only barium has the excuse of the glass. Strontium lies a little more than twice too high, which is not much in a fall by a million. Nickel sits in olivine 1.7 times better than the curve says. Copper comes to only an eighth, and zinc to a bit more than a quarter. All three have nearly the size of magnesium. The difference is in their electrons.

Nickel has eight d electrons. Among six neighbours they can lie where the oxygens are not, and this gains energy (@def:hmp-stabilization). In a melt, with its loose and changing neighbours, the gain is smaller. The authors put the difference at 10 kJ/mol or less. That is all it takes to make olivine the great collector of nickel in a melt.

::: figure fig:gst-nickel {fig=e4-03-nickel-and-its-extra width=1}
Two contributions to the seat of nickel, as arrows. The size speaks neither for nor against it. The electrons add a small gain that magnesium does not have. The lengths are drawn without a scale.
:::

For copper a stretched arrangement of neighbours has the lower energy, two of them far and four near, and a melt gives it this more easily. For zinc four neighbours are as good as six or better, and it finds four in the melt. So a complete answer to "why may this guest sit down" has two halves: how well it fits here, and how well it would do elsewhere.

::: figure fig:gst-read-the-curve {fig=e4-03-check-read-the-curve width=1}
The model curve once more, with equal steps on both axes, for @chk:gst-read-the-curve. The mark X is an invented ion of charge 2+ with a radius of 90 pm.
:::

::: check chk:gst-read-the-curve
1. Read from @fig:gst-read-the-curve which share of X enters.
2. A smaller ion enters just as often as X. Which radius does it have? Is it as far from the top as X?
3. The crystal grows at a lower temperature. Does the share of X go up or down?
4. An ion of charge 3+ has a radius of 72 pm. Why can you not read its share from this curve?
:::
