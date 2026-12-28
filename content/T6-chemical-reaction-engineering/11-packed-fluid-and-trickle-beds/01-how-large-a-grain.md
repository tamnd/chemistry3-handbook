---
title: How large a grain?
---

Two people are arguing over one bag of catalyst. The first wants to grind it, for then all of it works. The second pays for the blower, and he wants grains like gravel. Can both be right? We let them compute.

## A tonne of grains {#sec:bds-a-tonne}

Begin with the tonne. Our grain is the model bead of Chapter 9: one cubic centimetre of it weighs 1.0 g, and the walls inside make A into B with $k = \qty{1.0}{s^{-1}}$. A ball of 1 mm has a volume of 0.52 mm³. So a tonne holds 1.9 billion of them.

Their outer skins together have 6,000 m². With grains of 3 mm it would be 2,000 m², because the skin of one kilogram falls as the grains get wider. Each square metre is a door for A.

How large is the heap? When grains fall into a vessel, about four tenths of the room between the walls stay empty (@sec:pum-void). A tonne of grains has a volume of 1 m³, and so the bed takes up $1/0.60 = \qty{1.7}{m^3}$. You could pack it into a cube of 1.2 m. The gas has to get in through one side of this cube and out through the other, past two billion grains. *How long must the way be, and what does it cost?*

## How long is the bed? {#sec:bds-how-long}

Take a tube filled with grains, and cut out a slice that is $\Delta z$ long, with an area of 1 m² (@sec:tnk-one-slice). Nothing changes with time. In each second $u$ cubic metres of gas run through the slice, and they carry $u\,c$ of A.

- *In:* $u\,c$ at the place $z$.
- *Out:* $u\,c$ at $z + \Delta z$, where $c$ is a little smaller.
- *Used up:* the grains fill $(1-\varepsilon)\,\Delta z$ of the slice. Each cubic metre of grain uses up $k\,c$ if all of it works. It does not, so we write $\eta_\mathrm{eff}\,k\,c$.

What goes in and does not come out has been used up:
$$ -u\,\frac{\mathrm{d}c}{\mathrm{d}z} = \eta_\mathrm{eff}\,k\,(1-\varepsilon)\,c . $$ {#eq:bds-slice}

This is the falling exponential of a tube (@eq:tnk-tube-first), with three brakes on $k$. We want the length $L$ at which the share $X$ of A is gone. Divide by $c$ and add up from the inlet, where $c = c_0$, to the outlet, where $c = c_0(1-X)$:
$$ L = \frac{u}{\eta_\mathrm{eff}\,k\,(1-\varepsilon)}\,\ln\frac{1}{1-X} . $$ {#eq:bds-bed-length}

*Read it.* A grain that works twice as well halves the bed. A gas that runs twice as fast needs a bed twice as long. And if the owner wants 96 percent in place of 80, the logarithm doubles, and so does the bed.

We took the gas at the skin of a grain to be as rich in A as the stream. Chapter 10 says when this holds (@eq:coa-in-a-row).

## The push for one metre {#sec:bds-push-for-a-metre}

::: remark rem:bds-ergun (The equation of Ergun, as we use it here)
For a bed of grains with the width $d$, the loss of pressure for each metre is
$$ \frac{\Delta p}{L} = 150\,\frac{(1-\varepsilon)^2}{\varepsilon^3}\,\frac{\eta\,u}{d^2} + 1.75\,\frac{1-\varepsilon}{\varepsilon^3}\,\frac{\rho\,u^2}{d} . $$ {#eq:bds-ergun}
It is a fit to many measured beds, and it is not a law (@sec:pum-void). Trust it to a tenth, or worse when the grains are not round. $\eta$ is the viscosity here, and it has nothing to do with $\eta_\mathrm{eff}$.
:::

The first term is the rubbing of the gas on the skins. It goes with $1/d^2$. The second one is the price for speeding the gas up in each narrow place and losing the speed behind it. It goes with $1/d$ only.

Now the question from the start of the chapter. If the grains get three times smaller, the first term gets nine times larger and the second one three times. The answer depends on which one rules. Take a gas like the air of a room, with 1.2 kg/m³ and $\qty{1.8e-5}{Pa.s}$, at 0.5 m/s, and $\varepsilon = 0.40$.

<!-- chb:allow H003 one table: the two terms of the pressure for two sizes -->
| grain | first term | second term | together |
| :-- | --: | --: | --: |
| 3 mm | 0.84 | 1.64 | 2.48 kPa/m |
| 1 mm | 7.59 | 4.92 | 12.5 kPa/m |

The loss grows by $12.5/2.48 = 5.0$. So the middle answer was right. Nine is the answer for a gas that creeps: at 0.01 m/s the factor is 8.8. Three would be the answer for a storm.

::: figure fig:bds-check-third-size {fig=t6-11-check-third-size width=1}
The loss of one metre of bed against the speed of the gas. Two sizes of grain, a and b, for the check questions.
:::

## Both on one page {#sec:bds-both}

::: example ex:bds-three-sizes (One task, three sizes)
*The question.* A gas with A runs at 0.5 m/s through a bed, and 80 percent of A shall react. Compare grains of 1, 3 and 6 mm. We take $k = \qty{1.0}{s^{-1}}$ and $D_\mathrm{eff} = \qty{1.0e-9}{m^2/s}$ of the grain from Chapter 9.

*The share that works.* The reach is 32 µm and $L$ of a ball is a sixth of its width. For 1 mm the modulus is $0.167/0.0316 = 5.3$, and @eq:pel-sphere-share gives 0.178. For 3 mm it is 0.062, and for 6 mm 0.031.

*The length.* $\ln(1/0.20) = 1.609$. With @eq:bds-bed-length, for 1 mm:
$$ L = \frac{0.5}{0.178\times1.0\times0.60}\times1.609 = \qty{7.5}{m} . $$
For 3 mm it is 22 m and for 6 mm 43 m.

*The price.* 7.5 metres with 12.5 kPa each lose 94 kPa. The 22 metres lose 54 kPa, and the 43 metres 44 kPa.

*Look back.* The coarse grains need a tower as high as a house with 14 floors, and save half of the pressure. From 3 to 6 mm the bed gets twice as long, and the gain is only a fifth. Somewhere in between lies a good choice. Where, depends on what a metre of tower costs and what a kilopascal costs.
:::

This is a comparison of sizes and *not a design*. The $k$ and the $D_\mathrm{eff}$ belong to a liquid in the pores, and we let a gas run outside. We also let the gas keep its density, and that is fair only if its pressure is many times larger than the loss.

::: figure fig:bds-the-dilemma-of-size {fig=t6-11-the-dilemma-of-size width=1 interactive=bds-size-on-a-slider}
Length and loss of pressure of the bed for one task. To the left the bed gets short and the loss climbs without end. To the right the loss gets flat and the bed only gets longer. On screen you can move the size and the empty share.
:::

## The dilemma in two sentences {#sec:bds-dilemma}

Why does the loss in @fig:bds-the-dilemma-of-size get flat on the right? And why does it climb so steeply on the left?

::: proposition prop:bds-size-dilemma (The dilemma of size) {lean="none: two limits of a formula, shown in the text"}
For one task in a bed of balls:

- when the grains are wide against the reach, the length of the bed grows with $d$, and the loss of the whole bed is
$$ \Delta p \approx C\left(\frac{a_1}{d} + a_2\right) , $$ {#eq:bds-loss-of-the-bed}
with three numbers $C$, $a_1$ and $a_2$ that do not contain $d$;
- when the grains are narrow against the reach, the length does not change any more, and the loss grows with $1/d^2$.
:::

::: derivation der:bds-size-dilemma
*Step 1, wide grains.* Only a skin works, $\eta_\mathrm{eff} \approx 1/\varphi$ (@prop:pel-large-modulus). For a ball $\varphi = (d/6)/\text{reach}$. So $\eta_\mathrm{eff} \approx 6\,\text{reach}/d$.

*Step 2, the length.* Put this into @eq:bds-bed-length. The width $d$ goes up into the numerator:
$$ L \approx C\,d \quad\text{with}\quad C = \frac{u\,\ln\frac{1}{1-X}}{6\,\text{reach}\;k\,(1-\varepsilon)} . $$

*Step 3, the loss.* Write @eq:bds-ergun as $a_1/d^2 + a_2/d$ and multiply it by $C\,d$. One $d$ cancels in each term, and @eq:bds-loss-of-the-bed stands there.

*Step 4, narrow grains.* Now all of the grain works, $\eta_\mathrm{eff} = 1$. In @eq:bds-bed-length nothing is left that depends on $d$. The first term of Ergun rules, and it goes with $1/d^2$.
:::

*Say it in words.* A wider grain works less, so you need more metres. Each metre costs less, and for the second term of Ergun the two just cancel. What is left is a floor, $C\,a_2$. For our task it is 35 kPa, and no grain in the world gets below it.

On the other side there is a floor, too: with the finest powder the bed is still 1.3 m long. Between 1 mm and 0.1 mm you save 6 metres and pay thirteen times the pressure.

## Change the form {#sec:bds-change-the-form}

If the size will not help you further, change the form. You saw the ring and the wheel in @sec:pel-other-bodies, where they let A get in from more sides. In a bed they do a second good thing. They leave wider gaps.

::: figure fig:bds-rings-and-wheels {fig=t6-11-rings-and-wheels width=1}
Four grains of the same width. The ring, the wheel and the star have thinner walls and leave more room.
:::

In the second term of Ergun the empty share stands as $(1-\varepsilon)/\varepsilon^3$. A heap of balls has $\varepsilon = 0.40$, which gives 9.4. Let the rings leave 0.55, *our example*. Then it is 2.7, and that is 3.5 times less (@fig:bds-rings-and-wheels).

It has a price. A cubic metre of bed holds less catalyst now, 0.45 in place of 0.60. And a thin ring breaks more easily when a tall bed lies on it. So makers sell many forms, and none of them has won.

::: check chk:bds-how-large-a-grain
1. Which of the two curves in @fig:bds-check-third-size belongs to the smaller grains? One size is three times the other. By what factor do the losses differ at 0.5 m/s, and why is it neither 3 nor 9?
2. The owner wants 99 percent of A gone and not 80. By which factor does the bed of 22 m get longer?
3. A slower reaction has $k = \qty{0.001}{s^{-1}}$. Is it worth while to take grains of 1 mm in place of 2 mm?
:::
