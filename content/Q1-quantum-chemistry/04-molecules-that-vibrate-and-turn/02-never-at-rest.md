---
title: Never at rest
---

The lowest rung is half a step above the bottom. The equation says so. But an equation that says so is not yet a reason. Why can the two atoms not sit at the lowest point of the valley, at the right distance, without moving?

Because that would be two sharp things at once. "At the right distance" is a sharp place. "Without moving" is a sharp momentum, zero. Chapter 3 has a price for this.

## What rest would cost {#sec:vib-rest-costs}

Let the bond have the spread $\Delta x$ around its best length. Then its momentum has a spread of at least $\hbar/(2\Delta x)$, and a spread of momentum is energy of motion. So a sharp place costs motion. A wide cloud costs energy too, because it hangs over the walls of the valley. You know this kind of balance from the size of the hydrogen atom in Chapter 1. Only the second cost is new.

::: derivation der:vib-two-costs (The cheapest spread)
The average of $x$ and the average of the momentum are zero. The average energy of motion is $(\Delta p)^2/(2m_\mathrm{r})$, and this is at least $\hbar^2/(8m_\mathrm{r}(\Delta x)^2)$. The average energy of the spring is $\tfrac12k_\mathrm{f}(\Delta x)^2$. The sum is
$$ E \ge \frac{\hbar^2}{8m_\mathrm{r}(\Delta x)^2} + \tfrac12k_\mathrm{f}(\Delta x)^2 . $$ {#eq:vib-two-costs}
The product of the two terms does not depend on $\Delta x$. It is $\hbar^2k_\mathrm{f}/(16m_\mathrm{r}) = (\hbar\omega/4)^2$. The sum of two numbers with a fixed product is smallest when they are equal, so each one is $\hbar\omega/4$ and
$$ E \ge \tfrac12\hbar\omega, \qquad (\Delta x)^2 = \frac{\hbar}{2m_\mathrm{r}\omega} . $$ {#eq:vib-spread}
:::

This is the result of the bell curve, and no wave equation was needed. It also says more. The bell pays exactly the least price that the limit of Chapter 3 allows, so no other function could do better.

Look at the numbers for $\ce{H2}$ in @fig:vib-rest-costs-energy. With a spread of 8.7 pm both costs are 13.2 kJ/mol. Press the cloud to half of that, and the spring saves 9.9 kJ/mol, but the motion costs 39.5 kJ/mol more. Rest at the bottom would be a spread of zero, and its price has no limit.

::: figure fig:vib-rest-costs-energy {fig=q1-04-rest-costs-energy width=0.95}
Two costs of a bond in $\ce{H2}$ and their sum. A narrow cloud pays with motion, a wide cloud pays with the spring. The sum has a lowest point, and it is not at zero.
:::

::: definition def:vib-zero-point-energy (Zero-point energy) {lean="none: a definition"}
The **zero-point energy** of a bond is the energy of its lowest level above the lowest point of the valley. For a spring it is $\tfrac12\hbar\omega$.
:::

Now you can answer the opening question. The shaking at 0 K is not heat that was left over. Heat is energy that a body can give away, and a molecule in its lowest state has nothing to give. There is no level below. To take the 26 kJ/mol out, you would have to put the bond into a state that does not exist. Volume P3 met the same thing in whole crystals: at 0 K the choice of states is gone, and the motion of the lowest state is not (@fig:low-stillness).

## A bond is never sharp {#sec:vib-never-sharp}

A table says that the bond of $\ce{H2}$ is 74.1 pm long. What does this number mean, when the distance is never the same twice?

::: example ex:vib-width-of-a-bond (How wide is the bond of $\ce{H2}$?)
The constants of $\ce{H2}$ give $\omega = \qty{8.290e14}{1/s}$ [@huberherzberg2026], and $m_\mathrm{r}$ is half of an H atom, $\qty{8.3677e-28}{kg}$. So
$$ (\Delta x)^2 = \frac{\hbar}{2m_\mathrm{r}\omega} = \frac{\qty{1.05457e-34}{J.s}}{2 \times \qty{8.3677e-28}{kg} \times \qty{8.290e14}{1/s}} = \qty{7.601e-23}{m^2}. $$
The spread is the root, 8.72 pm. That is 12 % of the length. $\ce{D2}$ has twice the mass, and its spread is 7.3 pm.
:::

@fig:vib-bond-is-never-sharp shows both clouds. A flash of X-rays that could photograph single molecules would find an $\ce{H2}$ at 65 pm, the next at 82 pm, and one in a hundred outside of 52 to 97 pm. The number in the table is the lowest point of the valley. No molecule sits there.

::: figure fig:vib-bond-is-never-sharp {fig=q1-04-bond-is-never-sharp width=0.95}
The chance of each distance in $\ce{H2}$ and in $\ce{D2}$ in the lowest state, for a perfect spring. The heavier molecule has the narrower cloud, around the same middle.
:::

For most bonds the cloud is narrower. $\ce{CO}$, $\ce{N2}$ and $\ce{O2}$ have spreads of 3.2 to 3.7 pm, about 3 % of the length. That is also why an X-ray picture of a crystal never shows sharp atoms, however cold the crystal is.

## The same valley, another mass {#sec:vib-isotopes}

Deuterium has one proton, like hydrogen. A molecule of $\ce{D2}$ has the same charges as $\ce{H2}$ and the same two electrons. So the electrons make the same valley: the same depth, the same lowest point, the same $k_\mathrm{f}$. Only the mass is new (@fig:vib-same-curve-two-masses).

::: figure fig:vib-same-curve-two-masses {fig=q1-04-same-curve-two-masses width=1}
One valley and two lowest levels. The valley is 458 kJ/mol deep for both. The heavy molecule begins lower, so its way out is longer. Computed from the constants of both molecules [@huberherzberg2026].
:::

::: example ex:vib-hydrogen-at-zero (What breaks $\ce{D2}$?)
From the constants of the two molecules, with the small correction of @sec:vib-first-correction, the lowest levels lie 25.96 kJ/mol above the bottom for $\ce{H2}$ and 18.45 kJ/mol for $\ce{D2}$. Both start in the same valley and end at the same place, two free atoms. So $\ce{D2}$ needs
$$ \qty{25.96}{} - \qty{18.45}{} = \qty{7.51}{kJ/mol} $$
more. To break $\ce{H2}$ from its lowest state costs 432.07 kJ/mol [@liu2009]. For $\ce{D2}$ we expect 439.6.

Is it true? A table that was made from the heats of real gases at 25 °C has 435.9 kJ/mol for $\ce{H2}$ and 443.3 for $\ce{D2}$ [@wagman1982]. The difference is 7.4.
:::

This is the answer to the question at the start of the chapter. $\ce{D2}$ needs more energy, and the lowest point of the curve did not move. If you wrote that the bond in $\ce{D2}$ is stronger, you were right in one sense and wrong in another. It costs more to break. But its spring is the same, to 0.2 % in our table: 575 and 576 N/m.

In @fig:vib-swap-the-isotope the masses change step by step. HD lies between the two. A molecule of two infinitely heavy atoms would lie still at the bottom, and only such a molecule would.

::: figure fig:vib-swap-the-isotope {fig=q1-04-swap-the-isotope interactive=swap-the-isotope width=1}
The lowest levels of $\ce{H2}$, HD, $\ce{D2}$ and $\ce{T2}$ in one valley, and what each one needs to break. The heavier the atoms, the deeper the molecule sits. In the web edition you can choose each nucleus, and the numbers there are computed from the curve.
:::

## The ratio of two lines {#sec:vib-ratio}

The isotope gives you a test of the whole picture, because it changes one letter in @eq:vib-ladder and leaves the other as it was.

::: example ex:vib-isotope-line (Where is the line of $\ce{DCl}$?)
For $\ce{HCl}$ and $\ce{DCl}$ with chlorine-35 the reduced masses are 0.9796 u and 1.9044 u. With the same spring the steps have the ratio
$$ \sqrt{\frac{\qty{1.9044}{u}}{\qty{0.9796}{u}}} = \qty{1.394}{} . $$
$\ce{HCl}$ has its line at 2886 cm⁻¹, so we expect $2886/1.394 = \qty{2070}{}$ cm⁻¹ for $\ce{DCl}$. The measured constants give 2091 cm⁻¹ [@huberherzberg2026]. The ratio is 1.380.
:::

The picture is right to one percent. The mass of the D atom is twice that of H, but the ratio is not 2 and not even $\sqrt2$, because the chlorine moves a little too. And the last percent is not an error of the measurement (@fig:vib-ratio-of-lines). The light atom swings wider and higher in the valley, where a real bond is no longer a parabola. The next section measures this.

::: figure fig:vib-ratio-of-lines {fig=q1-04-ratio-of-lines width=0.95}
The first steps of $\ce{HCl}$ and $\ce{DCl}$. The ring shows where a perfect spring would put the line of $\ce{DCl}$. The real line lies 21 cm⁻¹ higher.
:::

## Who shakes at room temperature? {#sec:vib-who-shakes}

At 0 K all molecules are on the lowest rung. What does a warm room do? Two levels with the distance $\Delta E$ share the molecules in the ratio $\mathrm{e}^{-\Delta E/(k_\mathrm{B}T)}$ (@eq:cha-boltzmann in F1). At 25 °C $k_\mathrm{B}T$ is worth 207 cm⁻¹.

::: example ex:vib-who-shakes (Hydrogen chloride and iodine)
For $\ce{HCl}$ the first step is 2886 cm⁻¹:
$$ \mathrm{e}^{-2886/\qty{207.2}{}} = \qty{8.9e-7}{} . $$
One molecule in a million is on the second rung. For $\ce{I2}$ the step is 213.3 cm⁻¹:
$$ \mathrm{e}^{-\qty{213.3}{}/\qty{207.2}{}} = \qty{0.357}{} . $$
For each 100 molecules on the lowest rung, 36 are on the second. The rungs above it hold some too. In all, 36 % of the iodine molecules shake more than they must.
:::

So for most small molecules a warm room is a cold place. Their bonds are in the lowest state, summer and winter, and the zero-point energy is all the shaking they have. @fig:vib-table-of-bonds has nine of them.

::: figure fig:vib-table-of-bonds {fig=q1-04-table-of-bonds width=1}
Nine molecules of two atoms: the first step, the force constant, the zero-point energy and the spread of the bond. Computed for this book from measured constants [@huberherzberg2026]. The force constants have the correction of the next section.
:::

::: check chk:vib-rest
1. A bond gets four times as stiff, and the masses stay. What happens to the zero-point energy and to the spread?
2. A friend says: "At 0 K the $\ce{H2}$ molecule shakes because 0 K cannot be reached." What do you answer?
3. In a reaction an O−H bond of water breaks, and in heavy water an O−D bond (@fig:vib-check-heavy-water). The two valleys and the top of the hill are the same. Which reaction is slower, if the bond at the top is so loose that its own shaking hardly counts?
:::

::: figure fig:vib-check-heavy-water {fig=q1-04-check-heavy-water width=0.9}
For the third question. One hill, and two bonds that begin at different heights.
:::
