---
title: State or path
---

What did you write down before the first section? One mole of gas grows from 10 L to 20 L, and it has 25 °C at both ends. On way A a bath keeps it at 25 °C. On way B it is heated under a constant pressure first, and then it cools down with the piston locked. @fig:var-two-paths has both ways on the map, and a third one, C, on which the gas is cooled first.

::: figure fig:var-two-paths {fig=f1-06-two-paths width=0.85}
Three ways from one state to another. The thin lines are lines of equal pressure, as in @fig:var-contour-map. Green: the temperature is held. Violet: the pressure is held. Red-brown: the volume is held.
:::

On way B the gas gets as hot as 596 K, and on way C as cold as 149 K. At the end nothing of this is left. On each way the volume has grown by 10 L, the pressure has fallen by 1.24 bar, and the thermometer is back at 25 °C. Come into the room at this moment, and look at the cylinder as long as you like. You cannot find out which way the gas has taken.

Now ask how much work it has done.

::: example ex:var-paths (Three ways, three works)
The gas starts at \qty{2.479}{bar} and ends at \qty{1.239}{bar}. One litre times one bar is \qty{100}{J}.

*Way A.* The work is the area under the curve at 25 °C, and @ex:are-work found \qty{1718}{J} for it.

*Way B.* The piston moves only while the gas is heated, and then the pressure is \qty{2.479}{bar} all the time. This makes $\qty{2.479}{bar} \times \qty{10}{L} = \qty{2479}{J}$. A locked piston does no work, so the cooling adds nothing.

*Way C.* The piston moves only at the end, under \qty{1.239}{bar}. This makes \qty{1239}{J}.
:::

Way B gives twice as much work as way C. In @fig:var-work-areas you see it from the areas, before you read a number.

::: figure fig:var-work-areas {fig=f1-06-work-areas width=1 interactive=ways-and-work}
The same three ways, with the pressure over the volume. The work is the green area. The two ends are the same in all three, and the areas are not.
:::

And the heat? The particles of an ideal gas do not pull on each other. All the energy that they have is their motion, so it depends on the temperature and on nothing else. The temperature is the same at both ends, so the gas has as much energy as before. What it gave as work must have come in as heat: 1718 J on way A, 2479 J on way B and 1239 J on way C. In the language of @eq:hea-first-law, $q$ and $w$ are different on each way, and their sum $\Delta U$ is zero on all of them.

## Once round {#sec:var-loop}

P2 has a name for quantities like the volume, the pressure and the energy of the gas: they are state functions (@sec:hea-constant-pressure). Each state has one value of them, as each point of a hill has one height. Work is no such thing. There is no work *in* a gas. Work is something that has gone over the border on the way. So we write $\Delta V$ for the change of the volume, but there is nothing of which $w$ could be the change.

You see it best on a way that comes back to its start. Go out on way B and come home on way A, as in @fig:var-loop. The volume is 10 L again, the pressure is 2.479 bar again. Every state function has its old value. But the gas gave 2479 J on the way out, and it took only 1718 J on the way home. The other 761 J have gone out as work, and 761 J of heat have come in for them. Go round once more, and you get 761 J again.

::: figure fig:var-loop {fig=f1-06-loop width=0.65}
Out under a high pressure, and back in a bath of 25 °C. The state returns, and the work does not add up to zero. It is the area inside the loop.
:::

This is how an engine turns heat into work. If work were a state function, each loop would give zero, and there would be no steam engine and no power station that burns gas.

## Two orders {#sec:var-two-orders}

With the gas we knew everything, and we could draw the areas. But suppose that somebody gives you only a formula for a small step. Can you tell from it whether the total depends on the way?

The answer is in the table of nine pressures. Take its four corners, as in @fig:var-mixed-order. In the upper row, at 18 L, the pressure gains 92 mbar on 20 K. In the lower row, at 22 L, it gains only 76 mbar. So the gain itself has changed by −16 mbar. Now go down the columns first. On the left the pressure loses 244 mbar, and on the right 260 mbar. This change differs by −16 mbar as well.

::: figure fig:var-mixed-order {fig=f1-06-mixed-order width=0.78}
Four corners of the table, in bar, and the changes between them, in mbar. Compare the two rows, or compare the two columns.
:::

Is it an accident? No. Both times you have worked out the same sum from the same four numbers, $1.172 - 1.096 - 1.432 + 1.340$. You have only put the brackets in other places. Divide by the two steps, 20 K and 4 L, and you have the slope of a slope, −0.20 mbar for each kelvin and each litre.

::: theorem thm:var-schwarz (The order does not matter) {lean="none: a rule of calculus that the library Mathlib has, and the proofs of this volume use it"}
Let $f$ depend on $x$ and $y$, and let the slopes of its slopes have no jumps. Then
$$ \left(\frac{\partial}{\partial y}\left(\frac{\partial f}{\partial x}\right)_y\right)_x = \left(\frac{\partial}{\partial x}\left(\frac{\partial f}{\partial y}\right)_x\right)_y. $$ {#eq:var-schwarz}
:::

::: proof
Take a small rectangle with the sides $\Delta x$ and $\Delta y$. Add the values of $f$ at its four corners, two with plus and two with minus, as in the table. Put the brackets along the rows and divide by $\Delta x$ and $\Delta y$. When the steps shrink, you get the left side of @eq:var-schwarz. Put them along the columns, and you get the right side. The sum is one number, so the two sides are equal. That you may let the steps shrink in either order needs the condition on the jumps, and math3:N2 has this part in full.
:::

Test it with the volume of the gas, $V = nRT/p$. Its slope with $T$ is $nR/p$, and the slope of this with $p$ is $-nR/p^2$. In the other order, the slope with $p$ is $-nRT/p^2$, and the slope of this with $T$ is $-nR/p^2$ again.

## A test for a small step {#sec:var-exact}

Now let $T$ and $p$ be the two handles, and write two small steps beside each other: how much the volume grows, and how much work the gas gives. The first is a total change like @eq:var-total. The second is $p$ times the first.
$$ \mathrm{d}V = \frac{nR}{p}\,\mathrm{d}T - \frac{nRT}{p^2}\,\mathrm{d}p, \qquad p\,\mathrm{d}V = nR\,\mathrm{d}T - \frac{nRT}{p}\,\mathrm{d}p. $$ {#eq:var-two-steps}
The two look alike. Each is a number times $\mathrm{d}T$ plus a number times $\mathrm{d}p$. But only one of them comes from a surface.

::: definition def:var-exact (Exact differential) {lean="none: a definition, with nothing to prove"}
Let $a$ and $b$ depend on $x$ and $y$. The small step $a\,\mathrm{d}x + b\,\mathrm{d}y$ is an **exact differential** if there is a quantity $f$ whose total change it is. Then $a$ is the slope of $f$ with $x$, and $b$ is its slope with $y$.
:::

If there is such an $f$, the slope of $a$ with $y$ and the slope of $b$ with $x$ are the two sides of @eq:var-schwarz. So they are equal:
$$ \left(\frac{\partial a}{\partial y}\right)_x = \left(\frac{\partial b}{\partial x}\right)_y. $$ {#eq:var-exact-test}
If they are not equal, there is no $f$. You need not search for it.

::: derivation der:var-work (No function can give the work)
1. Take the work of a small step from @eq:var-two-steps. Here $a = nR$ and $b = -nRT/p$.
2. There is no $p$ in $a$, so its slope with $p$ is 0.
3. The slope of $b$ with $T$ is $-nR/p$. This is not 0 for any gas.
4. So the test fails in every state. There is no quantity of $T$ and $p$ whose change is the work.
:::

::: lean der:var-work
**A computer checked this.** Lean took a rectangle of temperatures and pressures, as small as you like, and checked that no quantity on it has the two slopes $nR$ and $-nRT/p$. Its way is a little different from the text. Suppose that there is such a quantity, and warm the gas from one temperature to another. The quantity then changes by $nR$ times the step, at every pressure. So this change does not depend on the pressure. But the two slopes with the pressure are different at the two temperatures, and that does not fit. The ideal gas went in as it is, and so did the outer pressure that is always equal to the pressure of the gas.
:::

@fig:var-exact-test has the two steps in one table. The volume passes, as it must.

::: figure fig:var-exact-test {fig=f1-06-exact-test width=1}
The test of @eq:var-exact-test for the volume and for the work, with $T$ and $p$ as the handles.
:::

How much work is hidden in the difference? Walk round a tile of 10 K and 0.01 bar, with one mole at 300 K and 1 bar. The change of the volume adds up to zero. The work adds up to the difference in the test, times the two sides:
$$ \frac{nR}{p} \times \qty{10}{K} \times \qty{0.01}{bar} = \qty{0.83}{J}. $$

@fig:var-tiles shows why this small number decides everything. Two ways between the same states have a field of tiles between them. Walk round each tile, and add up all the walks. Each inner edge is used twice, once in each direction, and cancels. Only the outer edge is left, and it is one way out and the other way back. So if every tile gives zero, any two ways give the same total. This is the other direction of the test: a step that passes it everywhere, on a map without holes, belongs to a state function.

::: figure fig:var-tiles {fig=f1-06-tiles width=0.48}
Two ways, and the tiles between them. Along an inner edge two neighbours walk against each other.
:::

::: remark rem:var-stroke (A d with a stroke)
Many books write đ$w$ or $\delta w$ for a small amount of work, to warn you that it is no small change of anything. We write $-p\,\mathrm{d}V$ and say what is done on the way.
:::

::: check chk:state-or-path
1. A gas goes out on way B and comes back on way C. How much work has it given in total, and how much heat has it taken?
2. Which of these are state functions of the water in a pot: its density, the heat that the stove has given, its temperature, the time on the stove?
3. Test the two steps $y\,\mathrm{d}x + x\,\mathrm{d}y$ and $y\,\mathrm{d}x - x\,\mathrm{d}y$. For the one that passes, find the function.
4. "A hot gas contains much work." Say it better.
5. The volume in a table was measured by two students, and one of them went to the state by another way. May the two numbers differ for this reason?
:::

There is good news in this for chemists. If you know that a quantity is a state function, you may work it out on the way that suits you best, even on a way that no gas has ever gone. But the heat is not so kind. It was different on each of the three ways. Then what does it mean to say how much heat a gas needs for one kelvin?
