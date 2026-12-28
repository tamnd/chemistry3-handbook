---
title: Too Big to Last
---

After lead the black squares stop. In the whole upper right of the map no nuclide lasts, and most of the heavy ones near the band do something new. They throw out four particles at once, always two protons and two neutrons. *Why four? Why never a single proton, if the protons are too many?*

## A list of prices {#sec:nls-price-list}

In **alpha decay** a nucleus sends out the nucleus of a helium atom:

$$^{238}_{92}\mathrm{U} \longrightarrow {}^{234}_{90}\mathrm{Th} + {}^{4}_{2}\mathrm{He}.$$

The mass number falls by 4 and the number of protons by 2. On the map it is a jump down and to the left, two rows and two columns. How much energy is set free? You know the rule: the mass before, minus the masses after.

::: example ex:nls-proton-stays (What does it cost to leave uranium?)
*The question.* Which pieces could leave uranium-238 by themselves?

*The plan.* For each piece, take the mass of uranium-238, and subtract the piece and the nucleus that stays [@wang2021b]. A negative $Q$ is a price.

| What leaves | $Q$, MeV | |
| :--- | ---: | :--- |
| a neutron | −6.15 | costs |
| a proton | −7.51 | costs |
| hydrogen-2 | −11.16 | costs |
| hydrogen-3 | −9.93 | costs |
| helium-3 | −11.64 | costs |
| **helium-4** | **+4.27** | sets free |

*A second way.* Take out two protons and two neutrons one after the other. The masses say that this costs 24.03 MeV together. Now let the four join to helium: that gives back 28.30 MeV (@ex:nls-helium). The rest is 28.30 − 24.03 = 4.27 MeV.

*Look back.* The single proton cannot go, although the others push it. The strong force of its neighbours holds it, at a price of 7.5 MeV. *Helium can pay for its own ticket*, because its four particles are bound so tightly to each other. No other small piece can.
:::

::: figure fig:nls-helium-leaves {fig=p10-02-helium-leaves width=1}
Energy set free or needed when a piece leaves uranium-238. Only one bar points upward.
:::

It is different at the outermost left edge of the map. There the neutrons are so few that a single proton is not held any more. In the table 65 nuclides throw one out. They are far from the band, and none of their half-lives in the table is longer than about a tenth of a second.

Why does this begin with the heavy nuclei? The curve of @sec:nls-curve gives the answer. In a heavy nucleus each particle is held a little less tightly than in a lighter one. If four leave, all the others move a little up the curve. The heavier the nucleus, the more this brings.

## Who gets the energy? {#sec:nls-recoil}

The energy $Q$ belongs to both pieces. They were at rest together, so they fly apart in opposite directions with equal momentum. The light one gets most of the energy.

Write $p$ for the momentum of each piece. The energy of motion is $p^2/2m$. For the same $p$, the energies are in the inverse ratio of the masses. If the mother has the mass number $M$, the pieces have about 4 and $M-4$. So the helium gets the share $(M-4)/M$.

::: law law:nls-share-of-alpha (The share of the alpha particle) {lean="none: follows from equal momentum, with mass numbers for masses"}
$$E_\alpha = Q\,\frac{M-4}{M}$$ {#eq:nls-share-of-alpha}
It holds when the daughter is left in its lowest state.
:::

::: example ex:nls-polonium-alpha (Polonium-210 and its lead)
*The question.* How much energy has the alpha particle of polonium-210, and how much the lead?

*The numbers.* Atomic masses in u: polonium-210 has 209.982874, lead-206 has 205.974465 and helium-4 has 4.002603.

*The steps.* The difference is 0.005806 u, and $0.005806 \times 931.494 = 5.41$ MeV. The alpha gets $5.41 \times 206/210 = 5.30$ MeV. The lead gets the rest, 0.10 MeV.

*Look back.* The shares are 206 to 4, about 51 to 1. The lead still gets about 25,000 times the energy that breaks a chemical bond. An atom that recoils like this leaves its place in a crystal.
:::

::: figure fig:nls-recoil {fig=p10-02-recoil width=1}
Two pieces fly apart with the same momentum. The arrows show the *speeds*, not the momenta: the helium is 51 times as fast as the lead.
:::

## The wall {#sec:nls-wall}

If uranium-238 can gain 4.27 MeV, why has it not happened long ago? Half of the uranium with which the Earth began is still here.

Think first of a helium nucleus that comes from *outside*. The large nucleus pushes it away, since both are positive. At 60 fm from the centre this push has cost it 4.27 MeV. Closer in it costs more. At 9.6 fm, where the strong force begins to hold, it would be 27 MeV. So there is a wall round the nucleus, and the wall is high.

Now let the helium be *inside*. It has 4.27 MeV, and the wall is six times as high. After the rules of everyday mechanics it stays for ever.

But a particle is also a wave, and a wave does not end at a wall. It dies away inside the wall exponentially (@law:box-decay). A tiny part of it stands on the other side. So at each knock there is a tiny chance to be outside. This is the tunnel effect. In 1928 George Gamow, and independently Ronald Gurney and Edward Condon, explained alpha decay by it [@wikipediaalphadecay2026].

::: figure fig:nls-wall {fig=p10-02-through-the-wall width=1}
The wall for two nuclei, a model computed from the charge and a radius of 9.6 and 9.3 fm. With 4.27 MeV the helium must cross 51 fm, with 7.83 MeV only 21 fm.
:::

More energy means that the wall is thinner at this height. The helium of polonium-214 has 7.83 MeV and must cross 21 fm. For that of uranium-238 it is 51 fm. And an exponential law makes a great difference out of a small one.

## Small steps in energy, huge steps in time {#sec:nls-energy-and-time}

Here are eight nuclides that you will meet again in Chapter 3. They are ordered by $Q$.

| Nuclide | $Q$, MeV | Half-life | $\log_{10}$ of the half-life in s |
| :--- | ---: | ---: | ---: |
| uranium-238 | 4.270 | 4.47 billion y | 17.1 |
| thorium-230 | 4.770 | 75,600 y | 12.4 |
| uranium-234 | 4.858 | 245,500 y | 12.9 |
| radium-226 | 4.871 | 1600 y | 10.7 |
| polonium-210 | 5.408 | 138 d | 7.1 |
| radon-222 | 5.590 | 3.82 d | 5.5 |
| polonium-218 | 6.115 | 3.10 min | 2.3 |
| polonium-214 | 7.834 | 163 µs | −3.8 |

::: figure fig:nls-energy-time {fig=p10-02-energy-and-half-life width=1}
Eight alpha emitters: energy against half-life [@wang2021b; @iaealivechart2026]. One step on the upright scale is a factor of ten. The line is fitted to the points.
:::

From the first to the last the energy grows by a factor of 1.8. The half-life falls by 21 powers of ten. Nowhere in chemistry does a rate depend so strongly on an energy.

Hans Geiger and John Nuttall found this rule in 1911, long before anybody could explain it [@wikipediageigernuttall2026]. With the line of @fig:nls-energy-time you can guess a half-life from an energy. But look at the points: some lie a hundred times above or below it. The number of protons matters too, and so does the inside of the nucleus. The rule is best for nuclei with even numbers.

## Many could, few do {#sec:nls-could}

The curve has a surprise for you. Lead-208 is stable, and yet the masses say that it could throw out helium and gain 0.52 MeV. We asked the table for all such cases. Of the 244 stable nuclides, 65 with more than four protons would gain energy in this way. Nobody has seen them do it.

With such a small energy the wall is hundreds of femtometres thick. The line of the figure would give times beyond all sense. Bismuth-209 was one of these cases until 2003. It has 3.14 MeV, and it does go (@sec:nls-stable).

A few of the heaviest nuclei take a third way. They split by themselves into two large pieces. For 51 nuclides the table names it first. Chapter 11 is about it.

::: check chk:nls-too-big
1. Radon-222 throws out helium. Which nuclide stays? How do its protons and neutrons compare with those of radon?
2. $Q$ is 5.590 MeV. How much of it does the alpha particle get?
3. Radium-224 has $Q = 5.79$ MeV. Between which two nuclides of the table do you expect its half-life? Give a power of ten in seconds.
4. After an alpha decay, is the ratio of neutrons to protons larger or smaller than before? Try uranium-238. On which side of the band does a nucleus come after several such steps?
:::

*A look back.* A single proton or neutron is held at a price of 6 to 8 MeV. Helium brings 28.3 MeV of its own, and so it can go. A wall stands in its way, and the thickness of the wall turns small differences of energy into enormous differences of time. So far we have asked how large a nucleus is and on which side it lies. One more thing counts: whether its numbers are even or odd.
