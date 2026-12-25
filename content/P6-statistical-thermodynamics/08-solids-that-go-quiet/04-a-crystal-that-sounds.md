---
title: A crystal that sounds
---

We need to know how many tones a crystal has below each frequency. That sounds like hard work: a piece of copper has some $10^{23}$ atoms. But you have done this count before.

## Points in an eighth of a ball {#sec:qui-points}

In Chapter 4 you put an atom into a box. Only waves with whole halves between the walls fit, so each state was a point with three whole numbers. The states below an energy filled an eighth of a ball (@der:mon-states-below).

Sound in a block obeys the same rule. A tone must fit between the faces of the crystal: $n_x$ half waves in one direction, $n_y$ and $n_z$ in the others. So each tone is a point of the same grid (@fig:qui-count-tones).

::: figure fig:qui-count-tones {fig=p6-08-count-the-tones width=1}
Each point is a tone, given by its half waves in three directions. All tones below a frequency lie inside an eighth of a ball. If you double the frequency, the ball has eight times as many points.
:::

There are two differences. In Chapter 4 the energy went with the *square* of the distance from the corner. For sound the frequency goes with the distance itself. And each wave comes in three kinds. The atoms can swing along the way of the wave, or across it in two directions.

::: law law:qui-tones (The number of tones) {lean="none: a volume in place of a count, good when the number is large"}
In a crystal with the volume $V$, in which sound has the speed $v_\mathrm{s}$, the number of tones up to the frequency $\nu$ is
$$ N_\mathrm{t}(\nu) = \frac{4\pi V\,\nu^3}{v_\mathrm{s}^3}. $$ {#eq:qui-tones}
It holds for long waves, which do not notice the single atoms.
:::

::: derivation der:qui-tones (The count) {lean="none: geometry, with the volume of a ball"}
1. Take a cube with the edge $L$. A wave with $n$ half waves along one edge has the wavelength $2L/n$, so its frequency is $v_\mathrm{s}n/(2L)$.
2. For a wave in any direction, $n$ is the distance of its point from the corner: $n^2 = n_x^2 + n_y^2 + n_z^2$.
3. The points up to $n$ fill an eighth of a ball, $\tfrac{\pi}{6}n^3$. With three kinds of waves there are $\tfrac{\pi}{2}n^3$ tones.
4. Put in $n = 2L\nu/v_\mathrm{s}$ and $V = L^3$: the number is $\tfrac{\pi}{2}\times8V\nu^3/v_\mathrm{s}^3$.
:::

The third power has nothing to do with copper. It is there because a crystal has three directions. A sheet of one layer would give a square, and a problem looks at one.

## Stop at 3N {#sec:qui-stop}

This count has no end, and the crystal has only $3N$ tones. Peter Debye cut the knot in 1912 [@wikipediadebyemodel2026]. He used the rule for long waves for *all* waves, and stopped when the count had reached $3N$ (@fig:qui-stop).

::: figure fig:qui-stop {fig=p6-08-stop-at-3n width=1}
The number of tones up to a frequency. It grows with the third power and stops when each atom has its three. The last frequency has a mark on the axis.
:::

::: definition def:qui-debye-temperature (The temperature of Debye) {lean="none: a definition, with nothing to prove"}
The highest frequency of the count is $\nu_\mathrm{D}$, with $N_\mathrm{t}(\nu_\mathrm{D}) = 3N$. As a temperature the step of this tone is the Debye temperature
$$ \theta_\mathrm{D} = \frac{h\nu_\mathrm{D}}{k} = \frac{h\,v_\mathrm{s}}{k}\left(\frac{3N}{4\pi V}\right)^{1/3}. $$ {#eq:qui-debye-temperature}
:::

This is the **Debye model**. Again one number stands for the whole solid. It belongs to the fastest tone, so it is larger than the one step $\theta_\mathrm{E}$ for the same solid. For copper it is 313 K where one step would be 236 K, both from the heat at 100 K.

And now something new is possible. The right side of @eq:qui-debye-temperature has the speed of sound and the number of atoms. There is no heat in it.

::: example ex:qui-sound (The heat of copper from its sound)
Copper has 8.93 g/cm³, so $N/V = \qty{8.46e28}{m^{-3}}$. How stiff it is was measured by squeezing and shearing it, and with sound [@ledbetter1974]. The two numbers give 4740 m/s for the wave that swings along its way and 2260 m/s for the two that swing across. A mean that counts tones, $3/v_\mathrm{s}^3 = 1/v_1^3 + 2/v_2^3$, gives $v_\mathrm{s}$ = 2540 m/s. Then
$$ \nu_\mathrm{D} = \qty{2540}{m/s}\times\left(\frac{3\times\qty{8.46e28}{m^{-3}}}{4\pi}\right)^{1/3} = \qty{6.9e12}{Hz}, $$
$$ \theta_\mathrm{D} = \frac{\qty{6.63e-34}{J.s}\times\qty{6.9e12}{Hz}}{\qty{1.38e-23}{J/K}} = \qty{332}{K}. $$

*Look back.* The heat of copper below 5 K gives 344.5 K [@nsrds1968]. The two numbers have different sources: one is a push and the other one a heat. They agree within 4 %. The stiffness was that of room temperature, and copper gets stiffer in the cold. So the true test would be a little better still. The shortest wave at $\nu_\mathrm{D}$ is 0.37 nm long, and that is shorter than two atoms side by side. There no wave can fail to notice the atoms. So we know where this model must be rough.
:::

## All tones at once {#sec:qui-all-tones}

The heat of the crystal is the sum over all tones, each with its own ladder. Because the tones lie so close, the sum is an area (@fig:qui-peak):
$$ C_V = 9R\left(\frac{T}{\theta_\mathrm{D}}\right)^3\int_0^{\theta_\mathrm{D}/T}\frac{x^4\,\mathrm{e}^x}{(\mathrm{e}^x-1)^2}\,\mathrm{d}x. $$ {#eq:qui-all-tones}

::: figure fig:qui-peak {fig=p6-08-one-peak-or-all-tones width=1}
How many tones have a frequency. Left: one step for all, a single peak. Right: the count grows with the square of the frequency and ends at an edge. Both have $3N$ tones in all.
:::

Nobody can write this area with simple functions. A program adds it up in a moment, and the table has what you need.

| $T/\theta$ | 0.05 | 0.1 | 0.2 | 0.25 | 0.3 | 0.4 | 0.5 | 0.7 | 1 | 2 |
| ------ | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| one step, $\theta_\mathrm{E}$ | 0.000 | 0.005 | 0.171 | 0.304 | 0.426 | 0.609 | 0.724 | 0.846 | 0.921 | 0.979 |
| all tones, $\theta_\mathrm{D}$ | 0.010 | 0.076 | 0.369 | 0.503 | 0.608 | 0.746 | 0.825 | 0.905 | 0.952 | 0.988 |

Table: The heat capacity in parts of $3R$, from @eq:qui-einstein and @eq:qui-all-tones.

## Only the ball of kT is awake {#sec:qui-ball}

In the cold there is a short way. Ask which tones are awake: roughly those with a step below $kT$. They fill a small ball inside the large one (@fig:qui-ball). Its radius goes with $T$, so the number of its points goes with $T^3$. Each of these tones carries about $kT$. So the energy goes with $T^4$, and the heat capacity with $T^3$. This is the whole reason.

::: figure fig:qui-ball {fig=p6-08-cold-means-few-tones width=1}
The tones of a crystal at three temperatures. The filled part has steps below $kT$. At a tenth of $\theta_\mathrm{D}$ it holds one tone of a thousand.
:::

::: law law:qui-t-cubed (The third power) {lean="none: the area of the full curve from zero to infinity; a problem finds the factor"}
For one mole of atoms and $T$ far below $\theta_\mathrm{D}$
$$ C_V = \frac{12\pi^4}{5}\,R\left(\frac{T}{\theta_\mathrm{D}}\right)^3 = \qty{1944}{J/(mol.K)}\left(\frac{T}{\theta_\mathrm{D}}\right)^3. $$ {#eq:qui-t-cubed}
At $T = \theta_\mathrm{D}/12$ it is 0.7 % too high, and at $\theta_\mathrm{D}/10$ 2.8 %.
:::

What P3 took from measurements is now a count. The entropy of the cold corner, which nobody can measure down to zero, follows from it too. It is a third of the heat capacity (@der:low-cube-law-third). For copper at 10 K the two parts together, atoms and electrons, make 0.023 J/(K mol) (@fig:qui-area).

::: figure fig:qui-area {fig=p6-08-area-from-zero width=1}
The entropy of copper below 10 K as an area under $C_p/T$ [@nsrds1968]. The lower part is from the electrons, the upper one from the atoms.
:::

::: example ex:qui-hundred-kelvin (Diamond at 100 K)
The heat of diamond at 25 °C is 6.115 J/(K mol) [@wagman1968], and this gives $\theta_\mathrm{D}$ = 1861 K, about 1860. How much heat does a diamond take at 100 K? A twelfth of 1860 K is 155 K, so the short law holds:
$$ C_V = \qty{1944}{J/(mol.K)}\times\left(\frac{100}{1860}\right)^3 = \qty{0.302}{J/(mol.K)}. $$
One step of 1300 K would give 0.0095, thirty times less. At 50 K the two numbers are 0.038 and 0.000 000 09.

*Look back.* This is a prediction and not a test. We did not find a measured table of cold diamond that is open to everybody, so we have no point to set beside it. For copper you have seen that the tones win.
:::

## Both models over the old points {#sec:qui-both}

Go back to the twelve lines of the opening.

::: example ex:qui-two-curves-one-table (Which model do the points choose?)
The best single step, 1296 K, misses the twelve points by 0.50 J/(K mol) in the mean. The best number for all tones, 1790 K, misses them by 0.61. So one step wins?

Look at the points one by one (@fig:qui-two-models), with 1860 K from the table of today. The five coldest points lie within 0.2 J/(K mol) of the curve for all tones. One step misses the coldest one by 0.7. From 480 K on it is the other way round. There the count of the tones is up to 2 J/(K mol) too low. The three hottest points lie above both curves.

*Look back.* Twelve points decide nothing when both curves have one free number and nearly the same shape. The models part below 200 K. There the author had no point. He had the better fit and the worse model, and both are honest.
:::

::: figure fig:qui-two-models {fig=p6-08-two-models-one-diamond width=1}
Left: the twelve points with one step of 1300 K and with all tones up to 1860 K. Right: the cold end of both curves, on a scale where each mark is ten times the one before. The two numbers are the heats at 100 K in J/(K mol), 0.302 from all tones and 0.0095 from one step.
:::

## Eleven numbers for eleven solids {#sec:qui-ten-numbers}

@fig:qui-theta-table has the Debye temperatures of eleven solids. For each one we took the heat at 100 K and asked which $\theta_\mathrm{D}$ gives it. Then the count predicts the heats at 200 and at 298 K.

::: figure fig:qui-theta-table {fig=p6-08-theta-of-ten-solids width=1}
Eleven solids with one number each, from the heat at 100 K. The bars show the measured heats at 200 K [@janaf1998], the marks the predictions of the count.
:::

For copper the count gives 23.6 at 298 K and the table has 24.4. The missing 0.7 is the difference between the two heat capacities (@rem:qui-cp-cv). For silicon it gives 17.1 at 200 K, and the table has 15.6. Silicon has two atoms in its smallest cell, and its tones are not spread like those of a long wave. Boron is a hard case here too. The count gives 6.5 at 200 K and 12.3 at 298 K, and the table has 6.0 and 11.3. This is a miss of up to 9 %, and with one step it was up to 62 %. So the number $\theta_\mathrm{D}$ depends a little on the temperature at which you take it. For copper it is 344 K below 5 K and 313 K at 100 K. A table of Debye temperatures should always say where they come from.

::: check chk:qui-one-hundredth
@fig:qui-check-hundredth has the curve for all tones on a scale with powers of ten. A crystal takes 0.50 J/(K mol) at 20 K, and $\theta_\mathrm{D}$ is far above. *(a)* How much does it take at 2 K? *(b)* Compute $\theta_\mathrm{D}$. *(c)* Your friend says: "At a tenth of the temperature a tenth of the heat." What did he forget?
:::

::: figure fig:qui-check-hundredth {fig=p6-08-check-one-hundredth width=1}
The heat of all tones on two scales of powers of ten. Read how far you go down when you go one mark to the left.
:::
