---
title: One floor for all
---

Chapters 2 to 6 counted the energy of each molecule from its own lowest level. That was right, as long as one kind of molecule was in the vessel. Now two kinds shall change into each other. Whose lowest level is zero?

## Two shapes in one vessel {#sec:keq-one-vessel}

Take the smallest case. A molecule can have two shapes, X and Y, and it can go from one to the other. Each shape has its own ladder of levels. But it is *one* molecule. At each moment it sits on one of the levels of X or on one of the levels of Y. So there is only one long list of states, and Boltzmann shares them out as always (@law:prt-share).

For this all energies must count from the same place. We take the atoms, far apart and at rest. From there each molecule lies below zero, by the energy that is needed to pull it to pieces.

::: figure fig:keq-two-ladders {fig=p6-07-two-ladders-one-floor width=1}
Two shapes of one molecule on one scale of energy. Zero is the separate atoms at rest. The lowest level of Y lies higher than that of X by $\Delta E_0$, and its levels lie closer.
:::

::: definition def:keq-delta-e0 (The difference of the floors) {lean="none: a definition, with nothing to prove"}
The *floor* of a molecule is its lowest level. $\Delta E_0$ is the sum of the floors of the products less the sum of the floors of the starting substances, for one mole of the reaction as it is written. It is the heat of the reaction at 0 K.
:::

Now split each sum into two parts. The sum $q$ stays as it was, counted from the molecule's own floor. The height of the floor goes into one factor in front. Then the share of Y against the share of X is
$$ \frac{N_\mathrm{Y}}{N_\mathrm{X}} = \frac{q_\mathrm{Y}}{q_\mathrm{X}}\;\mathrm{e}^{-\Delta E_0/(RT)}. $$ {#eq:keq-two-shapes}

This is an equilibrium constant, and there is nothing in it but a count. *How many states of Y are open, how many states of X, and what does the step from floor to floor cost?*

::: figure fig:keq-open-states {fig=p6-07-ratio-of-open-states width=1}
The two ladders of @fig:keq-two-ladders at two temperatures. The length of each bar is the factor of Boltzmann, counted from the floor of X. The sum of the bars of Y, divided by the sum of all bars, is the share of Y.
:::

::: example ex:keq-ten-doors (Ten times as many doors)
Y lies 5.0 kJ/mol higher than X, but it has ten times as many open states. (The numbers are invented.) At 200 K
$$ \frac{N_\mathrm{Y}}{N_\mathrm{X}} = 10\times\mathrm{e}^{-5000/(\qty{8.314}{}\times200)} = 10\times\qty{0.0494}{} = \qty{0.494}{}. $$
So one third of the molecules are Y. At 500 K the factor of the floor is 0.300, the ratio is 3.0, and three quarters are Y. Half and half it is when the floor takes just what the doors give:
$$ \mathrm{e}^{-\Delta E_0/(RT)} = \frac{1}{10}, \qquad T = \frac{\Delta E_0}{R\ln10} = \frac{\qty{5000}{J/mol}}{\qty{8.314}{J/(mol.K)}\times\qty{2.303}{}} = \qty{261}{K}. $$

*Look back.* However hot it gets, Y never gets more than ten of eleven. In the hot limit the price is nothing, and only the doors count.
:::

::: figure fig:keq-floor-doors {fig=p6-07-floor-against-doors width=1}
The share of Y against the temperature, for the shapes of @ex:keq-ten-doors. In the cold the floor decides, and in the heat the number of states.
:::

@sec:prt-balance had this contest already, as low energy against many ways. Here it decides which *substance* you find in the vessel.

::: figure fig:keq-move-floor {fig=p6-07-move-the-floor width=1 interactive=move-the-floor}
Change the floor of Y, the distance of its steps and the temperature, and watch the share of Y. The picture on paper shows three settings.
:::

## A reaction of a gas {#sec:keq-one-reaction}

In $\ce{H2 + D2 <=> 2 HD}$ no molecule changes into another one. Two molecules go, and two others come. So the list of states belongs to the whole vessel, and we need $Q$. We let the reaction go one single step and ask what it does to the count.

::: derivation der:keq-ratio (One step of the reaction) {lean="none: a ratio of two products in the limit of many molecules, on the count of Chapter 4"}
1. The vessel holds three gases that do not feel each other. Each has the sum of @law:mon-no-names, and the three sums multiply. The part of $\ce{H2}$ is $q_\mathrm{H_2}^{N}/N!$ with $N = N_\mathrm{H_2}$, and the others look the same. The floors give one more factor for each molecule.
2. Take away one $\ce{H2}$. Then $q_\mathrm{H_2}^N/N!$ becomes $q_\mathrm{H_2}^{N-1}/(N-1)!$. It has changed by the factor $N_\mathrm{H_2}/q_\mathrm{H_2}$. For $\ce{D2}$ it is the same.
3. Add two $\ce{HD}$. For large numbers this gives the factor $q_\mathrm{HD}^2/N_\mathrm{HD}^2$.
4. The floors have changed by $\Delta E_0/N_\mathrm{A}$. So one step of the reaction multiplies $Q$ by
$$ \frac{q_\mathrm{HD}^2}{q_\mathrm{H_2}\,q_\mathrm{D_2}}\;\mathrm{e}^{-\Delta E_0/(RT)}\times\frac{N_\mathrm{H_2}\,N_\mathrm{D_2}}{N_\mathrm{HD}^2}. $$
5. At equilibrium $A$ is as small as it can be, and $A = -kT\ln Q$ (@eq:prt-big-helmholtz). So $Q$ is as large as it can be. At the top of a hill one small step changes nothing. The factor of line 4 is then 1.
:::

So
$$ \frac{N_\mathrm{HD}^2}{N_\mathrm{H_2}\,N_\mathrm{D_2}} = \frac{q_\mathrm{HD}^2}{q_\mathrm{H_2}\,q_\mathrm{D_2}}\;\mathrm{e}^{-\Delta E_0/(RT)}. $$ {#eq:keq-hd}

Read it in words. At equilibrium each side of the reaction fills its open states equally well. No force pulls the gas to this mixture. This mixture has the most ways, and all others have fewer.

For a reaction with a different number of molecules on its two sides, the volume does not drop out. Each $q$ grows with the room, for a larger box has more states of flight (@law:mon-q). Tables take one bar as the standard. So we give each molecule the room that its gas has at 1 bar, and divide the sum by the number of moles. Call this $q^\circ$. It has the unit 1/mol.

::: law law:keq-ratio (The constant from the sums) {lean="none: the derivation before it, with the gas law for each pressure"}
For a reaction of ideal gases with the numbers $\nu_i$, products positive and starting substances negative,
$$ K = \prod_i\left(\frac{q_i^\circ}{N_\mathrm{A}}\right)^{\nu_i}\mathrm{e}^{-\Delta E_0/(RT)}. $$ {#eq:keq-ratio}
Here $q_i^\circ$ is the sum over the states of one molecule, counted from its own floor, in the room of one mole at 1 bar. It is given for one mole.
:::

What is $q^\circ/N_\mathrm{A}$? It is the number of open states *for each molecule* of a gas at 1 bar. Chapter 4 called them chairs (@ex:mon-chairs). You get it from three things that you can compute:
$$ \frac{q^\circ}{N_\mathrm{A}} = \frac{kT}{p^\circ\,\Lambda^3}\;q_\mathrm{rot}\;q_\mathrm{vib}\;q_\mathrm{el}. $$ {#eq:keq-chairs}
The first factor is the room of one molecule at 1 bar, $kT/p^\circ$, measured in cubes of the thermal wavelength $\Lambda$.

::: figure fig:keq-standard-pressure {fig=p6-07-standard-pressure-in-q width=1}
The open states for each molecule at 25 °C and 1 bar, for six gases of this chapter. Flying gives most of them. Turning gives a small factor to $\ce{H2}$ and a large one to $\ce{I2}$.
:::

::: figure fig:keq-from-a {fig=p6-07-from-a-to-k width=1}
The road from the levels to the constant. Each arrow says what you do, and each box where you met it.
:::

P3 has the same road in its own words, with $\Delta G^\circ = -RT\ln K$ (@der:ext-k-from-g). Put @eq:keq-ratio into it and you can read each part. The floors are the heat at 0 K. The ratio of the states holds the entropy, and also the heat that the products need more on the way up from 0 K.

## How the constant moves {#sec:keq-slope}

What does $K$ do when it gets warmer? Take the slope of $\ln K$ against $T$. The floor gives $\Delta E_0/(RT^2)$. Each $\ln q$ gives the mean energy of its molecule, divided by $RT^2$ (@law:prt-energy). The room for one molecule, $kT/p^\circ$, grows with $T$ and gives one more $RT$ for each mole of gas. Together these are the heat of the reaction at this temperature.

::: law law:keq-vant-hoff (The slope is a heat) {lean="none: one derivative of a logarithm, compared with the law of P3"}
$$ \frac{\mathrm{d}\ln K}{\mathrm{d}T} = \frac{\Delta H^\circ}{RT^2}, \qquad \Delta H^\circ = \Delta E_0 + \sum_i\nu_i\left(U_i + RT\right). $$ {#eq:keq-vant-hoff}
$U_i$ is the mean energy of one mole above its own floor.
:::

P3 found the first half with entropy and with no molecule in sight (@eq:sqz-van-t-hoff-t). Now you see why it must hold. A higher temperature opens more states on *both* sides. The side whose molecules carry more energy gains more.

::: check chk:keq-which-side
@fig:keq-which has three pairs of ladders. For each pair say which side has more molecules in the cold and which in the heat. In which pair does the favourite never change?
:::

::: figure fig:keq-which {fig=p6-07-check-which-is-favoured width=1}
Three pairs of ladders, each on one scale of energy. X stands on the left, Y on the right.
:::
