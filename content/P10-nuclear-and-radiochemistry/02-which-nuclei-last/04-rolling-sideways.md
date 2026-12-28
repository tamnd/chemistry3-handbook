---
title: Rolling Sideways
---

Technetium-99 has 43 protons and 56 neutrons. Ruthenium-99 has 44 and 55. They have the same number of particles, and their masses differ by one part in 300,000. This small step decides that one of them changes and the other one stays. *How do you read such a step, and which way does it point?*

## One neutron becomes a proton {#sec:nls-beta-decay}

To the right of the band a nucleus has a neutron too many. In **beta decay**, β⁻, this neutron becomes a proton. An electron is made at that moment, and with it an antineutrino, $\bar\nu$. Both fly away.

$$^{99}_{43}\mathrm{Tc} \longrightarrow {}^{99}_{44}\mathrm{Ru} + \mathrm{e}^- + \bar\nu$$

::: figure fig:nls-inside-beta {fig=p10-02-inside-a-beta-decay width=1}
Beta decay. Before: a neutron in a nucleus with too many of them. After: a proton in its place, and two light particles on their way. The mass number is the same, the number of protons is larger by one.
:::

The charges are in order. Before, there are 43 positive charges. After, there are 44 and one electron. The mass number is unchanged, for the electron counts as zero.

How much energy comes out? Take the masses of whole *atoms*. The technetium atom has 43 electrons. The ruthenium atom has 44, and there is one more electron now: the one that flew off. So the electrons cancel, and the rule is short:

$$Q_{\beta^-} = (m_\mathrm{mother} - m_\mathrm{daughter})\,c^2 .$$

*The mother is heavier than the daughter.* This is the whole condition.

The energy is shared between two light particles, and the share changes from one decay to the next. So the electrons of technetium-99 do not all have the same energy. They have every energy from zero up to 0.30 MeV. This was a riddle for years, because one energy seemed to be missing. In 1930 Wolfgang Pauli proposed the second particle, which nobody had seen. It was found in 1956 [@wikipediabetadecay2026].

## A valley cut across {#sec:nls-parabola}

The masses of isobars are nearly equal, and long numbers are hard to compare. So the tables give a short number, the *mass excess*. It is the mass in u minus the mass number, written as an energy in MeV. Carbon-12 has zero by definition. The lower the number, the deeper the nucleus lies. *The difference of two mass excesses in a row of isobars is $Q$.*

::: example ex:nls-mass-99 (Down one slope)
*The question.* Which nuclide with mass number 99 lasts, and how do the others get there?

*The numbers* [@wang2021b; @iaealivechart2026].

| Nuclide | Protons | Mass excess, MeV | Half-life |
| :--- | ---: | ---: | ---: |
| zirconium-99 | 40 | −77.617 | 2.1 s |
| niobium-99 | 41 | −82.335 | 15.0 s |
| molybdenum-99 | 42 | −85.970 | 65.9 h |
| technetium-99 | 43 | −87.328 | 211,100 y |
| **ruthenium-99** | 44 | −87.625 | stable |
| rhodium-99 | 45 | −85.585 | 16.1 d |
| palladium-99 | 46 | −82.183 | 21.4 min |

*The steps.* From niobium to molybdenum $-82.335 - (-85.970) = 3.63$ MeV come out. The next steps give 1.36 and 0.30 MeV. Then ruthenium is reached. One more step to rhodium would cost 2.04 MeV, so it does not come. From the other side the steps give 3.40 and 2.04 MeV.

*Look back.* Both sides end at ruthenium. It is the only nuclide with mass number 99 that lasts. The last steps are the smallest, and they are also the slowest: seconds, then days, then 200,000 years.
:::

::: figure fig:nls-mass-99 {fig=p10-02-parabola-of-mass-99 width=1 interactive=parabola-of-mass-99}
The valley cut across at mass number 99. Each point is a measured mass excess [@wang2021b]. The curve is a parabola through the points, a model.
:::

Why a parabola? Two parts of the energy depend on the share of protons. The push grows with the square of their number. And the two ladders cost the more, the more unequal they are, again with a square. A sum of two such squares is a parabola. It has one bottom.

The map says the same. For every odd mass number the table has *at most one* nuclide that lasts. There are 244 stable nuclides, and not one pair of isobars among them with an odd mass number.

How good is the rule? Take the nuclide with the lowest mass for each mass number, and compare all first ways in the table. Only five nuclides go away from this bottom, and each of the five stands one square beside it: chlorine-36, potassium-40, silver-108, promethium-146 and americium-242. You will meet potassium-40 in a moment. All five have odd numbers of protons and of neutrons, and @sec:nls-pairs explains them.

## Unstable is not broken {#sec:nls-not-broken}

What is wrong with technetium-99? Nothing. Its particles are held with 8.61 MeV each, more than those of lead-208, which lasts. It has a lower neighbour, and that is all.

::: figure fig:nls-three-hills {fig=p10-02-three-hills-and-a-valley width=1}
Three balls. The first lies at the bottom of the valley. The second lies on a slope and rolls. The third lies in a hollow high up: a lower place exists, but there is a wall in between. All three balls are whole.
:::

The third ball is the one to remember. A lower place exists, and still nothing happens for a long time. In this chapter the way down can be long because the step is small, as for technetium, or because a wall stands in between, as in @sec:nls-wall.

## The other side: two ways back {#sec:nls-other-side}

To the left of the band a nucleus has a proton too many. This proton must become a neutron, and a positive charge must go. There are two ways.

*The positron.* The nucleus sends out a positron, β⁺, the counterpart of the electron with a positive charge (@sec:dec-three-kinds). This way has a price. Count the electrons: the daughter atom has one fewer than the mother. So one electron is left over, and one positron has been made. These are two electron masses, 1.022 MeV:

$$Q_{\beta^+} = (m_\mathrm{mother} - m_\mathrm{daughter})\,c^2 - \qty{1.022}{}\ \mathrm{MeV}.$$

*The capture.* The nucleus can also take in one of its own electrons. Nothing must be made then but a neutrino, and the mother needs only to be heavier than the daughter.

::: definition def:nls-electron-capture (Electron capture) {lean="none: a definition"}
In **electron capture** a nucleus takes in an electron of its own atom, mostly from the inner shell. A proton becomes a neutron, and a neutrino leaves:
$$^{7}_{4}\mathrm{Be} + \mathrm{e}^- \longrightarrow {}^{7}_{3}\mathrm{Li} + \nu .$$
:::

::: figure fig:nls-capture {fig=p10-02-a-nucleus-takes-an-electron width=1}
Electron capture. Left, an electron of the inner shell is taken in. Right, an outer electron falls into the empty place, and an X-ray leaves. The drawing is not to scale.
:::

How can one see it, if only a neutrino flies off? By what comes after. The inner shell has a gap, and an outer electron falls into it. The atom sends out an X-ray, and its energy is that of the *daughter* element. Luis Alvarez reported the first capture in 1937, in vanadium-48 [@wikipediaelectroncapture2026].

This is a point where nucleus and chemistry touch. The nucleus takes what the electron shell offers.

Beryllium-7 and lithium-7 differ by 0.862 MeV. This is less than 1.022 MeV, so the positron way is closed, and capture is the only one. If more than 1.022 MeV are there, both ways are open, and the tables print them together. On our map both are violet.

## Potassium goes both ways {#sec:nls-both-ways}

::: example ex:nls-potassium (Two daughters of one mother)
*The question.* Potassium-40 lies between argon-40 and calcium-40. Where does it go?

*The numbers.* The mass excesses are −35.040 MeV for argon, −33.535 MeV for potassium and −34.846 MeV for calcium.

*The steps.* Potassium lies above both. To calcium it is $-33.535 + 34.846 = 1.31$ MeV, on the blue way. To argon it is $-33.535 + 35.040 = 1.50$ MeV (from the unrounded masses), on the violet one.

*What is measured.* Of 100 nuclei 89 become calcium and 11 become argon [@iaealivechart2026]. The half-life is 1.25 billion years.

*Look back.* The *larger* step has the *smaller* share. So $Q$ tells which ways are open, and it does not tell how fast each of them is. That has other reasons, and they lie inside the nuclei.
:::

::: figure fig:nls-potassium {fig=p10-02-potassium-goes-both-ways width=1}
Three isobars with mass number 40. Potassium-40 lies highest and has a way down on either side. The numbers beside the arrows are shares and energies.
:::

This decay has left a trace that you can breathe. The air is nearly one percent argon, and 99.6 percent of it is argon-40. Nearly all of it was once potassium in the rock of the Earth [@wikipediaargon2026]. In Chapter 3 the same decay becomes a clock.

There is one more thing in the figure. Calcium-40 lies *above* argon-40, by 0.19 MeV. To get there, it would have to change two protons at once, for the way over potassium goes uphill. Nobody has seen it, and the table calls calcium-40 stable. It is the third ball.

## Why your neutrons stay {#sec:nls-neutrons-stay}

A free neutron is heavier than a hydrogen atom by 0.782 MeV. So it changes, with a half-life of 614 seconds. Your body is full of neutrons. Why do they not all become protons?

Because a neutron in a nucleus is not free. Look at helium-4. If one of its neutrons became a proton, the result would be lithium-4, with three protons and one neutron. The new proton would find the low seats taken. The masses say that this costs 22.9 MeV. The 0.78 MeV are far too little to pay for it.

So the question is never "is the neutron heavier than the proton?". It is "is this *nucleus* heavier than its neighbour?". The balance weighs whole atoms, and their masses hold the answer.

::: check chk:nls-which-way
::: figure fig:nls-check-way {fig=p10-02-check-which-way width=1}
Isobars with mass number 61. One point is marked.
:::

1. Read off @fig:nls-check-way which nuclide with mass number 61 lasts.
2. Which way does the marked nuclide go? Name the daughter.
3. The mass excesses of copper-61 and nickel-61 are −61.984 and −64.222 MeV. Is the way with a positron open? How much energy is left for the particles then?
4. Tritium, hydrogen-3, has the mass excess 14.950 MeV and helium-3 has 14.931 MeV. Which of the two lasts? How large is the step, compared with that of copper-61?
:::

*A look back.* Isobars form a valley, and you see it when you plot the mass excess. From the right side a nucleus goes by β⁻, from the left by β⁺ or capture. The condition is a heavier mother. A lower neighbour means "it can", not "it does so at once". All these steps keep the mass number. In the heaviest nuclei there is another way out.
