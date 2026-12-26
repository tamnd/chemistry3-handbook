---
title: The Middle Does Not Move
---

Two above, three below. But how far above, and how far below? And above and below *what*?

## First up, then apart {#sec:cfs-up-then-apart}

The six charges push every electron of the metal, in each of the five clouds. So the energy of all five goes up. It would be wrong to draw the lower shelf below the level of the free ion.

To keep the two effects apart, think of the visit in two steps. In the first step you spread the six charges evenly over a ball with the metal in the middle. A ball has no directions, so the five clouds stay equal, and all of them go up together. In the second step you gather the charge into six points on the axes. Only now do the levels go apart.

::: figure fig:cfs-ball {fig=i2-04-ball-of-charge width=1}
The way from the free ion to the octahedron, in two steps. First all five levels rise together. Then two go up and three go down, about the height that they had before. The first step is far larger than the second and is not drawn to scale.
:::

How large is the first step? With points of charge we can compute it with @law:bon-coulomb. An electron near the nucleus and six charges of 1−, each 205 pm away:

$$6 \times \qty{1389.35}{kJ/mol} \times \frac{\qty{100}{pm}}{\qty{205}{pm}} = \qty{4066}{kJ/mol}.$$

And the distance between the shelves is 102 kJ/mol for nickel with six water. That is a fortieth. (The two numbers do not fully belong together. The first is for charges of 1−, and a water molecule has no charge as a whole. We come back to this.) From here on we look only at the second step, and we count from the height of the five equal levels on the ball. This height is our zero.

## Why the mean stays {#sec:cfs-mean-stays}

In the second step nothing was brought in. The same six charges stand at the same distance. They have only been pushed together in six places. What does the *sum* of the five energies do?

::: derivation der:cfs-two-parts-of-energy (Two parts of the energy) {lean="none: a sum of five known functions and a rule about a round charge"}
*Step 1: five clouds make a ball.* Put one electron into each of the five orbitals and add the clouds. The sum has no lobes and no gaps. It is the same in every direction. You can test it with the share that each cloud has in a direction, in a scale on which all five together have 1:

| Direction | $z^2$ | $x^2-y^2$ | $xy$ | $xz$ | $yz$ | Sum |
| --- | --- | --- | --- | --- | --- | --- |
| along z | 1 | 0 | 0 | 0 | 0 | 1 |
| along x | 1/4 | 3/4 | 0 | 0 | 0 | 1 |
| between x and y | 1/4 | 0 | 3/4 | 0 | 0 | 1 |
| to a corner of a cube | 0 | 0 | 1/3 | 1/3 | 1/3 | 1 |

*Step 2: a ball does not care where the charge sits.* The energy between a round cloud and one point of charge depends only on the distance of the point. So the round sum of the five clouds has the same energy with six charges on the axes as with the same six charges spread over the ball.

*Step 3: so the sum stays.* The five energies may go apart, but their sum is what it was, and so is their mean. What two orbitals gain, the other three must lose.

*Step 4: how far.* Call the distance between the shelves $\Delta_\mathrm{o}$. Let the two go up by $a$ and the three go down by $b$. Then

$$2a = 3b \qquad\text{and}\qquad a + b = \Delta_\mathrm{o}.$$

From the first, $a = 1.5\,b$. Then $2.5\,b = \Delta_\mathrm{o}$, so $b = 0.4\,\Delta_\mathrm{o}$ and $a = 0.6\,\Delta_\mathrm{o}$.
:::

::: figure fig:cfs-balance {fig=i2-04-why-the-mean-stays width=1}
A beam that stays level. Two equal weights hang at arm 3, and three hang at arm 2. Two times three is three times two. If the arms were equal, the beam would tip.
:::

You could also have guessed it from the beam. The side with fewer orbitals has to go further.

::: law law:cfs-mean-stays (The mean stays) {lean="none: a sum of five known functions, see the derivation"}
When charges at a fixed distance are gathered from a ball into points, the five d levels go apart and their mean does not move. For six charges on the axes:

$$2 \times (+\qty{0.6}{}\,\Delta_\mathrm{o}) + 3 \times (\qty{-0.4}{}\,\Delta_\mathrm{o}) = 0.$$
:::

::: definition def:cfs-crystal-field-splitting (Crystal field splitting) {lean="none: a name for a measured energy difference"}
The neighbours of a metal ion give its d orbitals different energies. This is called **crystal field splitting**. The distance between the two shelves of an octahedron is the gap $\Delta_\mathrm{o}$. The small o stands for octahedron.
:::

In older books the same gap is called 10 Dq. It is the same number, and we shall not use this name again.

::: figure fig:cfs-two-up {fig=i2-04-two-up-three-down width=1}
The picture that you will draw a hundred times. Two short lines above, three below, and a broken line for the mean. On the mean itself there is no orbital.
:::

What is split here? A *set* of five equal orbitals has become two sets. No single orbital has been cut. There were five before and there are five after.

## Put electrons in {#sec:cfs-add-electrons}

An electron on the lower shelf has $-0.4\,\Delta_\mathrm{o}$, and one on the upper shelf has $+0.6\,\Delta_\mathrm{o}$. To find the energy of some electrons, add.

::: figure fig:cfs-add {fig=i2-04-add-the-electrons width=1}
One, two and three d electrons on the lower shelf. Each has its own orbital. The sums are in units of the gap.
:::

::: example ex:cfs-energy-of-d3 (Three electrons of chromium)
*The question.* The ion $\ce{[Cr(H2O)6]^3+}$ has a gap of $\qty{17400}{cm^-1}$ [@libretextscrystalfield2022]. By how much do its d electrons lie below the mean?

*Count.* Chromium(III) is d³. Three electrons, three places below: each gets one.

*Add.* $3 \times (-0.4) = -1.2$ gaps.

*In numbers.* $1.2 \times 17{,}400 = \qty{20880}{cm^-1}$, and $20.88 \times 11.96 = 250$ kJ/mol.

*What does it say?* The ion lies 250 kJ/mol lower than it would if its three electrons were spread evenly over all five orbitals. Two different things are easily mixed up here. The *gap* is 208 kJ/mol. The *gain* of the three electrons is 250.
:::

With one, two or three electrons there is no doubt where they go. With four there is a question. The fourth could go to the upper shelf, which costs a gap. Or it could join another one below, which costs something too, because two electrons in one orbital push each other. Which is cheaper? That depends on the size of the gap, and Chapter 6 is about nothing else.

## Is the gap large? {#sec:cfs-how-large}

::: figure fig:cfs-units {fig=i2-04-gap-in-three-units width=1}
Six gaps on one ruler with three scales. The scale in nm runs the other way and is not even. The coloured band shows visible light: red light has little energy, violet has much. Gaps from two teaching pages [@libretextscrystalfield2022; @libretextslancashire2023].
:::

This ruler shows by itself why complexes have colours. The gaps of @fig:cfs-units lie in the middle of the visible light, or a little beside it. It is a lucky accident for the eye. If all gaps were three times as large, these ions would be colourless and nobody would have made the salts of Chapter 1 for their beauty.

::: example ex:cfs-how-big-is-it (Titanium, with one electron)
*The question.* $\ce{[Ti(H2O)6]^3+}$ has a gap of $\qty{20300}{cm^-1}$ [@libretextscrystalfield2022]. How large is this beside a chemical bond?

*In kJ/mol.* $20.3 \times 11.96 = 243$ kJ/mol.

*In light.* $10^7/20300 = 493$ nm. This is blue-green light.

*Beside a bond.* To split a mole of $\ce{Cl2}$ into atoms takes 243 kJ. So the gap is as large as a bond, although not a strong one. Beside the heat that is set free when a metal ion with charge 2+ and two chloride ions go from the gas into water, between 2300 and 2900 kJ/mol, it is small (@fig:cfs-holds).

*Remember both.* Large enough for light, and small beside what holds the ligands.
:::

## The closer, the larger {#sec:cfs-fifth-power}

What makes a gap large or small? In the model there are only two screws: the charge of the points and their distance. With the double charge the gap is doubled. The distance does much more.

::: figure fig:cfs-come-near {fig=i2-04-charges-come-near width=1 interactive=charges-come-near}
Six charges come closer to a nickel ion. The last gap, at 205 pm, is the measured one for six water. The others are computed from it with the fifth power of the distance.
:::

The gap goes with $1/R^5$. At half the distance it is $2^5 = 32$ times as large. The common push of @fig:cfs-ball goes only with $1/R$. Why so different? For the gap it does not matter how strongly a charge pushes the ion as a whole. It matters how much *more* it pushes the lobe in front of it than the lobe beside it. From far away the two lobes look nearly the same, and the difference dies out quickly.

::: remark rem:cfs-with-an-integral (For readers who like integrals)
For six points with the charge $-ze$ the sum over all places of the electron gives
$$\Delta_\mathrm{o} = \frac{5}{3}\,\frac{z e^2}{4\pi\varepsilon_0}\,\frac{\langle r^4\rangle}{R^5}.$$
Here $\langle r^4\rangle$ is the mean of the fourth power of the distance between electron and nucleus. A cloud that is only a little larger has a much larger gap. You do not need this formula anywhere in the volume, but it shows where the fifth power comes from: four powers belong to the cloud, and all together must have the unit of $1/R$.
:::

::: example ex:cfs-one-percent (One percent of distance)
*The question.* The distance becomes 1 percent shorter. What does the gap do?

*By the fifth power.* $1/0.99^5 = 1.052$. The gap grows by about 5 percent.

*For nickel with water.* $1.052 \times 8500 = 8940$, so $\qty{440}{cm^-1}$ more, for only 2 pm. A gap is a ruler with a strong magnifying glass.
:::

::: figure fig:cfs-check-d2 {fig=i2-04-check-energy-of-d2 width=1}
For @chk:cfs-d2. Two electrons, laid in three ways.
:::

::: check chk:cfs-d2
@fig:cfs-check-d2 has two d electrons in three arrangements.

1. What is the energy of P, Q and R in units of the gap?
2. Which one is the ground state?
3. How much light energy, in gaps, takes the ion from P to Q?
4. A friend draws the two shelves with $+0.5$ and $-0.5$. What does her sum of the five give, and what is wrong with it?
:::
