---
title: Where the Ladder Ends
---

The bands of iodine come closer and closer, and then they are gone. A row that ends is a gift. It tells how much energy a bond needs to break, and nobody has to break it.

## Steps that shrink to nothing {#sec:fcp-shrinking-steps}

The distance of two neighbours in the row is one step of the upper valley. From $v' = 18$ to 19 the step is 94.5 cm⁻¹. From 49 to 50 it is 31 cm⁻¹. Each step is smaller than the one before, by about 2 cm⁻¹ (@fig:fcp-steps).

::: figure fig:fcp-steps {fig=p5-08-steps-that-shrink-to-nothing width=1}
The ladder of the upper valley of iodine, from $v' = 0$ to its end. Computed from the constants of the tables. The levels from 18 to 50 are the ones that we see as bands. Above the end the two atoms are free.
:::

You know the reason (@law:vib-anharmonic). A real valley opens to the outside. High up, the bond swings far out, where the pull is weak, and the swing takes a longer time. A longer time means a smaller step. At the end the pull is gone. The swing out has no way back, and the step is zero.

Q1 went to the end of a ladder once, for $\ce{H2}$, from two numbers near the bottom (@sec:vib-last-rung). The result was 4 percent too high. For iodine we have thirty numbers, and they are near the *top*. This is a much better place to begin. The way is as old as the arrow: Raymond Birge and Hertha Sponer wrote about it in 1926, for molecules like ours [@birge1926].

## A line and its area {#sec:fcp-line-and-area}

Plot each step against the number of its upper level. The points in @fig:fcp-step-line fall on a straight line, as well as one can read them. Let the line go on to the right until it meets the axis.

::: figure fig:fcp-step-line {fig=p5-08-step-against-number width=1 interactive=step-against-number}
The 32 steps of the measured row, and the straight line through them. The shaded area on the right is the energy between the last band and the end of the ladder. In the moving picture you turn the line yourself.
:::

::: law law:fcp-end-of-the-ladder (The end of a ladder) {evidence=lab:fcp-last-step-of-iodine lean="none: a sum of steps, read as an area; the straight line is a finding and not a proof"}
If the steps of a ladder fall on a straight line against their number, the ladder ends where the line meets zero. The area under the line, from one level to this point, is the energy from that level to the end.
:::

Why an area? The energy from one level to a much higher one is the sum of all steps between them. Draw each step as a bar with the width 1. The sum of the bars is their area (@def:are-integral).

::: example ex:fcp-end-of-iodine (Where does the row of iodine end?)
*The line.* The best line through the 32 steps is
$$ \text{step} = \qty{132.5}{cm^{-1}} - \qty{2.041}{cm^{-1}} \times v', $$
where $v'$ is the number of the upper one of the two levels. It meets zero at $v' = 132.5/2.041 = 64.9$.

*The rest.* The last measured band is $v' = 50$, at 19,689 cm⁻¹. The next step belongs to $v' = 51$, and its bar begins at 50.5. There the line has the height 29.4 cm⁻¹. What is left is a triangle:
$$ \tfrac12 \times (\qty{64.9}{} - \qty{50.5}{}) \times \qty{29.4}{cm^{-1}} = \qty{212}{cm^{-1}}. $$

*The end.* $19{,}689 + 212 = 19{,}901$ cm⁻¹, which is light of 502.5 nm.

*Look back.* The triangle is only 1 percent of the whole. Even if the line were wrong by a third in this last part, the end would move by 70 cm⁻¹. This is the strength of the method: nearly everything is measured, and only the small rest is a guess.
:::

## Two atoms, and one of them is excited {#sec:fcp-two-atoms}

So 19,901 cm⁻¹ take an iodine molecule apart. That is 238 kJ/mol. But the tables of heat say that the bond of $\ce{I2}$ needs 149 kJ/mol. Who is wrong?

Nobody. The two numbers belong to two different ends. The *upper* valley does not end at two atoms in their lowest state. It ends at one atom in its lowest state and one that is excited (@fig:fcp-two-floors). An iodine atom has a second level, 7,603 cm⁻¹ above the lowest one [@sansonetti2005]. In both levels the atom has the same orbitals filled. The spin and the orbit of its one hole stand in another way to each other.

::: figure fig:fcp-two-floors {fig=p5-08-two-atoms-one-excited width=1}
The two valleys of iodine far out. The lower one ends at two atoms in the lowest state, the upper one at one atom in the lowest state and one with 7,603 cm⁻¹ more. The heights are to scale.
:::

::: example ex:fcp-bond-of-iodine (The bond of iodine)
*Take away what the excited atom keeps:*
$$ D_0 = \qty{19901}{} - \qty{7603}{} = \qty{12298}{cm^{-1}}. $$
*In the unit of the chemist:* 1 cm⁻¹ is 0.0119627 kJ/mol, so $D_0 = \qty{147.1}{kJ.mol^{-1}}$.

*Look back.* The tables of heat give 148.8 kJ/mol at 0 K [@janaf2026]. We are 1 percent too low. The true end of the row is at 20,044 cm⁻¹, and our line stops 143 cm⁻¹ before it. Near the end the steps do not follow the line any more. They get small more slowly, and the ladder has more levels than our 64. Levels up to $v' = 77$ have been measured [@huberherzberg2026].
:::

$D_0$ counts from the lowest *level*, not from the lowest point of the curve. This is right here, because the molecules begin in that level.

The same row gives the depth of the upper valley, too. Its floor lies 15,769 cm⁻¹ above the floor of the lower valley [@huberherzberg2026], and the lowest level of the lower valley is 107 cm⁻¹ above its floor. So with our end the depth is $19{,}901 + 107 - 15{,}769 = 4{,}239$ cm⁻¹, or 51 kJ/mol. With the true end it is 4,382 cm⁻¹. The electron that jumped has taken two thirds of the bond with it.

## After the end, a hill {#sec:fcp-after-the-end}

What happens to light with *more* energy than the end? The arrow goes up as before, and the electron jumps as before. But there is no level any more. The two nuclei fly apart and do not come back. What the light gave too much becomes speed, and speed may have any value. So each energy is possible, and the spectrum is smooth (@fig:fcp-after-the-end).

::: figure fig:fcp-after-the-end {fig=p5-08-after-the-end-a-hill width=1}
Iodine vapour from 520 to 480 nm. Measured [@saizlopez2004]. The bands end near 500 nm, and the spectrum goes on without steps. The dashed line is the end of the ladder.
:::

The curve does not jump at the end. The weights go on smoothly from the last bands into the hill, because the wall of the upper valley goes on. For a cold iodine molecule our computation gives 87 percent of the weight to all the levels together, and 13 percent to the hill. So about one jump in eight breaks the molecule at once.

This is a photochemical reaction, the shortest one that there is: one photon goes in, and two atoms come out. The bond is gone before it has made a single swing. P9 follows such molecules on their way.

::: check chk:fcp-bond-from-end
@fig:fcp-check-end has six numbers that belong to an invented molecule $\ce{X2}$.

1. Which two of the six do you need for the energy of the bond in cm⁻¹? Compute it.
2. What is the energy in kJ/mol?
3. Somebody uses the strongest band and not the end. Is the result too high or too low?
:::

::: figure fig:fcp-check-end {fig=p5-08-check-bond-from-end width=0.9}
For the question. The numbers are invented.
:::
