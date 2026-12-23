---
title: The Heat Moves
---

Go back to your prediction. At 25 °C the reaction to ammonia gives 92 kJ. What does it give in a factory at 450 °C, which is 723 K? Many people write "the same, because the same bonds break and form". That is a good reason, and it is not the whole reason.

## Two ways to the same end {#sec:tab-two-ways}

Start with cold nitrogen and hydrogen and end with hot ammonia. @fig:tab-two-ways has two ways to do it.

::: figure fig:tab-two-ways {fig=p3-03-two-ways-at-723 width=1}
From cold gases to hot ammonia. One way warms the four moles of gas first. The other way reacts first, and then warms two moles. In kJ, to scale, computed from the tables of [@janaf1998].
:::

- *Warm first.* You have to warm 1 mol of nitrogen and 3 mol of hydrogen from 298 K to 723 K. That costs 49.9 kJ. Then they react at 723 K, with the heat that we look for.
- *React first.* The reaction at 298 K gives 91.8 kJ. Then you warm 2 mol of ammonia to 723 K. That costs 36.0 kJ.

Both ways have the same start and the same end, so the two sums are equal:
$$ \qty{49.9}{} + \Delta H(\qty{723}{K}) = -\qty{91.8}{} + \qty{36.0}{}, \qquad \Delta H(\qty{723}{K}) = \qty{-105.7}{kJ/mol}. $$

So the hot reaction gives *more* heat, by 14 kJ or 15 percent. The bonds are nearly the same, but there is one more thing on the bill. Hot gases carry energy. Four moles of hot gas carry more than two moles of hot ammonia, and the difference comes out as heat. (The table of JANAF starts from −91.80 and not from −91.88. The 0.08 has nothing to do with our question.)

## The rule {#sec:tab-kirchhoff}

You can do this for any small step in temperature.

::: derivation der:tab-kirchhoff (How a heat of reaction changes with temperature) {lean="none: the loop is Hess's law, a law of physics; the rest is a sum"}
Take a reaction at the temperature $T$ and again at $T + \mathrm{d}T$. Go from the cold reactants to the warm products on the two ways.

Warm first: the reactants take in $C_p(\text{reactants})\,\mathrm{d}T$, then they react with $\Delta H(T + \mathrm{d}T)$. React first: $\Delta H(T)$, then the products take in $C_p(\text{products})\,\mathrm{d}T$. The two sums are equal, so
$$ \Delta H(T + \mathrm{d}T) - \Delta H(T) = \bigl[C_p(\text{products}) - C_p(\text{reactants})\bigr]\,\mathrm{d}T. $$
Call the bracket $\Delta C_p$. It is a sum with the numbers of the equation, products minus reactants, as for $\Delta H$. Then
$$ \frac{\mathrm{d}\Delta H}{\mathrm{d}T} = \Delta C_p. $$ {#eq:tab-kirchhoff}
For a large step you add up the small ones, and that is an area under a curve:
$$ \Delta H(T_2) = \Delta H(T_1) + \int_{T_1}^{T_2} \Delta C_p\,\mathrm{d}T. $$ {#eq:tab-kirchhoff-area}

*Where it holds.* No substance may melt or boil between $T_1$ and $T_2$. If one does, its heat of melting or boiling comes in as a step.

*Three checks.* If products and reactants warm at the same cost, $\Delta H$ stays. If the products are cheaper to warm, $\Delta C_p$ is negative, and the heat of a reaction that gives heat gets larger. And J/(mol K) times K is J/mol.
:::

The equation carries the name of Gustav Kirchhoff. We name it once and then use it.

How do you get $\Delta C_p$? You need the heat capacity of each gas, and @fig:tab-cp has five of them.

::: figure fig:tab-cp {fig=p3-03-cp-of-five-gases width=1}
The heat capacity of five gases at constant pressure. Hydrogen and nitrogen hardly change up to 700 K. Ammonia climbs. Points and lines from the tables of [@janaf1998].
:::

::: example ex:tab-kirchhoff-ammonia (The ammonia reaction at 450 °C)
*Inside the border:* the gases of the reaction, all at one temperature. *Across it:* heat, at constant pressure.

At 298 K the heat capacities are 29.12 for nitrogen, 28.84 for hydrogen and 35.65 for ammonia, in J/(mol K). So
$$ \Delta C_p = 2 \times \qty{35.65}{} - \qty{29.12}{} - 3 \times \qty{28.84}{} = \qty{-44.3}{J/(mol K)}. $$
*A first answer.* Let us pretend that this number stays. From 298 K to 723 K are 425 K, so
$$ \Delta H(\qty{723}{K}) = -\qty{91.8}{} - \qty{0.0443}{} \times 425 = \qty{-110.6}{kJ/mol}. $$
*A better answer.* $\Delta C_p$ does not stay. Ammonia climbs in @fig:tab-cp, so the gap gets smaller, from −44 at 298 K to −21 at 723 K. The area between the curves is 13.9 kJ, and
$$ \Delta H(\qty{723}{K}) = -\qty{91.8}{} - \qty{13.9}{} = \qty{-105.7}{kJ/mol}. $$
This is what the two ways gave. The first answer has the right direction, and it goes too far by 5 kJ.
:::

::: figure fig:tab-area {fig=p3-03-delta-cp-as-area width=1}
The upper line is what the reactants cost, 1 mol of nitrogen and 3 mol of hydrogen. The lower one is what 2 mol of ammonia cost. The area between them is the change of $\Delta H$. Computed from [@janaf1998].
:::

@fig:tab-with-temperature has both answers at all temperatures from 298 K to 800 K. For a step of a hundred kelvin the simple one is good enough for most uses. For a furnace it is not.

::: figure fig:tab-with-temperature {fig=p3-03-heat-with-temperature width=1 interactive=p3-heat-and-temperature}
The heat of the ammonia reaction against the temperature. Full line: from the tables. Dashed line: with $\Delta C_p$ of 298 K for the whole way. In the moving figure you choose the temperature.
:::

## Why does ammonia climb? {#sec:tab-store}

@fig:tab-store has the idea in pictures. When you warm hydrogen or nitrogen, the molecules fly faster and tumble faster. That is all they can do at these temperatures. An ammonia molecule can also bend, like an umbrella in the wind. Below room temperature it hardly does. The hotter the gas, the more molecules bend, and the bending takes a share of the heat. So one more kelvin costs more.

::: figure fig:tab-store {fig=p3-03-why-more-ways-to-store width=1}
Where the heat goes in two gases. Both molecules fly and tumble. Ammonia also bends, more and more as the gas gets hotter. The arrows are for the idea and not to scale.
:::

Why does the bending wait for a higher temperature? The answer needs steps of energy, and it comes in volume P6. Here the measured curve is enough.

## A jump on the way {#sec:tab-jump}

The rule asks that nothing melts or boils. Hydrogen and oxygen make water. Below 100 °C the water is a liquid, and above it is steam. @fig:tab-jump has the heat of this reaction from 25 °C to 225 °C.

::: figure fig:tab-jump {fig=p3-03-jump-at-boiling width=0.95}
The heat of making 1 mol of water at 1 bar. At 100 °C the line jumps by the heat of boiling. Computed from [@janaf1998] and the heat capacity of liquid water.
:::

On the left the line climbs by 32 J/(mol K), for liquid water costs much to warm. Then comes a jump of about 41 kJ/mol, because steam leaves with the heat of boiling still in it. After the jump the line falls gently. So a line of a table is worth nothing without the state: is it water, or steam? The answer changes the heat by 15 percent.

::: check chk:tab-moves
1. @fig:tab-check-way has the heat capacities of two invented reactions, reactants against products. For each: does $\Delta H$ go up or down with temperature?
2. A reaction gives 100 kJ/mol at 300 K, and $\Delta C_p = +20$ J/(mol K). What is $\Delta H$ at 800 K? Does the reaction give more heat or less?
3. The two curves of @fig:tab-area come closer as it gets hotter. What does the full line of @fig:tab-with-temperature do at a temperature where they meet?
4. "At 723 K the ammonia reaction gives more heat, so it should be run hot." Which question does this sentence not ask?
:::

::: figure fig:tab-check-way {fig=p3-03-check-which-way-it-moves width=1}
For @chk:tab-moves. Two reactions, A and B. The full line is for the products, the dashed line for the reactants.
:::

So far you have kept the products at a chosen temperature and let the heat go. What if you do the opposite? Keep all the heat inside, and ask how hot the products get.
