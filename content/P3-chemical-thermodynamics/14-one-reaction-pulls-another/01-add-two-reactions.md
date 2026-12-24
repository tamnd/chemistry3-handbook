---
title: Add two reactions
---

Tin ore is a brown stone, $\ce{SnO2}$. Tin melts at 505 K, far below a red heat, but even a red heat does not get it out of this stone. Ask the tables at 1000 K, a bright red heat [@robie1995]:

$$ \ce{SnO2(s) -> Sn(l) + O2(g)} \qquad \Delta G^\circ = \qty{+367.3}{kJ/mol}. $$ {#eq:cou-tin}

That is a constant of $K = 6.5 \times 10^{-20}$. The stone does not split. Now look at charcoal in the same fire:

$$ \ce{2C(s) + O2(g) -> 2CO(g)} \qquad \Delta G^\circ = \qty{-399.8}{kJ/mol}. $$ {#eq:cou-coal}

This one runs. Its constant is $7.6 \times 10^{20}$. Its gas is carbon monoxide. It has no smell, and it kills [@epaco2026]. So charcoal never burns in a house, a garage or a tent, and here it burns on paper only.

One reaction makes $\ce{O2}$, and the other one uses it up. Write one below the other and add them. The oxygen stands on both sides and drops out:

$$ \ce{SnO2(s) + 2C(s) -> Sn(l) + 2CO(g)} \qquad \Delta G^\circ = \qty{367.3}{} - \qty{399.8}{} = \qty{-32.5}{kJ/mol}. $$ {#eq:cou-sum}

The sum is negative. So with carbon, and with carbon monoxide at 1 bar, tin ore *can* turn into tin at 1000 K. @fig:cou-add-two-steps shows the two steps, a long one up and a slightly longer one down.

::: figure fig:cou-add-two-steps {fig=p3-14-add-two-steps width=0.9}
One reaction up, one reaction down, and the sum. The two long arrows are nearly equal, and the short one decides.
:::

What did we do here? We added two chemical equations as if they were numbers, and two energies with them. Is that allowed? And why should the tin care about what the carbon does?

## Why the energies add {#sec:cou-why-add}

::: derivation der:cou-add (Energies add, constants multiply) {lean="none: a sum of chemical potentials and one rule for logarithms"}
Reaction 3 is reaction 1 plus reaction 2, at one temperature. We want $\Delta G_3$ and $K_3$.

*Step 1. Write each energy as a sum of prices.* The energy of a reaction is the price of what it makes less the price of what it takes. With $\nu_\mathrm{B}$ for the number of B in the equation, positive for a product and negative for a reactant,
$$ \Delta G_1 = \sum_\mathrm{B}\nu_{\mathrm{B},1}\,\mu_\mathrm{B}, \qquad \Delta G_2 = \sum_\mathrm{B}\nu_{\mathrm{B},2}\,\mu_\mathrm{B}. $$

*Step 2. Add the numbers of each substance.* The equations were added, so $\nu_{\mathrm{B},3} = \nu_{\mathrm{B},1} + \nu_{\mathrm{B},2}$ for every B. For the oxygen above this is $+1 - 1 = 0$, and it drops out.

*Step 3. Add the energies.* If each substance has *one* price $\mu_\mathrm{B}$ in both reactions, we can put the numbers together:
$$ \Delta G_1 + \Delta G_2 = \sum_\mathrm{B}(\nu_{\mathrm{B},1} + \nu_{\mathrm{B},2})\,\mu_\mathrm{B} = \Delta G_3. $$ {#eq:cou-add}

*Step 4. Do the same for the standard values.* Put $\mu_\mathrm{B}^\circ$ in place of $\mu_\mathrm{B}$. A table has one standard value for each substance at each temperature, so the condition of step 3 is always met:
$$ \Delta G_3^\circ = \Delta G_1^\circ + \Delta G_2^\circ. $$ {#eq:cou-add-standard}

*Step 5. Go over to the constants.* Put $\Delta G^\circ = -RT\ln K$ into step 4 and divide by $-RT$. Then $\ln K_3 = \ln K_1 + \ln K_2$. A sum of logarithms is the logarithm of a product, so
$$ K_3 = K_1\,K_2. $$ {#eq:cou-multiply}

*Check.* $6.5 \times 10^{-20} \times 7.6 \times 10^{20} = 50$, and from the sum $e^{32.5/(0.008314 \times 1000)} = 50$.
:::

If you turn a reaction round, its $\Delta G^\circ$ changes the sign and its $K$ becomes $1/K$. If you take it twice, $\Delta G^\circ$ doubles and $K$ is squared. Both follow from the same five steps. @fig:cou-constants-multiply has three pairs on a scale of powers of ten, where a product is a sum of lengths.

::: figure fig:cou-constants-multiply {fig=p3-14-constants-multiply width=1}
Three pairs at 1000 K. Each bar has the length of $\log K$, to the left for a small constant and to the right for a large one. Put the two bars together, and the end is $\log K$ of the sum.
:::

## The condition {#sec:cou-condition}

Steps 4 and 5 are arithmetic, and they work for any two reactions in the world. You may add tin ore in Peru to charcoal in Finland, and the sum is still −32.5 kJ/mol. But the stone in Peru stays a stone. So the arithmetic does not make the coupling.

Look at step 3 again. It needs one price for the oxygen in both reactions, and this means one place, or two places between which oxygen can move. Close the tin ore into its own flask at 1000 K. It splits until the pressure of $\ce{O2}$ is $6.5 \times 10^{-20}$ bar, and then nothing more happens. In a flask of 1 L this is about 470 molecules. In a second flask, with $\ce{CO}$ at 1 bar above it, the charcoal eats oxygen until only $1.3 \times 10^{-21}$ bar is left. Each flask has come to its own rest, and neither helps the other (@fig:cou-two-flasks-no-coupling).

::: figure fig:cou-two-flasks-no-coupling {fig=p3-14-two-flasks-no-coupling width=1}
Left: two closed flasks at 1000 K, each at rest with its own pressure of oxygen, the one with coal under 1 bar of $\ce{CO}$. Right: one flask, also with 1 bar of $\ce{CO}$. Now the oxygen of the ore stands at a pressure 50 times too high for the carbon, and it never comes to rest until one of the solids is gone.
:::

Put both into *one* flask. The ore lets oxygen go until the pressure is $6.5 \times 10^{-20}$ bar. For the carbon under 1 bar of $\ce{CO}$ this is 50 times too much, so it takes the oxygen away. Now there is too little for the ore, and it lets more go. This goes on as long as both solids are there and the $\ce{CO}$ can leave. The carbon does not push the ore. It keeps the oxygen so rare that the ore must go on splitting. The factor 50 is the $K$ of @eq:cou-sum, found a second time.

::: definition def:cou-coupled (Coupled reactions) {lean="none: a definition, with nothing to prove"}
Two reactions are **coupled reactions** when they share a substance that one of them makes and the other one uses, and this substance can get from the one to the other. Then they are together one new reaction, with $\Delta G_3 = \Delta G_1 + \Delta G_2$, and the sign of the sum says which way it goes.
:::

The table of the condition is short (@fig:cou-shared-substance). The shared thing is oxygen in a furnace. In a cell it is a group of atoms with phosphorus. In a battery it is electrons, and there the two reactions can even stand in two vessels, because a wire carries what they share. Without a shared thing there are two reactions and no coupling, however much energy one of them gives off.

::: figure fig:cou-shared-substance {fig=p3-14-shared-substance width=1}
What makes two reactions one. In each row the box in the middle is what one reaction makes and the other one takes.
:::

::: example ex:cou-tin-and-carbon (Which gas will come out?)
<!-- chb:allow N007 the values come from the report at 1000 K, in data/P3/oxides, and not from the table of the volume -->
Inside the border are tin ore, carbon and the gas around them at 1000 K. Gas can leave. Carbon can also burn to $\ce{CO2}$, with $\Delta G^\circ = \qty{-395.9}{kJ/mol}$ for 1 mol of $\ce{O2}$. Which sum is lower, the one with $\ce{CO}$ or the one with $\ce{CO2}$?

With $\ce{CO2}$ the sum is $\ce{SnO2 + C -> Sn + CO2}$ and
<!-- chb:allow N007 the values come from the report at 1000 K, in data/P3/oxides, and not from the table of the volume -->
$$ \Delta G^\circ = \qty{367.3}{} - \qty{395.9}{} = \qty{-28.6}{kJ/mol}, \qquad K = 31. $$
With $\ce{CO}$ it was −32.5 kJ/mol and 50. For 1 mol of oxygen the two are near to each other, and both are below zero. So both gases will be there.

*How sure?* The report gives the uncertainty of $\Delta G^\circ$ at 298 K, between 0.1 and 1.3 kJ/mol for 1 mol of an oxide. One kilojoule is a factor of 1.13 in $K$ at 1000 K. So the signs are safe, and the third digit of a constant is not.
:::

In a real fire the oxygen does not fly through the gas as $\ce{O2}$. There is almost none of it, 470 molecules in a litre. A molecule of $\ce{CO}$ takes an oxygen atom at the surface of the ore and leaves as $\ce{CO2}$. At the surface of the coal the $\ce{CO2}$ picks up a carbon atom and becomes two $\ce{CO}$. The energies do not see this detour, because $G$ forgets the path (@fig:cou-three-views-reduction). The speed does see it.

::: figure fig:cou-three-views-reduction {fig=p3-14-three-views-reduction width=1}
One coupling in three views: what you would see in the fire, how an oxygen atom gets from the ore to the coal, and how the energies add.
:::

@fig:cou-add-two-lines has the same sum for each temperature. The line of the ore falls, the line of the carbon falls too, and what counts is their sum. For tin, with carbon on the way to $\ce{CO}$, it crosses zero at 916 K. Below this temperature the sum goes uphill, and above it the metal can come out. Carbon can also burn to $\ce{CO2}$, and then the crossing is a little lower (@sec:cou-who-first).

::: figure fig:cou-add-two-lines {fig=p3-14-add-two-lines width=1 interactive=add-two-lines}
$\Delta G^\circ$ against the temperature, for 1 mol of $\ce{O2}$. Splitting the ore, burning carbon to $\ce{CO}$, and the sum of both, for tin. On this way, to $\ce{CO}$ at 1 bar, the sum is zero at 916 K.
:::

@fig:cou-check-coupled has four pairs of reactions, and the second question asks about them.

::: figure fig:cou-check-coupled {fig=p3-14-check-coupled width=1}
For the questions. Four pairs of reactions, each with the vessels in which they run.
:::

::: check chk:add-two-reactions
1. At one temperature reaction 1 has $K_1 = 0.02$ and reaction 2 has $K_2 = 300$. What is $K$ of their sum? What is $K$ of reaction 1 turned round plus reaction 2?
2. Look at the four pairs of @fig:cou-check-coupled. Which pairs can pull each other? Name the shared substance.
3. A friend heats tin ore in an open dish over a charcoal fire, and the dish keeps the two apart. She says: "The fire gives 400 kJ and the ore needs 367, so it must work." What is wrong?
:::
