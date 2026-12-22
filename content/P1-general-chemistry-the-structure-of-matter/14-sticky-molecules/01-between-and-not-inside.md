---
title: Between, and not inside
---

A pot of water stands on the stove. The first small bubbles come early, and they are air that was dissolved in the water. Then the water boils, and large bubbles rise from the bottom and break at the top. They keep coming for as long as the stove is on. So they cannot be air. The little air that was in the water has long gone.

What is in them? If you ask around, you hear many answers: heat, nothing, hydrogen and oxygen, steam. Let us make the question sharp enough for a test. @fig:sti-boiling-boxes takes six molecules of water and shows four guesses at what the heat makes of them.

::: figure fig:sti-boiling-boxes {fig=p1-14-boiling-boxes width=1}
Six molecules of water before they boil, and four guesses at what is in the bubble. Which one do you choose?
:::

Box C is the easy one. In it half of the molecules have gone for good. But when you cool steam, you get water again. A still, the apparatus that makes distilled water, does this all day. Its steam goes through a cold tube, and as much water runs out of the tube as was boiled. Nothing gets lost.

For the other three you need a number.

## Weigh the bubble

Chapter 13 has a scale for molecules. At a given pressure and temperature the density of a gas goes with the mass of its particles, $\rho = pM/(RT)$. That is @eq:gas-density. The three boxes that are left hold particles of different mass, so they must have different densities.

::: example ex:sti-steam (Which box has the right weight?)
Steam from boiling water at $T = \qty{373.12}{K}$ and $p = \const[6]{atm}$ has a density of 0.598 g/L [@webbook2026, water, saturated vapour]. From @eq:gas-density its mean molar mass is
$$ M = \frac{\rho RT}{p} = \frac{\qty{0.598}{g/L} \times \const[4]{R} \times \qty{373.12}{K}}{\const[6]{atm}} = \qty{18.3}{g/mol}. $$
Now the boxes. In box A the 18.02 g of one mole of water are spread over three moles of loose atoms, so $M$ is 6.0 g/mol. In box B they are spread over one mole of $\ce{H2}$ and half a mole of $\ce{O2}$. That gives $18.02/1.5 = 12.0$ g/mol. In box D the molecules are whole, with 18.02 g/mol. Only box D fits.
:::

The measured number is not 18.0 but 18.3, which is 1.6 percent more. You have met this before. The simple law forgets that molecules pull each other, and in steam that is about to become water they do. They stand a little closer than the law says, and the gas is a little heavier. The small error is a trace of what we are looking for.

So the bubble is full of water. Its molecules are whole, and they are far apart. One millilitre of the boiling liquid makes 1.6 L of steam, and from one molecule to the next it is about twelve times as far as before. @fig:sti-steam-cube has both on one scale.

::: figure fig:sti-steam-cube {fig=p1-14-steam-cube width=1}
One millilitre of boiling water and the steam that it makes, as two cubes on one scale. The number of molecules is the same in both. The edge grows by a factor of 11.7, and so does the distance between neighbours.
:::

Now go down to the molecules. @fig:sti-three-views-boiling shows the edge of a bubble.

::: figure fig:sti-three-views-boiling {fig=p1-14-three-views-boiling width=1}
A bubble in boiling water. Outside, the molecules touch. Inside, the same molecules fly free. The distances in the bubble are drawn much too short: at the true scale this bubble would most likely hold no molecule at all.
:::

## Two different prices

A balance gave this answer. The electricity meter of the stove gives it as well. To turn one mole of boiling water into steam takes 40.7 kJ [@rossini1952, p. 539]. What would it cost to break the molecules? The price list of @sec:bon-mean-energies says 463.5 kJ/mol for an O-H bond, and each molecule has two of them. That is 927 kJ for one mole. The stove pays 4.4 percent of this. It cannot have broken the bonds.

The 40.7 kJ pay for something else. In the liquid each molecule is held by its neighbours, and to boil means to pull it away from them. The pull between one molecule and another one is called an **intermolecular force**. The word says where it is: *inter* means between. The force *inside* a molecule is the covalent bond, and boiling leaves it as it is. In @fig:sti-inside-or-between you see both in one picture.

::: figure fig:sti-inside-or-between {fig=p1-14-inside-or-between width=1}
Three molecules of water. A stick is a covalent bond, and it belongs to one molecule. A dashed line is a pull between two molecules. The distances from nucleus to nucleus are to scale: the dashed way from H to O is about twice as long as the stick.
:::

From here on this book draws a pull between molecules as a dashed line, and never as a stick. The two differ by a factor of ten or more, and @fig:sti-two-energies puts them side by side. Look for $RT$ in it, which is 2.48 kJ/mol at room temperature. It tells you how large the kicks are that a molecule gets from its neighbours at this temperature. A covalent bond does not notice them. An intermolecular force of a few kJ/mol does.

::: figure fig:sti-two-energies {fig=p1-14-two-energies width=1}
Teal: energies between molecules. Grey: energies inside them. From one line to the next the scale goes up by a factor of ten, or else the short bars would be too short to see. The values for argon and for ice come in @sec:clouds-that-lean and @sec:the-hydrogen-bond.
:::

## The price list fails, and that is good

Back to the two bottles. Could the bonds explain the 103 degrees after all?

::: example ex:sti-isomers (Ethanol and dimethyl ether)
Ethanol has one C-C bond, five C-H, one C-O and one O-H. Dimethyl ether has two C-O and six C-H. The price list gives
$$ \text{ethanol: } \qty{330.8}{kJ/mol} + 5\times\qty{415.8}{kJ/mol} + \qty{327.4}{kJ/mol} + \qty{463.5}{kJ/mol} = \qty{3200.7}{kJ/mol}, $$
$$ \text{dimethyl ether: } 2\times\qty{327.4}{kJ/mol} + 6\times\qty{415.8}{kJ/mol} = \qty{3149.6}{kJ/mol}. $$
The two differ by 1.6 percent. Now the heat that it takes to boil one mole [@rossini1952, p. 600]:
$$ \text{ethanol: } \qty{38.6}{kJ/mol}, \qquad \text{dimethyl ether: } \qty{21.5}{kJ/mol}. $$
Here ethanol needs 1.8 times as much. The bonds inside are nearly the same, and the pull between is not.
:::

So the riddle of the bottles is a riddle of intermolecular forces. This also gives us a way to measure them. The heat of boiling is what it costs to take a mole of molecules out of the crowd. Tables call it the heat of vaporization, because water also leaves the liquid below its boiling point.

There is an easier way still. A boiling point needs only a thermometer. Does it say the same as the heat? In @fig:sti-heat-and-boiling there are 43 substances, from helium at 4 K to nonane, a part of petrol, at 424 K.

::: figure fig:sti-heat-and-boiling {fig=p1-14-heat-and-boiling width=1}
Each point is one substance: its boiling point in kelvin and the heat that one mole needs to boil there. The point at zero is helium. The dashed line is \qty{0.085}{kJ/(mol K)} times the temperature. Values from [@rossini1952] and [@rossini1947].
:::

::: experiment xp:sti-heat-and-boiling (Heat of boiling against boiling point)
For 43 substances the heat of boiling of one mole was divided by the boiling point in kelvin [@rossini1952; @rossini1947]. For 35 of them the ratio lies between 72 and 90 J/(mol K). Six lie higher. They are fluoromethane, formaldehyde, ammonia, methanol, water and ethanol, and the last has 110. Two lie far lower, helium with 20 and hydrogen fluoride with 26.
:::

::: law law:sti-boiling-trend (Strong pull, high boiling point) {evidence=xp:sti-heat-and-boiling lean="none: an empirical law"}
Of two liquids, the one whose molecules hold each other more strongly has the larger heat of boiling, and in most cases also the higher boiling point. The heat of boiling of one mole is roughly \qty{85}{J/(mol K)} times the boiling point in kelvin.
:::

This lets you use a boiling point as a measure of the pull. It is a rough one. A difference of a hundred degrees means something, and a difference of two degrees may mean nothing.

The point far below the line has a story of its own. Hydrogen fluoride boils at 20 °C, and yet the heat for one mole is only 7.5 kJ. Do its molecules hold each other so weakly? The opposite is true. Many of them leave the liquid still joined to a neighbour, so the heat did not have to pay for these pulls. When a point falls off a line, ask first what the measurement counted.

The rule does not say where the pull comes from. Look at the lower end of the line. There sit argon, neon's heavier brother, and methane. Argon atoms have no charge and no dipole, and they make no bonds. Yet they need 6.5 kJ/mol to come apart. That is the next question, and it is the hardest one of the chapter.

::: check chk:between-and-not-inside
1. A friend says: "When water boils, it splits into hydrogen and oxygen. That is why it bubbles." Give him two reasons against it, each with a number.
2. Draw two molecules of water, and mark one covalent bond and one intermolecular force.
3. Wax melts and becomes solid again. Which bonds were broken?
4. Two liquids boil at 250 K and at 350 K. Estimate the heat of boiling of one mole for both.
5. In boiling water $RT$ is 3.1 kJ/mol. How many times does this fit into one O-H bond, and how many times into the heat of boiling? What follows for the molecules?
:::
