---
title: Three times R
---

Put three blocks on the table: lead, copper and diamond. Each block has one mole of atoms. They do not look alike at all.

::: figure fig:qui-three-blocks {fig=p6-08-three-blocks-one-mole width=1}
One mole of atoms three times, drawn to one scale. Under each block stand its mass and the heat that it takes for one degree at 25 °C. The densities are from [@hubbell2004], the size of the cell of diamond from [@wyckoff1963], and the heats from [@janaf1998] and, for diamond, from [@wagman1968].
:::

The lead has 17 times the mass of the diamond. But look at the heats in @fig:qui-three-blocks. Lead takes 26.8 J for one degree and copper 24.4 J. The mass has no say in it. What counts is the *number* of atoms. Only the diamond is out of line, with 6.1 J.

## Six halves for each atom {#sec:qui-six-halves}

Why 25? An atom in a crystal has neighbours all around. When it leaves its place, they push it back. So it behaves like a ball that hangs in springs. It can shake left and right, back and forth, up and down. These are three motions, and none of them disturbs the others (@fig:qui-three-springs).

::: figure fig:qui-three-springs {fig=p6-08-springs-in-three-directions width=1 interactive=springs-in-three-directions}
One atom of a crystal, held in three directions. Each direction is a spring of its own. In the moving figure you turn the crystal.
:::

Each shake has two squares: one for the speed, and one for the stretch of the spring. A square that is awake carries $\tfrac12kT$ (@sec:stp-squares). So one shake carries $kT$, and one atom with its three shakes carries $3kT$. For one mole of atoms the energy is $3RT$, and for each degree more it takes
$$ 3R = 3\times\qty{8.314}{J/(mol.K)} = \qty{24.9}{J/(mol.K)}. $$ {#eq:qui-three-r}

That is the rule of 1819. Pierre Louis Dulong and Alexis Thérèse Petit found it with a thermometer and a watch. They let powders cool and timed them. Then they multiplied the heat of one gram by the weight of the atom. For thirteen elements from sulfur to gold the products were nearly the same, from 0.368 to 0.383 in their units. They wrote that the atoms of all simple bodies have exactly the same capacity for heat [@petit1819]. In the units of today their number is 25.1 J/(K mol).

::: law law:qui-dulong-petit (The rule of Dulong and Petit) {lean="none: a count of squares, with half a kT for each one that is awake"}
When all shakes of a crystal are awake, one mole of its *atoms* has the heat capacity
$$ C_V = 3R = \qty{24.9}{J/(mol.K)}. $$ {#eq:qui-dulong-petit}
It does not depend on the mass of the atoms or on the springs.
:::

Read the condition once more: *when all shakes are awake*. In 1819 nobody knew that a motion can sleep.

@fig:qui-ten-solids shows how good the rule is at 25 °C. Eight of the twelve solids lie within 2 J/(K mol) of the line. Four lie below it: silicon, beryllium, boron and diamond. Do they have anything in common? They are light, and they are hard. Keep that in mind for the next section.

::: figure fig:qui-ten-solids {fig=p6-08-heat-per-mole-of-atoms width=1}
The heat of one mole of atoms at 25 °C [@janaf1998], for diamond from [@wagman1968]. The broken line is $3R$. For the two salts one mole of atoms is half a mole of the formula.
:::

## Two atoms, six shakes {#sec:qui-two-atoms}

A formula like $\ce{NaCl}$ has two atoms. The rule counts atoms and not formulas. So a mole of salt has six shakes for each formula unit (@fig:qui-salt-six).

::: figure fig:qui-salt-six {fig=p6-08-salt-has-two-atoms width=1}
A piece of table salt. The marked pair is one formula unit: two atoms, three springs each, six shakes together.
:::

::: example ex:qui-salt (The heat of table salt)
Each formula unit has two atoms, so
$$ C_V = 2\times3R = 6\times\qty{8.314}{J/(mol.K)} = \qty{49.9}{J/(mol.K)}. $$
The table has 50.5 J/(K mol) at 25 °C [@janaf1998]. One mole has a mass of 58.44 g. So one gram of salt takes
$$ \frac{\qty{50.5}{J/(mol.K)}}{\qty{58.44}{g/mol}} = \qty{0.864}{J/(g.K)}. $$

*Look back.* Your guess of the first page was 25, 50 or 75. Did you count formulas, atoms or shakes? In @lab:qui-cold-salt you test this number with salt from the refrigerator. Water takes nearly five times as much for one gram. It is no solid, and a problem of this chapter looks at ice.
:::

Potassium chloride has 51.3 J/(K mol), and it is another salt with another mass. So the count of the atoms does the work here, and the chemistry does nearly nothing.

::: remark rem:qui-cp-cv (Which heat do we measure?)
We counted at a fixed volume, but a block on the table is free to grow. It is measured at constant pressure, and $C_p$ is a little larger. For copper at room temperature the quotient of the two is 1.030 [@ledbetter1974]. So the 24.4 J/(K mol) of the table are 23.7 at a fixed volume, and the difference is 0.7. In the cold it gets small. We leave it out in this chapter. When a measured heat goes a little above $3R$, look here first.
:::

::: check chk:qui-three-salts
Predict the heat capacity of one mole for silver chloride $\ce{AgCl}$, calcium fluoride $\ce{CaF2}$ and magnesium oxide $\ce{MgO}$ (@fig:qui-check-salts). Two of the three measured values [@wagman1968] lie well below your numbers. Which two would you suspect?
:::

::: figure fig:qui-check-salts {fig=p6-08-check-heat-of-a-salt width=1}
Three crystals and three empty fields. Count the atoms, then fill in the shakes and the heat. The measured heats stand in the solutions.
:::
