---
title: Film, pore and reaction
---

Most catalysts are full of holes. A molecule that has crossed the film has not arrived yet. It must go on, into the pores, and it may react at any place on its way. How do you add a step that has no clear end?

## Count in seconds {#sec:coa-count-in-seconds}

Chapter 9 has done the hard part. It put the way through the pores and the reaction together into one number, the effectiveness factor $\eta_\mathrm{eff}$ (@def:pel-effectiveness-factor). A grain with the volume $V$ uses up $\eta_\mathrm{eff}\,k\,V c_\mathrm{s}$ in each second. Here $k$ is the rate constant for each volume of the grain, in 1/s.

::: derivation der:coa-three-blocks (Film, pore and reaction) {lean="none: a balance of model fluxes"}
1. Through the film around the grain, with its outer surface $S$, comes $k_\mathrm{m}S\,(c - c_\mathrm{s})$.
2. Inside, $\eta_\mathrm{eff}\,k\,V c_\mathrm{s}$ is used up. In the steady state the two are equal. Call this amount $k_\mathrm{obs}V c$.
3. As before, solve each for its difference and add. The unknown $c_\mathrm{s}$ drops out:
$$ \frac1{k_\mathrm{obs}} = \frac{V/S}{k_\mathrm{m}} + \frac1{\eta_\mathrm{eff}\,k} . $$
4. Without pores in the way $\eta_\mathrm{eff}$ would be 1, and the last term would be $1/k$. What it has more than this is the price of the pores. So split it:
$$ \frac1{k_\mathrm{obs}} = \underbrace{\frac{V/S}{k_\mathrm{m}}}_\text{film} + \underbrace{\frac1k\left(\frac1{\eta_\mathrm{eff}} - 1\right)}_\text{pore} + \underbrace{\frac1k}_\text{reaction} . $$ {#eq:coa-three}
:::

Each term is a time in seconds. That is a good unit for a resistance: it says how long a molecule of the stream waits, on average, for this part of the job. For a ball $V/S$ is a sixth of the diameter.

::: example ex:coa-bead-in-water (Which block is the longest?)
*The question.* The bead of @ex:coa-film-around-a-bead is a model grain with $k$ = 1.0 s⁻¹. In its pores $D_\mathrm{eff}$ is also $1.0\times10^{-9}$ m²/s, as in a soft gel. @eq:pel-sphere-share gives $\eta_\mathrm{eff}$ = 0.0467 for 4 mm. A second bead in the same stream has 0.2 mm, and there $\eta_\mathrm{eff}$ is 0.652. Compute the three blocks.

*The large bead.* $V/S = 0.0040/6$ m = $6.67\times10^{-4}$ m. The film needs
$$ \frac{\qty{6.67e-4}{m}}{\qty{3.05e-5}{m/s}} = \qty{21.9}{s} , $$
the pores $1/0.0467 - 1$ = 20.4 s, and the reaction 1 s. The sum is 43 s.

*The small bead.* @eq:coa-sherwood gives $k_\mathrm{m} = 1.44\times10^{-4}$ m/s. The film needs 0.23 s, the pores 0.53 s, and the reaction 1 s again. The sum is 1.8 s.

*Look back.* The large bead has a fine catalyst in it, and the reaction is 2 percent of the time. Half of the rest is film and half is pore. In the small bead the reaction is more than half. The bead is twenty times smaller, and each gram of it works 25 times as hard.
:::

::: figure fig:coa-three-blocks {fig=t6-10-three-blocks width=1}
The waiting time of a molecule, cut into its three parts, for beads of three sizes in the same stream. The green block is the same in each row. The bar for 4 mm is drawn on a shorter scale, or it would leave the page.
:::

::: figure fig:coa-profile-through-both {fig=t6-10-profile-through-both width=1}
The concentration from the stream to the middle of the bead of 4 mm. The film takes half of it. In the bead the rest is used up in a thin shell, and the inside never sees any A.
:::

Now we can name the thing.

::: definition def:coa-transport-limitation (Transport limitation) {lean="none: a definition"}
A reaction at a solid is under **transport limitation** when the way of the molecules, through a film or through pores, has a clear part in the whole resistance. The rate that you see is then smaller than the rate that the catalyst would have with the concentration of the stream at all of its places.
:::

The word *clear* leaves room. Five percent is a common choice, because few rates are measured better than that.

## The temperature takes sides {#sec:coa-takes-sides}

Warm the grain. The reaction feels it most. With a barrier of 80 kJ/mol it gets 11 times faster from 500 to 570 K. The film feels hardly anything, for diffusion in a gas grows only with a low power of the temperature. With the power 1.75 of our model that is 26 percent. So with rising temperature the green block shrinks and the others stay. *Heat hands the job over: first the reaction is in charge, then the pore, then the film.*

::: figure fig:coa-map-of-charge {fig=t6-10-map-of-charge width=1}
Who has the largest block? A map for a model grain in a gas, with its size to the right and its temperature upwards. Small and cool grains belong to the reaction. Large and hot ones belong to the film, and between them the pores rule.
:::

In a line of Arrhenius you see the three rulers as three slopes (@fig:coa-three-slopes). On the right, where it is cool, the slope is that of the reaction, 80 kJ/mol. In the middle it is a little more than half of it, 44 kJ/mol here. The half has its reason in @prop:pel-large-modulus: when it gets warmer, the reaction runs faster but in a thinner shell. On the left the line is much flatter, about 15 kJ/mol in this model. That is no barrier of any reaction. It is the small gain of diffusion in a warmer gas.

::: figure fig:coa-three-slopes {fig=t6-10-three-slopes width=1}
One grain, one reaction, three slopes. The line is computed for a model grain of 4 mm. The dashed line is what the catalyst could do with neither film nor pores in its way.
:::

This is not only a model. A laboratory measured how carbon monoxide burns to carbon dioxide on platinum in the channels of a honeycomb [@ferrizz2004]. Below 250 °C the slope was 103 kJ/mol. Above 280 °C it was 10 kJ/mol. In thirty degrees the job had gone from the reaction to the film. (Carbon monoxide kills, and nobody can see or smell it [@nhscarbonmonoxide2025]. Such a measurement belongs in a laboratory with a detector.)

So when somebody shows you a "barrier" of 10 kJ/mol, ask for the film. And when somebody shows you half of what others have found, ask for the pores.

::: figure fig:coa-check-three-slopes {fig=t6-10-check-three-slopes width=1}
The line of Arrhenius of another catalyst, with three pieces a, b and c. The numbers are invented.
:::

::: check chk:film-pore-and-reaction
1. Who is in charge in each of the three pieces of @fig:coa-check-three-slopes? What is the barrier of the reaction?
2. The film of a grain needs 4 s, the pores 5 s and the reaction 1 s. Somebody finds a catalyst that is twice as good. The pores then need about 3.7 s in place of 5. How much faster does the whole run?
3. Which of the three blocks does not change when you crush the grain?
:::
