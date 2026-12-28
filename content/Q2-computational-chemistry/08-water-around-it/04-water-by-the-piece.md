---
title: Water by the piece
---

The smooth body has no hydrogen bonds. So put some back: take one, three or six real water molecules, and compute them together with the ion. In this section you see what this repairs, what it costs, and why more pieces do not always give a better answer.

## What the smooth body cannot show {#sec:sur-hydrogen-bond-lost}

@sec:sur-half ended with a puzzle. For the ball of Born, alcohol and water are nearly the same liquid. In a glass they are not: table salt dissolves in water, and hardly at all in alcohol.

::: figure fig:sur-hydrogen-bond-lost {fig=q2-08-hydrogen-bond-lost width=1}
The same chloride ion, twice. Left: real water molecules, each with one hydrogen atom pointed at the ion, and each also holding on to its neighbours. Right: the smooth body, with the same permittivity all round.
:::

Look at the left side of @fig:sur-hydrogen-bond-lost. A hydrogen bond has a direction and a partner. The hydrogen atom of the water comes much closer to the ion than the middle of the molecule, and a little of the ion's cloud goes over to the water. Then the number of partners counts. A water molecule has two hydrogen atoms to give, in a small volume. A molecule of ethanol has one, and it brings two carbon atoms with it that take up room and give nothing.

None of this is in $\varepsilon_\mathrm{r}$. A fitted model such as SMD hides a part of it in its radii and in the first-layer part, and for many neutral molecules this is enough. It fails first where a small place holds much charge: at ions, at a pass where a charge moves, and at a group that holds one certain water molecule.

::: definition def:sur-explicit (Explicit solvent) {concept=explicit-solvent lean="none: a definition, with nothing to prove"}
In a calculation with **explicit solvent** some or all molecules of the solvent have their own atoms, with places and energies, like the molecule that you ask about.
:::

You can have both at once: a few molecules by the piece, and the smooth body around the whole cluster. People call it a *cluster-continuum* calculation.

## One, three, six {#sec:sur-clusters}

Take a chloride ion in empty space and add water molecules, one after the other. P1 found 59 kJ/mol for the first one, from a charge and a dipole on paper (@ex:sti-ion-in-water). What do you expect for the sixth? It finds the same charge, but five others are there already. They have all turned one hydrogen atom to the ion. So their dipoles point the same way, and neighbours that point the same way push each other. The newcomer has to stand in this crowd or go to the outside. So each new one should bring less than the first. (Our run for one to six molecules is one of those in @rem:sur-to-come.)

Now go from the cluster to the liquid. You need a cycle again, and each step has a trap.

::: example ex:sur-cycle (From a cluster to an ion in water)
*You have a chloride ion with $n$ water molecules in the gas. How do you get* $\Delta G_\mathrm{hyd}$ *of the ion itself?*

1. *Build the cluster in the gas.* $\ce{Cl-} + n\,\ce{H2O} \to \ce{Cl(H2O)}_n^-$. The energy falls. But $n$ free molecules lose their freedom, so the warm part of the Gibbs energy rises. Each of the $n$ molecules also has to be pressed from 1 bar to 1 mol/L, and this is worth 7.96 kJ/mol for each one, in favour of the cluster.
2. *Put the cluster into the smooth body.* It is a larger ion now, so it gains less than the bare ion would.
3. *Take the $n$ molecules out of liquid water.* You did not find them in the gas. In water they were held by their neighbours, so each one costs its own energy of hydration with the sign turned. A part comes back. One litre of water has 55.3 moles of them and not one, and it is easy to take from a full shelf. This is worth $RT\ln 55.3 = \qty{9.95}{kJ/mol}$ for each molecule, in favour of the cluster.

The sum of the three steps is $\Delta G_\mathrm{hyd}$ of the ion. If you forget the 55.3, the result comes out 10 kJ/mol too high for each molecule. With six of them that is 60 kJ/mol.
:::

Now do this for $n = 0, 1, 2$ and so on, and draw the sum against $n$. If the method were perfect, the line would be flat. The number of molecules that *you* take out of the water cannot change what the ion gains. So the wandering of the line is a measure of the error, and it is free: you need no flask to see it.

## Why more is not always better {#sec:sur-more}

Six molecules know more than three. Should the answer not get better with each one? Three things work against it.

*Shapes.* One molecule has one good place at the ion. Six molecules have many ways to stand, and some of them are nearly as good as the best one.

This problem is known to you from Chapter 7: with many shapes close together, the lowest one does not speak for all. In real water the six molecules also change places all the time, and no cluster that stands still shows that.

*Warm parts.* Each molecule that you fix adds soft motions, in which it rocks and slides. For soft motions the usual formula of a stiff spring is poor (Chapter 5). An error of 2 kJ/mol for each molecule makes 12 for six.

*The surface.* In a cluster in the gas, water molecules at the outside hold on to each other, because there is nothing else to hold. In the liquid they would turn outward to other water. So the cluster has the wrong shape for the place where you put it in the end.

::: pitfall pit:sur-one-more (One more until it fits)
You add water molecules one at a time, and with four of them the computed value agrees with the measured one. You stop and write "four water molecules are needed". But such a line goes up and down, and it may cross the measured value by chance. Say *before* you begin how many molecules you will take, and why. A good reason is a place in the molecule. "Three, because the ion has three atoms that hold a hydrogen bond" is one.
:::

When do you need pieces at all? A few rules of thumb:

- *Smooth body first,* for neutral molecules and for differences between molecules of one kind.
- *A few pieces,* when a water molecule has a job: it holds a small charge, it passes a proton on, or it sits in a certain place that an experiment has shown.
- *A full box,* when you ask about the water itself, about many shapes, or about anything that needs an average over time.

## The price of a box {#sec:sur-price}

Why not always the full box? Look at one that has been paid for. In 2019 two chemists computed the reaction of our first page with 740 water molecules in a box [@tiradorives2019]. The water was made of balls and springs with fixed charges (Chapter 9). Only the chloride ion and the chloromethane were computed with a quantum method, six atoms in all.

::: figure fig:sur-price-of-a-box {fig=q2-08-price-of-a-box width=1}
Atoms and calculations for one shape in a smooth body, and for the full box of the calculation of 2019. The scale goes in steps of a hundred.
:::

::: example ex:sur-price (A billion small calculations)
*The box needed* $1.05\times10^9$ *quantum calculations of the six atoms, and 84,000 hours on one processor core. How long did each calculation take, and how long would one core have worked?*

*Each one.* $84{,}000 \times 3600 / 1.05\times10^9 = \qty{0.29}{s}$.

*One core.* $84{,}000 / 8766 = 9.6$ years. A thousand cores do it in three and a half days.

*And with real water in the quantum part?* The authors estimate that the first layer at the pass, about 20 water molecules, would make it 3000 times as long.
:::

So a third of a second is multiplied by a billion, because molecules in a liquid move and you must take an average over their places. A smooth body *is* such an average, made by nature, and measured once as one number. That is what you save, and it is also what you give up.

::: figure fig:sur-check-smooth-or-pieces {fig=q2-08-check-smooth-or-pieces width=1}
Five tasks. For each one, choose the smooth body, a few molecules by the piece, or a full box.
:::

::: check chk:water-by-the-piece
1. Choose for the five tasks of @fig:sur-check-smooth-or-pieces, with one reason each.
2. In step 2 of @ex:sur-cycle the cluster gains less from the smooth body than the bare ion. How does the ball of Born explain this?
3. Somebody draws the sum of @ex:sur-cycle against $n$, and the line is not flat. Which of the two is wrong, the ion or the calculation? How do you know?
4. A friend took the six water molecules from a gas with 1 mol/L and forgot step 3. The vapour over water at 25 °C has 0.00128 mol/L. By how much is his result too low, for each molecule?
:::
