---
title: What Makes the Valley?
---

Ninety-two protons sit together in a nucleus of uranium. All of them are positive, and all of them push each other away. Nothing in chemistry holds such a crowd. *What holds it, and why must there be more neutrons than protons?*

## One force for neighbours, one for all {#sec:nls-two-forces}

Two forces act in a nucleus.

*The electric push* acts between protons only. It becomes weaker with the distance, but it never stops. A proton at the edge feels every other proton.

*The strong force* pulls. It acts between all particles in the nucleus, proton or neutron alike. It is far stronger than the electric push, but it is short. At a distance of 2.5 fm nearly nothing is left of it [@wikipedianuclearforce2026]. One femtometre, fm, is $10^{-15}$ m, a hundred-thousandth of the width of an atom.

::: figure fig:nls-two-forces {fig=p10-02-two-forces width=1}
A cut through a heavy nucleus, not to scale. Left, the strong force: the marked particle is held by its neighbours only. Right, the electric push: the same proton is pushed by every other proton.
:::

Now compare sizes. The charge of a uranium nucleus fills a ball with a radius of 7.6 fm. So a proton at one side does not feel the *pull* of the particles at the other side. It does feel the *push* of the protons there.

Count the pushes. In helium there are two protons and one pair. In iron there are 26 protons and $26 \times 25/2 = 325$ pairs. In uranium there are 92 protons and 4186 pairs. The number of particles has grown from iron to uranium by a factor of 4, and the number of pushes by a factor of 13.

::: example ex:nls-push-inside (How hard do the protons push?)
*What we want.* The electric energy inside a nucleus, for each of its particles.

*The model.* Take the charge as spread evenly over a ball of radius $R$. Two unit charges at the distance $r$ have the energy $1.44\ \mathrm{MeV\,fm}/r$. For two points anywhere in the ball the mean of $1/r$ is $1.2/R$. So

$$E_\mathrm{C} = \frac{Z(Z-1)}{2} \times \frac{\qty{1.2}{} \times \qty{1.44}{}\ \mathrm{MeV\,fm}}{R}.$$

*The numbers.* The radius follows from measured charge radii [@iaealivechart2026].

| Nucleus | $R$, fm | Pairs of protons | $E_\mathrm{C}$, MeV | for each particle, MeV |
| :--- | ---: | ---: | ---: | ---: |
| helium-4 | 2.16 | 1 | 0.80 | 0.20 |
| calcium-40 | 4.49 | 190 | 73 | 1.8 |
| iron-56 | 4.83 | 325 | 116 | 2.1 |
| tin-120 | 6.01 | 1225 | 352 | 2.9 |
| lead-208 | 7.10 | 3321 | 808 | 3.9 |
| uranium-238 | 7.56 | 4186 | 957 | 4.0 |

*Look back.* The push for each particle grows twentyfold from helium to uranium. The pull for each particle cannot grow like this, because the number of neighbours has a limit. Around a ball there is room for about twelve others. *So a nucleus cannot become as large as it likes.* This is a model: a real nucleus has no sharp edge.
:::

## Neutrons as spacers {#sec:nls-spacers}

A neutron brings pull and no push. It also sets the protons further apart. That is why the heavy nuclei need it.

::: figure fig:nls-spacers {fig=p10-02-neutrons-as-spacers width=1}
The same twenty protons, once with 20 neutrons and once with 28. The balls are drawn at one size. In the second nucleus the protons have more neighbours that pull, and a longer way to the next proton.
:::

Then why not take neutrons only? No push at all, and all pull! But such nuclei are not there. A single neutron outside a nucleus becomes a proton, with a half-life of 614 seconds [@iaealivechart2026]. And a nucleus that has far too many neutrons turns some of them into protons. Something must *punish* a crowd of one kind.

It is the rule that you know from electrons. Two particles of one kind can share a level only with opposite spins (@law:orb-spin-pair). Neutrons follow this rule, and protons follow it. But a proton and a neutron are different, and neither takes the seat of the other. So a nucleus has two ladders, one for each kind.

::: figure fig:nls-two-ladders {fig=p10-02-two-ladders width=1}
A model of the two ladders, with invented steps. Left, 8 protons and 8 neutrons: both ladders are filled to one height. In the middle, 6 and 10: the upper neutrons sit high, and one of them can fall to a free seat among the protons. Right, a heavy nucleus: the push lifts the whole ladder of the protons.
:::

Take away two protons and put in two neutrons. The new neutrons find the low seats taken and must sit high. A nucleus with equal ladders lies lower. If one ladder is filled higher than the other, a particle can change its kind and take a lower seat. This is what the blue and the violet squares do.

## Why the band bends {#sec:nls-band-bends}

With small numbers the push hardly matters. The two ladders stand at one height, and the best nucleus has as many neutrons as protons: helium-4, carbon-12, oxygen-16. The last nuclide that lasts with equal numbers is calcium-40.

In a heavy nucleus every proton sits in the push of all the others. The whole ladder of the protons moves up. To have both ladders filled to one height, there must be fewer protons than neutrons. So the band leaves the line of equal numbers and turns to the neutrons.

::: figure fig:nls-band-bends {fig=p10-02-band-that-bends width=1}
Neutrons for each proton, for the 244 nuclides that last [@iaealivechart2026] and, as open points, for thorium-232, uranium-235 and uranium-238. The line of equal numbers is dashed.
:::

| Nuclide | Protons | Neutrons | Neutrons for each proton |
| :--- | ---: | ---: | ---: |
| calcium-40 | 20 | 20 | 1.00 |
| iron-56 | 26 | 30 | 1.15 |
| tin-120 | 50 | 70 | 1.40 |
| lead-208 | 82 | 126 | 1.54 |
| uranium-238 | 92 | 146 | 1.59 |

::: definition def:nls-valley-of-stability (Valley of stability) {lean="none: a definition"}
Take the energy of a nucleus as a height, and compare nuclei with the same mass number. The nuclides that last lie at the bottom, and to both sides the ground rises. The long narrow bottom, from hydrogen to lead, is called the **valley of stability**.
:::

A nucleus on a slope can roll down. It then changes its kind of particles and keeps their number. So it moves on the map along the slope of its isobars, one square at a time:

- *too many neutrons*, right of the band: a neutron becomes a proton, and the step goes up and to the left;
- *too many protons*, left of the band: a proton becomes a neutron, and the step goes down and to the right.

How do you know the side? Compare the ratio of neutrons to protons with that of the band at the same height. For the light elements up to calcium the band stands near 1.0 to 1.2. At 50 protons it stands near 1.4.

::: check chk:nls-which-side
::: figure fig:nls-check-side {fig=p10-02-check-which-side width=1}
Four nuclides beside or on the band. The axes tell their protons and neutrons.
:::

1. Which of the four points in @fig:nls-check-side lie on the band, which on its right, and which on its left?
2. Say for each point beside the band what one of its particles becomes, and where the step goes.
3. Oxygen-15 and oxygen-19 both change. Which one goes the blue way?
4. The band bends to the neutrons. A learner says: "Heavy nuclei need more neutrons because neutrons are heavier." What is the better reason?
:::

*A look back.* The strong force holds neighbours. The electric push reaches everyone, and it grows with the number of pairs. Neutrons help to hold, but each kind has its own ladder, and a crowd of one kind sits high. The balance is a valley, and it bends. So far "low" and "high" are words. Next we measure them, with a balance.
