---
title: Other atoms, other sizes
---

A theory that gives one number may have been lucky once. So we change what can be changed, the charge of the nucleus and the mass of the particle, and look whether nature follows.

## A stronger nucleus {#sec:col-stronger-nucleus}

Give the nucleus the charge $Ze$ and leave one electron. Only the pull changes: $B$ becomes $ZB$. The best size $2A/B$ shrinks by the factor $Z$, and the energy $-B^2/(4A)$ grows by the factor $Z^2$.

::: example ex:col-helium-ion (Helium with one electron left)
How large is $\ce{He+}$, and what does it cost to take its last electron?

$Z = 2$, so the size is $52.9/2 = 26.5$ pm, and the energy is $4 \times 13.6 = 54.4$ eV. P1 found the same number from the rule of Bohr (@ex:lin-helium-ion). The exact theory of today gives 54.418 eV [@kramida2024].
:::

::: figure fig:col-charges {fig=q1-01-charge-two-three-four width=0.9}
The sum of two costs for three charges. The lowest place moves inward as $1/Z$ and downward as $Z^2$.
:::

Why $Z^2$ and not $Z$? The electron gains twice. The pull is $Z$ times as strong at each distance, and the electron also sits $Z$ times as near.

## A heavier electron {#sec:col-heavier-electron}

There is a particle that is like an electron in all things but one. The muon has the charge $-e$ and is 207 times as heavy. It lives for two millionths of a second and then turns into an electron and two particles without charge [@pdg2024]. That is short, but long enough for an experiment. Atoms of one proton and one muon have been made, and lasers have measured their light [@antognini2013].

The mass stands under the price, $A = \hbar^2/(2m)$. A muon pays 207 times less for the same room. So it should sit 207 times nearer, at 0.256 pm, and be held by 2.81 keV. (This is the answer to the question of the opening page, or nearly.)

Nearly, because something small is wrong. We have nailed the nucleus down. A proton is 1836 times as heavy as an electron, and there the nail does no harm. But it is only 8.9 times as heavy as a muon. When the muon goes left, the proton goes right.

::: derivation der:col-both-move (Both partners pay) {lean="none: the sum of two fractions"}
Look from the point in the middle that stays at rest. The two partners always run against each other with the *same* momentum $p$. Each has its energy of motion, so the price is
$$ \frac{p^2}{2m} + \frac{p^2}{2M} = \frac{p^2}{2}\left(\frac1m + \frac1M\right) = \frac{p^2}{2m_\mathrm{r}}, \qquad m_\mathrm{r} = \frac{mM}{m+M}. $$ {#eq:col-reduced-mass}
The pull depends only on the distance between the two. So everything stays as it was, with the *reduced mass* $m_\mathrm{r}$ in place of $m$ and with $r$ as the distance between the partners.
:::

::: example ex:col-muon (A proton with a muon)
*The mass.* In units of the mass of the electron, $m_\mathrm{r} = 206.77 \times 1836.15/(206.77 + 1836.15) = 185.8$.

*The size.* $52.92/185.8 = 0.285$ pm. The atom is 186 times smaller than hydrogen. It is still 340 times larger than the proton in it, which has a radius of 0.84 fm. This number comes from the light of exactly these atoms [@antognini2013].

*The energy.* $185.8 \times 13.606 = 2528$ eV. The light of such an atom is X-ray light.
:::

::: figure fig:col-muon {fig=q1-01-muon-and-electron width=1}
Hydrogen, and the atom with a muon in place of the electron. On the left both have the same scale, and the second is a point. On the right you see the point 186 times as large.
:::

For hydrogen itself the same correction is small, but you can see it. $m_\mathrm{r}$ is $1836.15/1837.15$ of the mass of the electron. The energy goes from 13.6057 down to 13.5983 eV. This is the 0.007 eV that were left over in @fig:col-found-measured.

::: check chk:sizes-by-hand
1. How large is $\ce{Li^2+}$, and what does its last electron cost?
2. A proton and an antiproton hold each other. They have the same mass. How large is $m_\mathrm{r}$?
3. Order the four atoms of @fig:col-check-heavy from the largest to the smallest, without a calculator.
:::

::: figure fig:col-check-heavy {fig=q1-01-check-heavy-brother width=1}
For the check question 3. Four atoms, each with two partners. The sizes in the drawing are equal and say nothing.
:::

## A nucleus as light as an electron {#sec:col-positron}

The positron is the partner of the electron with the charge $+e$ and the same mass. Before the two destroy each other they can form an atom, called *positronium*. Which one is the nucleus? Neither. They run round the point in the middle between them (@fig:col-positron).

::: figure fig:col-positron {fig=q1-01-positron-as-a-nucleus width=0.9}
Two equal partners. The point at rest is in the middle, and both pay the same price.
:::

Here $m_\mathrm{r} = \tfrac12 m_\mathrm{e}$. So the distance is $2 \times 52.9 = 105.8$ pm, and the energy is half of 13.606, which is 6.803 eV. This has been tested. The step from the first level to the second was measured with lasers as a frequency of 1 233 607 216 MHz [@fee1993]. As an energy this is 5.102 eV. P1 has shown that this step is three quarters of the whole way out, since the levels go as $1/n^2$. So the whole way is $\tfrac43 \times 5.102 = 6.802$ eV. We had 6.803 from two costs and a pencil.

::: law law:col-scaling (One nucleus, one light partner) {lean="none: follows from der:col-best-size with ZB for B and the reduced mass for the mass"}
An atom of two partners with the charges $+Ze$ and $-e$ and the reduced mass $m_\mathrm{r}$ has
$$ \text{the size } \frac{a_0}{Z}\cdot\frac{m_\mathrm{e}}{m_\mathrm{r}} \qquad \text{and the energy } -\qty{13.606}{eV}\cdot Z^2\cdot\frac{m_\mathrm{r}}{m_\mathrm{e}}. $$ {#eq:col-scaling}
It holds as long as the speed stays far below the speed of light and the nucleus is much smaller than the atom.
:::

::: figure fig:col-scale-any {fig=q1-01-scale-any-atom width=1 interactive=scale-any-atom}
Choose the charge and the two masses. The curve moves to its new lowest place. Find an ion with one electron that holds it as strongly as a proton holds a muon.
:::

## Where the line bends {#sec:col-line-bends}

Look at the last sentence of the law. How fast is the electron? At the lowest place its energy of motion is $Z^2 \times 13.6$ eV, and from $\tfrac12 m_\mathrm{e}v^2$ you get
$$ v = \frac{Z}{137}\,c. $$ {#eq:col-speed}
In hydrogen this is less than one percent of the speed of light $c$. In argon with one electron it is 13 percent, and in the innermost shell of gold, $Z$ = 79, it is 58 percent (@fig:col-speed).

::: figure fig:col-speed {fig=q1-01-speed-against-light width=0.8}
The speed at the lowest place, as a part of the speed of light, for a nucleus with one electron. The line is @eq:col-speed. Above about one half you should not trust it.
:::

A fast particle does not follow $p^2/(2m)$. This shows in the light. If the law held for ever, the energy divided by $Z^2$ would be the same for all of them. In @fig:col-over-z it is nearly the same, and then it rises. At argon the rise is half a percent, and the points were measured much better than that. So you *see* here that the formula has a limit, and you see it with the light of atoms that have one electron left. The data lab of this chapter lets you find this yourself. The shelf Q comes back to it in volume Q6.

::: figure fig:col-over-z {fig=q1-01-energies-over-z-squared width=0.9}
The energy of the step from level 1 to level 2, divided by $Z^2$. The points are measured for eight atoms, and the curve is from the complete theory [@kramida2024]. The flat line is @eq:col-scaling.
:::

::: check chk:other-atoms-other-sizes
1. An atom has the size of hydrogen divided by 3, and one electron. What is its energy?
2. Why is an atom with a muon smaller, although a muon is heavier?
3. A nucleus of deuterium is twice as heavy as a proton. Is the atom larger or smaller than normal hydrogen? By a lot?
4. For which $Z$ would @eq:col-speed give the speed of light? What do you make of this?
:::

The two costs know the way from positronium to argon. What do they not know?
