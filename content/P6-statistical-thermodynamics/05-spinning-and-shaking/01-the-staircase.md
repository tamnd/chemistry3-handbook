---
title: The staircase
---

In a laboratory a gas is heated in a closed vessel. The pressure goes up, and a weak vessel could burst, so this is no work for a kitchen. No piston moves, so all the energy stays with the molecules. The energy for one mole and one degree is $C_V$. It asks a simple question. *How many places are there in a molecule where energy can go?*

## Six samples {#sec:stp-six}

| Sample | Temperature | $C_V$ in J/(K mol) | $C_V$ in $R$ |
| -------------- | --------: | --------: | --------: |
| argon | 25 °C | 12.47 | 1.50 |
| hydrogen, cold | −219 °C | 12.54 | 1.51 |
| nitrogen | 25 °C | 20.81 | 2.50 |
| oxygen | 25 °C | 21.06 | 2.53 |
| chlorine | 25 °C | 25.63 | 3.08 |
| iodine, vapour | 25 °C | 28.57 | 3.44 |

Table: Heat capacities at constant volume. Tables print $C_p$; we took away one $R$ (@eq:acc-cp-cv). From [@janaf1998], and cold hydrogen from [@webbook2026].

Look at the last column. It begins at 1.5, and that is the flying. Then come 2.5 and nearly 3.5. Nothing sits at 2.0. Each new motion brings one whole $R$, and chlorine with its 3.08 is on its way from one stair to the next.

So the molecules of nitrogen do one thing more than atoms of argon, and iodine does two. Q1 told us which. A molecule of two atoms can *turn* end over end, and its bond can *shake*. Both motions have levels. The levels of the turning lie close, and those of the shaking lie far apart.

## A step has a temperature {#sec:stp-theta}

A motion can take energy only in its own steps. Whether a step is large or small depends on $kT$. So the handy measure of a step is a temperature: the energy divided by $k$. We did this for iodine in @ex:bol-iodine, and now we give it a name.

::: definition def:stp-theta (The temperature of a step) {lean="none: a definition, with nothing to prove"}
The **characteristic temperature** of a motion is its step, divided by $k$. For the shaking of a bond with the wave number $\tilde\nu$ and for the turning with the constant $\tilde B$ it is
$$ \theta_\mathrm{v} = \frac{hc\tilde\nu}{k}, \qquad \theta_\mathrm{r} = \frac{hc\tilde B}{k}. $$ {#eq:stp-theta}
:::

One wave number is 1.4388 K. Carbon monoxide has a first step of the shaking at 2143 cm⁻¹, and this is 3084 K. Its constant of turning is 1.9225 cm⁻¹, so $\theta_\mathrm{r}$ is 2.766 K. One warning: $\theta_\mathrm{r}$ is not the first step of the turning. The levels lie at $J(J+1)\,\theta_\mathrm{r}$, so the first step is $2\theta_\mathrm{r}$.

::: figure fig:stp-step-too-high {fig=p6-05-step-too-high width=1}
Three stairs for one visitor. The height of the visitor is $kT$ at 25 °C. For a molecule of CO the step of the flying is nothing, the step of the turning is a sheet of paper, and the step of the shaking is a wall.
:::

@fig:stp-step-too-high shows the three steps of CO beside $kT$. The first step of its flight in a box of 1 cm is $10^{-17}\,kT$. The first step of the turning is 0.019 $kT$. The first step of the shaking is 10.3 $kT$, and of a hundred thousand molecules three get up there. So the shaking takes nearly nothing. *It is not weak or lazy. Its first step is too high.*

| Molecule | $\theta_\mathrm{r}$ in K | $\theta_\mathrm{v}$ in K |
| -------- | ------: | ------: |
| $\ce{H2}$ | 85.35 | 5983 |
| $\ce{HD}$ | 64.26 | 5223 |
| $\ce{D2}$ | 43.03 | 4305 |
| $\ce{HI}$ | 9.247 | 3208 |
| $\ce{N2}$ | 2.863 | 3352 |
| $\ce{CO}$ | 2.766 | 3084 |
| $\ce{O2}$ | 2.068 | 2239 |
| $\ce{Cl2}$ | 0.350 | 798 |
| $\ce{I2}$ | 0.0537 | 307 |

Table: The two temperatures of nine molecules, computed from their spectra [@huberherzberg2026]. For $\theta_\mathrm{v}$ we took the first step of the bond.

::: figure fig:stp-ruler {fig=p6-05-theta-ruler width=1}
The same nine molecules on one ruler of temperature. Left the turning, right the shaking. Each mark on the ruler is ten times the one before. The line at 298 K is a warm day.
:::

On the ruler of @fig:stp-ruler the two motions do not overlap. All the turnings lie below 100 K, and all the shakings lie above 300 K. A warm day lies in the gap between them. This is why so many small gases have $\tfrac52R$ at room temperature: they turn, and they do not yet shake.

## Motions that do not disturb each other {#sec:stp-product}

Does the turning know of the shaking? A little. A molecule that shakes is a bit longer, so it turns a bit more slowly. For now we leave this out, and we count the cost in the fifth section. Then the energy of a molecule is a sum with one term for each motion, and Chapter 3 told us what follows (@law:prt-product).

::: law law:stp-product (One factor for each motion) {lean="none: the product rule of Chapter 3, for motions that do not disturb each other"}
When the motions of a molecule do not disturb each other, its [[partition-function|partition function]] is a product:
$$ q = q_\mathrm{tr}\;q_\mathrm{rot}\;q_\mathrm{vib}\;q_\mathrm{el}. $$ {#eq:stp-product}
The energies, the heat capacities and the entropies of the motions *add*.
:::

The four factors belong to the flying, the turning, the shaking and the electrons. The last one is 1 for most molecules, because the next state of the electrons is far out of reach. Oxygen is an exception, and we come to it in the sixth section. All energies count from the lowest level of the molecule. That is zero here, although the bond is never at rest (@def:vib-zero-point-energy).

So we can take the motions one by one. The $N!$ goes to the flying, because it came from the gas and not from the molecule (@law:mon-no-names). The other factors belong to one molecule each.

## Who is awake? {#sec:stp-awake}

Call a motion *asleep* when $T$ is far below its $\theta$. Nearly all molecules are then on its lowest level, and it takes no heat. Call it *awake* when $T$ is far above. In between it is waking up. The next sections say what "far" means. For now a factor of ten will do.

::: figure fig:stp-awake {fig=p6-05-what-is-awake width=1}
Which motions are awake? Five molecules at 30, 300 and 3000 K. A full field means awake, an empty one asleep. A field that is half full means that the motion is waking up.
:::

Read @fig:stp-awake along the line of hydrogen. At 30 K it only flies, and it behaves like argon. At 300 K it also turns. At 3000 K its bond has begun to shake. So hydrogen climbs the staircase, and the opening question has half an answer. Hydrogen has the lightest atoms, so its steps are the highest of all. That is why we can watch it climb. Nitrogen does the same, but 30 times colder, and there it is no longer a gas.

::: check chk:stp-five-gases
Put five gases on the stairs of @fig:stp-check-stairs: helium at 300 K, hydrogen iodide at 300 K, hydrogen at 40 K, nitrogen at 3000 K, and chlorine at 1000 K.
:::

::: figure fig:stp-check-stairs {fig=p6-05-check-order-five-gases width=1}
Three empty stairs with their heat capacities, and five cards. Which card belongs on which stair?
:::
