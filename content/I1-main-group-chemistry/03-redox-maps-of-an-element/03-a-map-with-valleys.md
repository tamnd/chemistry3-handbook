---
title: A map with valleys
---

In the mountains you do not carry a list of slopes. You carry a map with heights, and the slopes are in it. Latimer's line is a list of slopes. What are the heights?

## Height is an energy {#sec:fro-height}

Put the element itself at height zero. That is the pure element: a metal, a gas, a crystal of iodine. Now ask for each species what it costs to make it from the element, in water of one fixed pH. The answer is a Gibbs energy. Divide it by the number of atoms and by $F$, and it is in volts.

::: definition def:fro-frost-diagram (Frost diagram) {lean="none: a definition, with nothing to prove"}
A **Frost diagram** has the oxidation number $z$ on the axis to the right. The height of a species is the Gibbs energy of making it from the element, for one atom of the element, divided by $F$:
$$ h = \frac{\Delta G^\circ}{F}. $$ {#eq:fro-height}
The element has $z = 0$ and $h = 0$. If $E^\circ$ is the reduction potential from the species to the element, then $h = zE^\circ$. The map holds for one pH.
:::

One volt of height is $F \times \qty{1}{V} = \qty{96.5}{kJ}$ for each mole of atoms. We call the drawing a map in this chapter, since that is how we use it.

You can build the map of chlorine from the line of Latimer, step by step, as in @fig:fro-height-is-energy. Start at $\ce{Cl2}$, height 0. The step to $\ce{HClO}$ has 1.630 V and one electron. Going *up* the stairs costs this energy, so $\ce{HClO}$ stands at +1.630. The step from $\ce{Cl2}$ to $\ce{Cl-}$ goes the other way. It gives 1.360 V, so $\ce{Cl-}$ stands at −1.360. From $\ce{HClO}$ to $\ce{HClO2}$ there are two electrons at 1.673 V. Add $2 \times 1.673$ and you are at 4.976.

::: figure fig:fro-height-is-energy {fig=i1-03-height-is-energy width=0.95}
From potentials to heights, for the three lowest species of chlorine in acid. Each step to the right is one electron less on the atom.
:::

@fig:fro-chlorine-acid is the whole map. The table has its heights, and those in base, which we need in the next section.

::: figure fig:fro-chlorine-acid {fig=i1-03-frost-chlorine-acid width=1 interactive=build-the-map}
The Frost map of chlorine at pH 0. The number beside each piece is its potential in volts, taken from Latimer's line. On the site you set the points one by one.
:::

| $z$ | In acid | $h$ (V) | In base | $h$ (V) |
| --: | --- | --: | --- | --: |
| −1 | $\ce{Cl-}$ | −1.360 | $\ce{Cl-}$ | −1.360 |
| 0 | $\ce{Cl2}$ | 0 | $\ce{Cl2}$ | 0 |
| +1 | $\ce{HClO}$ | 1.630 | $\ce{ClO-}$ | 0.420 |
| +3 | $\ce{HClO2}$ | 4.976 | $\ce{ClO2-}$ | 1.782 |
| +5 | $\ce{ClO3-}$ | 7.291 | $\ce{ClO3-}$ | 2.323 |
| +7 | $\ce{ClO4-}$ | 9.742 | $\ce{ClO4-}$ | 3.119 |

## The slope is the potential {#sec:fro-slope}

Take two species on the map. Between them lies a straight line. It rises by the difference of the heights and runs by the difference of the oxidation numbers, and this second difference is the number of electrons. Energy for each electron, divided by $F$, is a potential. So
$$ E^\circ = \frac{h_2 - h_1}{z_2 - z_1}. $$ {#eq:fro-slope}

The slope between *any* two points is the potential of the step between them, whether they are neighbours or not. The rule of the skipped step is nothing else than this. Go from one point to another over three hills or in a straight line: the rise is the same. A long piece of the way counts more than a short one, and "long" means many electrons.

::: figure fig:fro-slope {fig=i1-03-slope-is-potential width=0.95}
Two pieces from the map of nitrogen in acid. The steep one has 1.769 V, the flat one 0.928 V. The triangle shows how to read a slope.
:::

A steep rise to the right, as in @fig:fro-slope on the left, means that the upper species pulls electrons in strongly. It has far to fall. A piece that falls to the right means the opposite. There the *lower* number gives its electrons away with ease, as most metals do in acid.

## A hill falls apart {#sec:fro-hills}

Now the map pays back the work. Look at the oxygen in @fig:fro-oxygen-map. The point of hydrogen peroxide stands above the straight line between $\ce{O2}$ and water. Half a mole of oxygen atoms up at $\ce{O2}$ and half a mole down at water have, together, the energy of the point in the middle of the line. So peroxide has more energy than the two others in the right mixture, and it can fall down to them.

::: figure fig:fro-oxygen-map {fig=i1-03-oxygen-map width=1}
Oxygen in acid (left) and in base (right). The thin line joins the two ends, and the dark arrow is the way down for the species in the middle.
:::

::: example ex:fro-peroxide (How far down is it?)
In acid $\ce{H2O2}$ is at −0.695 V and water at −2.458. The straight line from $\ce{O2}$ to water passes $z = -1$ at half of it, −1.229. The point is higher by
$$ \qty{-0.695}{} - (\qty{-1.229}{}) = \qty{0.534}{V}, $$
and this is 51.5 kJ for a mole of oxygen atoms. One mole of $\ce{H2O2}$ has two, so 103 kJ. From the potentials you get the same: $1.763 - 0.695 = \qty{1.068}{V}$ for two electrons that serve two molecules, and $\qty{1.068}{V} \times F = \qty{103}{kJ/mol}$.
:::

The straight line works for any three species, also when the one in the middle is not half-way.

:::: derivation der:fro-line (Why the straight line) {lean="none: a weighted mean, in words"}
Let one atom at $z$ turn into a share $s$ at a higher number $z_2$ and a share $1 - s$ at a lower number $z_1$. No electron is lost, so the mean oxidation number stays:
$$ s\,z_2 + (1 - s)\,z_1 = z. $$
The height of the mixture is the same mean of the heights, $s\,h_2 + (1 - s)\,h_1$. Both means have the same weights, so the mixture lies on the straight line between the two points, above the place $z$ on the axis. The energy that comes out is the height of the point over this line, times $F$.
::::

::: law law:fro-convexity (Hill or valley) {lean="none: a rule from the derivation, with its limits in the text"}
A species whose point lies *above* the straight line between two others can disproportionate into them. If it lies *below* the line, the two others can react and make it. This holds for standard conditions and for the pH of the map. It says nothing about the time that it takes.
:::

@fig:fro-hill-or-valley has the picture to remember.

::: figure fig:fro-hill-or-valley {fig=i1-03-hill-or-valley width=1}
A ball on a hill can roll down on both sides. In a valley two balls come together. A species that falls apart must go to *both* sides at once, or the electrons do not come out even. One of its two neighbours may even stand higher, as for $\ce{NO}$. A hill means above the line between the two.
:::

There is a limit to the picture. A ball rolls to one side. Atoms cannot do this: whatever one of them gives, another one must take.

::: example ex:fro-nitrogen (Seven forms of nitrogen)
The Gibbs energies give the heights of nitrogen in acid: $\ce{NH4+}$ −0.82, $\ce{N2H5+}$ +0.43, $\ce{N2}$ 0, $\ce{N2O}$ 1.77, $\ce{NO}$ 3.36, $\ce{HNO2}$ 4.39 and $\ce{NO3-}$ 6.25 V. Take $\ce{NO}$ at +2. Its neighbours stand at +1 and +3, so the line passes half-way at $(1.77 + 4.39)/2 = 3.08$. The point is at 3.36, higher by 0.28 V. So $\ce{NO}$ is on a hill.
:::

Do this for each point in @fig:fro-nitrogen-map, and one species stands out. $\ce{N2}$ is a deep valley. All other points between the two ends stand on hills. So it is no wonder that most of the nitrogen of the Earth's air is $\ce{N2}$. But $\ce{NO}$ and $\ce{N2O}$ are real gases, and one can buy them in steel bottles. We will need a second idea for that.

::: figure fig:fro-nitrogen-map {fig=i1-03-nitrogen-map width=1}
Nitrogen at pH 0. The heights are those of @ex:fro-nitrogen.
:::

## Stable against what? {#sec:fro-against-what}

Manganese(III) oxide, $\ce{Mn2O3}$, is a black solid. Is it stable in acid? @fig:fro-two-lines gives two answers.

::: figure fig:fro-two-lines {fig=i1-03-one-point-two-lines width=1}
A part of the map of manganese in acid. The point of Mn₂O₃ is above one straight line and below the other.
:::

Against $\ce{Mn^2+}$ and $\ce{MnO2}$ it is on a hill, 0.26 V over their line. In acid it falls apart into these two. Against $\ce{Mn^2+}$ and $\ce{MnO4-}$ it is in a valley, 0.03 V under the line. So it does not fall apart into *that* pair. Both statements are true, and the word "stable" by itself has no meaning here. Say each time against what.

The same care is needed for the lowest point of a map.

::: misconception mis:fro-lowest (The lowest point is the most stable substance)
*"In acid $\ce{Fe^2+}$ is lowest on the map of iron. So $\ce{Fe^2+}$ is the most stable form of iron."* Many textbooks say it like this, and two chemists showed in 2021 why it is wrong [@dutton2021].

The height counts the energy with electrons that come from *hydrogen*, since the zero of all potentials is the hydrogen electrode. Take another partner and the whole map tilts. In @fig:fro-lowest the electrons go to the oxygen of the air. Now $\ce{Fe^3+}$ is lowest. The lowest point tells you where an element ends up with *one* partner at *one* pH. What does not change with the partner is hill and valley, because a tilt keeps every straight line straight. That is why @law:fro-convexity is the safer tool (@sec:fro-hills).
:::

::: figure fig:fro-lowest {fig=i1-03-misconception-lowest-is-best width=1}
Iron at pH 0. Left, the usual map, with hydrogen as the partner. Right, the same three species when the electrons go to oxygen, which makes water with them. The lowest point has moved. The bend at Fe²⁺ has not changed.
:::

::: figure fig:fro-who-falls-apart {fig=i1-03-check-who-falls-apart width=0.85}
For the check: the map of an invented element X.
:::

::: check chk:a-map-with-valleys
1. Which two species in @fig:fro-who-falls-apart fall apart into their neighbours?
2. Read the potential from $\ce{X^2+}$ to X from the figure.
3. For which species does the map say nothing about disproportionation, and why?
4. A classmate turns the axis round and draws +7 on the left. Does a hill become a valley? What happens to the sign of a slope?
:::

On the map of chlorine in acid, the element itself lies in a shallow valley. The line from $\ce{Cl-}$ to $\ce{HClO}$ passes 0.135 V above it. That fits the first section, where most of the chlorine in a strong solution stayed as it was. In base this valley is gone.
