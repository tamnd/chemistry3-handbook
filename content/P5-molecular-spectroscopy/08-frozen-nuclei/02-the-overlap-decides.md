---
title: The Overlap Decides
---

The arrow of the last section begins at one point. But the bond of a molecule has no single length. In the lowest state its lengths are a cloud, and this cloud is the reason why there are many bands and not one.

## Two clouds and one product {#sec:fcp-two-clouds}

A state of the whole molecule has two parts. One function tells where the electrons are, for a given distance $R$ of the nuclei. A second one tells how probable each distance is. We write it as $\chi(R)$, and its square is the cloud of the bond. For the lowest level of a spring it is a bell (@der:vib-bell). For a level with the number $v$ it has $v$ places of zero, and it is highest near the two ends of the swing.

Chapter 2 said that light needs a transition dipole, an integral over the upper state, the dipole and the lower state. Put in both parts, and the integral splits.

::: derivation der:fcp-split (The integral splits) {lean="none: a product of two integrals, right when the electron part changes little over the width of a cloud"}
The electrons make the dipole of the jump. Work it out first for nuclei that are held at the distance $R$. The result is a number for each $R$, and we call it $\mu(R)$. Then the nuclei remain:
$$ \mu_{v'v''} = \int \chi_{v'}(R)\,\mu(R)\,\chi_{v''}(R)\,\mathrm{d}R. $$
The cloud of the lower state is a few picometres wide. Over this short way $\mu(R)$ hardly changes, so we take it out of the integral:
$$ \mu_{v'v''} \approx \mu \int \chi_{v'}\,\chi_{v''}\,\mathrm{d}R = \mu\,\langle v'|v''\rangle. $$ {#eq:fcp-split}
:::

The first factor, $\mu$, is the same for all bands of the row. It says how strong the jump of the electron is as a whole. The second factor is the *overlap* of two clouds that belong to two different valleys. The nuclei wait with their old cloud $\chi_{v''}$. The new valley offers its own states $\chi_{v'}$, and it asks each of them: how much of the old cloud is in you?

::: law law:fcp-overlap (The strength of a band) {evidence=xp:fcp-iodine-in-a-cell concept=franck-condon-principle lean="none: a law of nature, from the overlap of two states of the nuclei"}
In a row of bands that belongs to one jump of an electron, the area of the band from $v''$ to $v'$ goes with the square of the overlap, $\lvert\langle v'|v''\rangle\rvert^2$. This number is the *weight* of the band.
:::

The rate had the square of a transition dipole (@law:ope-shares has the reason), and so the overlap counts with its square. For exact work each area has the wavenumber as one more factor. In a narrow row it is nearly the same for all bands, and we leave it out.

@fig:fcp-clouds shows the product at work for iodine. The upper state with $v' = 0$ sits far outside, at 302 pm. The old cloud ends before 285 pm. The two never meet, so this band is missing. The state $v' = 5$ reaches further in, and it is still too short. The state $v' = 20$ comes in as far as the old cloud, and there the two overlap.

::: figure fig:fcp-clouds {fig=p5-08-clouds-that-overlap width=1}
The lowest cloud of iodine, in teal, and three states of the upper valley, with 0, 5 and 20 places of zero. Computed from the constants of the tables. Only the last one meets the cloud.
:::

Far outside, the state $v' = 20$ has many hills and valleys. They do not count, because the old cloud is not there. What counts is its last hill on the left, above the inner wall. This is the arrow of the last section once more: the overlap is large for the levels whose *wall* stands where the nuclei wait.

## The parts of a cloud {#sec:fcp-sum}

Different states of one valley are at right angles to each other, and together they can build any cloud (@sec:ope-angle-counts). So the old cloud is a sum of upper states, and the weights are its shares.

::: law law:fcp-sum-is-one (The weights add up to one) {lean="none: the length of an arrow does not depend on the axes; a statement for the Lean phase"}
Over all states of the upper valley, the weights of the bands from one lower state add up to one:
$$ \sum_{v'} \lvert\langle v'|v''\rangle\rvert^2 = 1. $$ {#eq:fcp-sum}
States above the end of the ladder count too, if the valley has an end.
:::

The law says something about the light. When the upper valley moves, the strength of the jump does not get larger or smaller. It is only *shared out* in another way. One strong band becomes ten weak ones, and the sum stays.

## Three shifts {#sec:fcp-three-shifts}

Now take the simplest molecule that shows it. Both valleys are springs of the same stiffness. The upper one is shifted by $\Delta R$. @fig:fcp-three-shifts has three cases, and @fig:fcp-slide lets you go through all of them.

::: figure fig:fcp-three-shifts {fig=p5-08-three-shifts-three-bands width=1}
Two springs of the same kind and the bands from the lowest state. From left to right the shift is zero, 2 and 5 times the width $\sigma$ of the cloud. Computed for a model.
:::

*No shift.* The two valleys have the same states. Each state is at right angles to all others, so only one overlap is left, 0 with 0. The spectrum has one strong band.

*A small shift.* The first bands share the strength.

*A large shift.* The row is long. It begins weak, has its greatest band somewhere in the middle, and ends weak.

This answers the question at the start. When the bond gets longer by much more than the width of its cloud, there are many bands, and those near the middle of the row have about the same strength.

::: definition def:fcp-progression (Vibrational progression) {concept=vibrational-progression}
A **vibrational progression** is a row of bands that belong to one jump of an electron and begin in the same shaking level. The bands of the row differ in the number of shaking steps of the final state. The distances in the row are the steps of the *upper* valley.
:::

::: figure fig:fcp-slide {fig=p5-08-slide-the-valley width=1 interactive=slide-the-valley}
Move the upper valley and look at the weights. The counter shows their sum. In the printed book you see three positions.
:::

## How many steps on average? {#sec:fcp-mean}

For two equal springs the weights have a simple form, and it depends on one number, the mean number of steps $\bar v$.

::: derivation der:fcp-mean (The mean number of steps) {lean="none: an energy divided by a step, for two equal springs"}
Before the jump the bond is at its rest length, on average. After it the new rest length is $\Delta R$ away, and the spring holds the energy $\tfrac12k_\mathrm{f}\,\Delta R^2$ on top of the half step that was there. One step is worth $\hbar\omega$. So the mean number of steps is
$$ \bar v = \frac{\tfrac12k_\mathrm{f}\,\Delta R^2}{\hbar\omega}. $$
The cloud of the lowest state has the width $\sigma$, its standard deviation, with $\sigma^2 = \hbar/(2m_\mathrm{r}\omega)$ (@sec:vib-never-sharp). With $k_\mathrm{f} = m_\mathrm{r}\omega^2$ this gives
$$ \bar v = \left(\frac{\Delta R}{2\sigma}\right)^2. $$ {#eq:fcp-mean}
:::

Only the shift *measured in widths of the cloud* counts. A shift of 7 pm is large for iodine, whose cloud has $\sigma = 3.5$ pm. It would be small for hydrogen with 8.7 pm. Many books write $S$ for this mean number and call it the factor of Huang and Rhys.

::: law law:fcp-poisson (The weights of two equal springs) {lean="none: the overlap of a bell with the states of a shifted spring; the text tests it by the sum and by the mean"}
For two springs of the same stiffness the weight of the band from the lowest state to the state $v$ is
$$ P_v = \mathrm{e}^{-\bar v}\,\frac{\bar v^{\,v}}{v!}. $$ {#eq:fcp-poisson}
:::

These numbers are old friends of statistics. They tell how often a rare thing happens $v$ times when it happens $\bar v$ times on average, and they carry the name of Poisson. We do not derive them here. Problem @exr:fcp-two-gauss does it for the first two bands. But we can test them. The sum over all $v$ is $\mathrm{e}^{-\bar v}\cdot\mathrm{e}^{\bar v} = 1$, as the last law wants it.

::: example ex:fcp-mean-one (A mean of one step)
Let $\bar v = 1$. *How strong are the first five bands?* The factor $\mathrm{e}^{-1}$ is 0.368. So
$$ P_0 = \qty{0.368}{}, \quad P_1 = \qty{0.368}{}, \quad P_2 = \frac{\qty{0.368}{}}{2} = \qty{0.184}{}, \quad P_3 = \frac{\qty{0.368}{}}{6} = \qty{0.061}{}, \quad P_4 = \frac{\qty{0.368}{}}{24} = \qty{0.015}{}. $$

*Look back.* The five add up to 0.996, so hardly anything is left for the rest. The first two bands are equal. In general $P_{v+1}/P_v = \bar v/(v+1)$. The bands grow as long as $v + 1$ is smaller than the mean, and then they fall. So the strongest band is near $v = \bar v$.
:::

::: figure fig:fcp-weights {fig=p5-08-weights-add-to-one width=1}
The weights for means of 0.5, 1, 3 and 8 steps. All four sets of bars have the same total length.
:::

## Ask the electron what it did {#sec:fcp-what-it-did}

Now read the law backwards. A chemist sees a band and not a valley. One strong band and little after it says: the bond did not change. A long row says: the bond changed a lot. So the shape of a band tells what the electron did for the bond before it left (@fig:fcp-bonding-or-not).

::: figure fig:fcp-bonding-or-not {fig=p5-08-bonding-or-not width=1}
What the electron did, what the bond does when it leaves, and what the row looks like. The examples are the ions of nitrogen, with the lengths of the tables, and weights computed for two equal springs.
:::

The table has three states of the ion $\ce{N2+}$. In each of them another electron is gone. In one the bond is 7.7 pm longer than in $\ce{N2}$, in one 1.9 pm longer, and in one 2.3 pm *shorter* [@huberherzberg2026]. Only the first has a real row. P1 used the same three lengths to ask each electron what it had done (@lab:mag-spectra). Chapter 11 of this volume will see the bands themselves.

One warning goes with it. @eq:fcp-mean has the square of the shift. A row says *that* the bond changed, and by how much, but not in which direction. For this one needs something else: the step of the row, which is smaller when the bond is weaker, or the turning lines (Chapter 5).

::: check chk:fcp-which-electron
@fig:fcp-check-which shows three bands of an invented molecule. In each of them another electron leaves.

1. Which electron did the least for the bond?
2. Which one changed the bond the most?
3. In one band the steps are *larger* than in the molecule at rest. What did this electron do?
:::

::: figure fig:fcp-check-which {fig=p5-08-check-which-electron width=0.95}
For the question. The bands and their steps are invented. The molecule at rest has a step of 2,000 cm⁻¹.
:::
