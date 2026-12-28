---
title: The entropy of a molecule
---

The heats are done. Now we add up the entropy of a gas, part by part, and fill the gap that Chapter 4 left open.

## The parts {#sec:stp-entropy-parts}

The entropy is $U/T + Nk\ln q$ for each motion of the molecule (@eq:prt-entropy). The flying has its own formula with the $N!$ in it (@eq:mon-sackur-tetrode). For a mole of lines that turn, $U/T$ is $R$, and so
$$ S_\mathrm{rot} = R\left(\ln\frac{T}{s\,\theta_\mathrm{r}} + 1\right). $$ {#eq:stp-rot-entropy}
For the shaking with $x = \theta_\mathrm{v}/T$ it is
$$ S_\mathrm{vib} = R\left(\frac{x}{\mathrm{e}^x-1} - \ln(1-\mathrm{e}^{-x})\right). $$ {#eq:stp-vib-entropy}

::: example ex:stp-nitrogen (Nitrogen at 25 °C)
*Flying.* The mass is 28.01 u, and the result was 150.42 J/(K mol) (@exr:mon-nitrogen-wave has the wave).

*Turning.* $T/(2\theta_\mathrm{r}) = 298.15/(2\times2.863) = 52.07$. The logarithm is 3.952, so
$$ S_\mathrm{rot} = \qty{8.3145}{J/(K mol)}\times(\qty{3.952}{} + 1) = \qty{41.18}{J/(K mol)}. $$

*Shaking.* $x = 11.2$, and this gives 0.001 J/(K mol).

*Sum.* $150.42 + 41.18 = \qty{191.60}{J/(K mol)}$. The table has 191.61 [@janaf1998].

*Look back.* The missing 41 are found. A mole of nitrogen turns in 52 ways for each molecule, and it flies in 5.9 million.
:::

::: figure fig:stp-entropy-parts {fig=p6-05-entropy-in-parts width=1}
The entropy of five gases at 25 °C and 1 bar, in parts. The flying is always the largest part. The shaking adds little on a warm day.
:::

Compare the bars of @fig:stp-entropy-parts. The mass makes the difference in the lower part, and the shape makes it in the second part. Chlorine is long and heavy, so its $\theta_\mathrm{r}$ is small and its part of the turning is large.

| Gas | flying | turning | shaking | electrons | sum | table |
| -------- | ------: | ------: | ------: | ------: | -------: | -------: |
| $\ce{N2}$ | 150.42 | 41.18 | 0.00 | 0 | 191.60 | 191.61 |
| $\ce{CO}$ | 150.42 | 47.23 | 0.00 | 0 | 197.65 | 197.65 |
| $\ce{O2}$ | 152.08 | 43.88 | 0.04 | 9.13 | 205.13 | 205.15 |
| $\ce{Cl2}$ | 162.00 | 58.65 | 2.24 | 0 | 222.89 | 223.08 |
| $\ce{CO2}$ | 156.05 | 54.72 | 3.01 | 0 | 213.79 | 213.79 |
| $\ce{H2O}$ | 144.91 | 43.77 | 0.03 | 0 | 188.72 | 188.83 |

Table: Entropies at 25 °C and 1 bar in J/(K mol), from the masses and the constants of the spectra. The last column is from [@janaf1998], and for $\ce{CO2}$ from [@cox1989].

## Oxygen has three states where others have one {#sec:stp-oxygen-spin}

Without the column of the electrons, oxygen would have 196.00. The table has 205.15. An error of nine units is a scandal, for we hit nitrogen to 0.01.

Oxygen is the gas that sticks to a magnet (@sec:lew-oxygen). Two of its electrons are not in a pair, and their spins point the same way. Q1 called this a triplet (@def:spi-singlet-triplet): the two spins together can stand in *three* ways, and all three have nearly the same energy (@fig:stp-three-states). So each molecule has three states, whatever else it does. That is $q_\mathrm{el} = 3$, and
$$ R\ln3 = \qty{9.13}{J/(K mol)}. $$

::: figure fig:stp-three-states {fig=p6-05-three-states-of-oxygen width=1}
The lowest state of the electrons in $\ce{N2}$ and in $\ce{O2}$. Nitrogen has one state. Oxygen has three with nearly the same energy, so each molecule has three ways.
:::

::: example ex:stp-oxygen-spin (Oxygen at 25 °C)
$$ \qty{152.08}{} + \qty{43.88}{} + \qty{0.04}{} + \qty{9.13}{} = \qty{205.13}{J/(K mol)}. $$

*Look back.* The heats know nothing of these three states, just as they know nothing of $s$. The factor 3 is the same at each temperature. (Near zero it would show. There the three energies are no longer equal compared with $kT$. But oxygen is a solid long before that.)
:::

## Water turns about three axes {#sec:stp-water}

A line of atoms has two axes. Any other molecule has three, and each has its own constant. For water they are 27.877, 14.512 and 9.285 cm⁻¹ [@cccbdb2022], so the three temperatures are 40.11, 20.88 and 13.36 K.

::: figure fig:stp-water-axes {fig=p6-05-water-turns-three-ways width=1 interactive=water-turns-three-ways}
The three axes of a water molecule. The light hydrogens move on different circles, so the steps differ. In the moving figure you turn the molecule about each axis.
:::

::: law law:stp-water (A body that turns) {lean="none: the area of the sum for a ball, and the product of three widths; a problem shows the ball"}
A molecule whose atoms do not lie on a line has three temperatures of turning, $\theta_1$, $\theta_2$ and $\theta_3$. When $T$ is much larger than all of them,
$$ q_\mathrm{rot} = \frac{\sqrt\pi}{s}\,\sqrt{\frac{T^3}{\theta_1\theta_2\theta_3}}, \qquad C_\mathrm{rot} = \tfrac32R. $$ {#eq:stp-water}
:::

You see the three squares: each axis brings a factor $\sqrt T$, and so half an $R$. The number $\sqrt\pi$ comes from the bells. In @exr:stp-ball you find it for a molecule that is as round as a ball.

::: example ex:stp-water (Steam at 25 °C)
Half a turn exchanges the two hydrogens, so $s = 2$. Then
$$ q_\mathrm{rot} = \frac{\qty{1.7725}{}}{2}\sqrt{\frac{(\qty{298.15}{K})^3}{\qty{40.11}{K}\times\qty{20.88}{K}\times\qty{13.36}{K}}} = \qty{43.13}{}. $$
The energy is $\tfrac32kT$ for each molecule, so
$$ S_\mathrm{rot} = R\left(\ln\qty{43.13}{} + \tfrac32\right) = \qty{43.77}{J/(K mol)}. $$
With the flying and the shaking this is $144.91 + 43.77 + 0.03 = 188.7$ J/(K mol).

*Look back.* The table has 188.83. We did not trace the rest of 0.1. One likely reason is that the molecule is not stiff. Its shape changes when it turns fast.
:::

## Who computed your table? {#sec:stp-table-or-test}

Our sums agree with the table to a few hundredths. Is this a test? By now you know the question. The entropies of small gases in the tables were *computed* from spectra, in the same way as ours and with more care. Two sums that agree tell us that we added well.

::: figure fig:stp-table-or-test {fig=p6-05-table-or-test width=1}
Two roads to the entropy of a gas. The road of light needs the mass and the levels. The road of heat begins with a crystal near zero. Most tables print the road of light. Only the two together make a test.
:::

A test needs the other road of @fig:stp-table-or-test: a crystal near zero, a heater, and all jumps up to the gas. For oxygen both roads were walked, and they agree (@sec:low-size). For three gases they do not:

- For carbon monoxide the heats give 4.6 J/(K mol) less (@sec:low-co). In the crystal some molecules lie the wrong way round, and the heater does not see that.
- For steam they give 3.4 less. Chapter 9 counts the ways in which the hydrogens of ice can lie.
- For hydrogen they give less, too, and Chapter 6 tells why.

In all three cases the light is right about the gas, and the crystal keeps a secret. *So a count of states in a gas can tell you what a solid is doing.* This is more than anybody asked of it.
