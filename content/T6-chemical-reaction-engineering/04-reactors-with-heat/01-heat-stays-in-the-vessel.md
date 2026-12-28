---
title: The heat stays in the vessel
---

A mole of A reacts and gives 39 kJ. In one vessel the mixture gets as much warmer as a room does between a cool morning and noon. In another one the same 39 kJ bring it more than a hundred degrees up. It is the same heat. What is different?

## Who shares the heat? {#sec:wrm-who-shares}

When A reacts, the new molecule comes out of the event with a lot of motion. It hits its neighbours and gives it away, blow after blow. Soon all that is around has a part of it. So the question is not how much heat there is. The question is *how many share it*.

In a litre of water with 1 mol of A, each A has 55 molecules of water around it. In the gas of our bed each molecule of carbon monoxide has 9 companions. Three are steam, and six take no part.

::: definition def:wrm-companions (Heat capacity of the companions) {lean="none: a definition"}
$C_\mathrm{A}$ is the heat capacity of everything that travels with one mole of A in the feed, A itself included. Its unit is J/K for each mole of A.
:::

For the water it is 55.3 mol times 75.3 J/(K mol), about 4,160 J/K. For the gas it is 10 mol times 33 J/(K mol), 330 J/K. The gas has 13 times less to warm.

::: figure fig:wrm-rise-in-water-and-gas {fig=t6-04-rise-in-water-and-gas width=1}
One molecule of A with all its companions, in water and in the gas. Below: what the same 39 kJ do to each of them.
:::

Look at the lower part of @fig:wrm-rise-in-water-and-gas. The water gets warmer by 9 K. The gas gets warmer by 118 K. A thin solution is tame, because it has many companions. A strong solution has few of them, and so has a gas.

## The account {#sec:wrm-heat-account}

Now we write it down for a vessel with a flow. Draw a line around it, as you did for the moles (@fig:wrm-box-of-heat). In each second $\dot n_\mathrm{A}$ moles of A come in, with all their companions, at the temperature $T_0$. The share $X$ of them reacts. The stream leaves with $T$.

::: figure fig:wrm-box-of-heat {fig=t6-04-box-of-heat width=1}
The heat account of a vessel. Heat that the reaction makes is red and plain. Heat that goes through the wall is blue and wavy.
:::

::: law law:wrm-heat-balance (Heat balance of a vessel) {lean="none: a balance of nature, with one heat capacity for the whole stream"}
In a steady vessel the heat that the reaction makes and the heat that comes in through the wall warm up the stream:
$$ \dot n_\mathrm{A}\,X\,(-\Delta_\mathrm{r}H) + \dot Q = \dot n_\mathrm{A}\,C_\mathrm{A}\,(T - T_0) . $$ {#eq:wrm-heat-balance}
$\dot Q$ is positive when heat goes *into* the vessel. A cooler has a negative $\dot Q$.
:::

It is @eq:enr-flow with one simplification. We give the stream one heat capacity, the same for all temperatures and for all $X$. In a gas it changes a little on the way, and @sec:wrm-one-bed says what that costs.

For a closed pot nothing flows. Write $n_\mathrm{A}$ for the moles of A at the start in place of $\dot n_\mathrm{A}$, and $Q$ for the heat that has come in so far. Then the same line holds, from the start to any later moment.

Divide @eq:wrm-heat-balance by $\dot n_\mathrm{A}C_\mathrm{A}$, and solve for the temperature:
$$ T = T_0 + X\,\frac{-\Delta_\mathrm{r}H}{C_\mathrm{A}} + \frac{\dot Q}{\dot n_\mathrm{A}C_\mathrm{A}} . $$ {#eq:wrm-temperature}

Three things decide how warm the stream leaves: how warm it came, how much has reacted, and what went through the wall. The fraction in the middle has the unit of a temperature. It deserves a name.

::: definition def:wrm-adiabatic-rise (Adiabatic rise) {lean="none: a definition"}
The *adiabatic rise* of a mixture is the number of degrees by which it warms itself when all of A reacts and no heat goes through the wall:
$$ \Delta T_\mathrm{ad} = \frac{-\Delta_\mathrm{r}H}{C_\mathrm{A}} . $$ {#eq:wrm-adiabatic-rise}
:::

*Adiabatic* means that no heat passes the wall. For a flame you have met this number already, as the difference between a cold gas and the hottest flame that it can give (@def:enr-flame-temperature). Here it belongs to any mixture. It is a property of the *feed*, like its colour or its price. You can write it on the drum before you own a vessel.

## A pot of water, and a gas {#sec:wrm-pot-and-gas}

::: example ex:wrm-a-litre-of-water (The question of the first page)
*The question.* One litre of water holds 1 mol of A. All of it reacts and gives 100 kJ, and nothing leaves. How much warmer does it get?

*The companions.* One litre of water weighs about 1 kg and takes 4.18 kJ for each kelvin. So $C_\mathrm{A} = \qty{4.18}{kJ/K}$ for this one mole.

*The rise.* $\Delta T_\mathrm{ad} = 100/4.18 = \qty{23.9}{K}$. The middle answer was right.

*Look back.* From 20 °C the pot goes to 44 °C. That is a warm bath. With 4 mol in the same litre it would be 96 K, and the water would boil before it got there. The heat of each mole is the same. The solution is stronger.
:::

::: example ex:wrm-ten-percent-in-a-gas (The gas of the bed)
*The question.* A gas has 10 percent of carbon monoxide, 30 percent of steam and 60 percent of gases that take no part. In the bed runs the reaction
$$ \ce{CO + H2O <=> CO2 + H2} . $$
It is the water-gas shift, with which plants make hydrogen (@def:rfm-water-gas-shift). It gives 39 kJ for each mole of CO at 300 °C, computed from measured heats [@wagman1968]. A mole of the gas takes up about 33 J for each kelvin. What is the adiabatic rise?

*The companions.* One mole of CO comes with 10 mol of gas. So $C_\mathrm{A} = 10\times33 = \qty{330}{J/K}$.

*The rise.* $\Delta T_\mathrm{ad} = 39{,}000/330 = \qty{118}{K}$. We round it to 120 K and keep this number for the whole chapter.

*Look back.* Each percent of CO that disappears makes the gas about 12 K warmer. In a plant this is how one looks into a closed bed: with a row of thermometers.
:::

Another gas gives another number. The gas of @sec:rfm-hot-or-cool in Volume T4 has a little less CO than ours, 8.8 percent, and it would get only 98 K warmer. So its line is steeper. It also brings hydrogen and carbon dioxide of its own, and they stop the reaction sooner. Fed at 350 °C, its first bed ends at 421 °C (@ex:rfm-two-beds), and ours ends at 463 °C.

::: figure fig:wrm-check-what-warms {fig=t6-04-check-what-warms width=1}
For the first question below. In each row all of A reacts, and no heat leaves.
:::

::: check chk:heat-stays-in-the-vessel
1. Look at @fig:wrm-check-what-warms. What happens to the adiabatic rise in each of the four rows?
2. A solution has 0.5 mol/L of A in water, and A gives 60 kJ/mol. How large is the rise for all of A, and how large for one third of it?
3. A vessel gets 2 mol of A in a second. The heat of the reaction is 50 kJ/mol, and 80 percent reacts. How much heat does the cooler have to take, if the stream should leave as warm as it came?
:::
