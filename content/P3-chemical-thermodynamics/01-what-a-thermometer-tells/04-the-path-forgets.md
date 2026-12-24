---
title: The path forgets
---

Two hikers meet in a hut on a mountain. One came up the short steep path, the other took the long way round the lake. Both started in the same village. Ask them how much higher the hut is than the village, and both must say the same, 800 m. Ask them how far they walked, and you get two answers.

::: figure fig:zer-two-hikers {fig=p3-01-two-hikers width=0.96}
Two paths from one village to one hut. The height that they gain is the same. The length of the way is not.
:::

Height belongs to the place. If you know where the hut is, you know its height, and it does not matter how you came. The length of the walk does not belong to any place. Nobody can stand in the hut and measure "the kilometres of the hut".

## Has it, or has crossed {#sec:zer-the-path-forgets}

The map of states works like the mountain. A gas at 20 L and 360 K has a pressure, a density and an energy. It has them no matter where it was an hour ago, because a system in equilibrium has no memory. We give such quantities a name.

::: definition def:zer-state-function (State function) {lean="none: a definition, with nothing to prove"}
A **state function** is a quantity that has one value in each equilibrium state of a system. So its change between two states depends only on the two states, and not on the way between them:
$$ \Delta X = X_\text{end} - X_\text{start}. $$ {#eq:zer-delta}
:::

Volume, pressure, temperature and mass are state functions. So is the internal energy $U$, as you will see in the next chapter. Heat and work are not. They are the kilometres of this story. Work is energy that crosses the border because something is pushed. Heat is energy that crosses it because of a difference in temperature. When the way is over, both have stopped, and what is left is the new state.

F1 has shown this with numbers in @sec:state-or-path. There a mole of gas grew from 10 L to 20 L on three ways, and it had 25 °C at both ends. The gas gave a different work on each way. Now we go one step further. This time the temperature is different at the end, so the energy changes too.

::: example ex:zer-two-ways-one-state (Two ways to one state)
*The system.* 1 mol of an ideal gas of single atoms, such as helium, in a cylinder. It starts at 10 L and \qty{300}{K} and ends at 20 L and \qty{360}{K}. The atoms of such a gas have only the energy of their motion, $U = \frac{3}{2}nRT$ (@sec:var-two-capacities).

*Way 1, warm first.* The piston is locked, and the gas is warmed from 300 K to 360 K. No work is done. The heat is $q = \frac{3}{2} \times \qty{8.314}{J/(mol.K)} \times \qty{1}{mol} \times \qty{60}{K} = \qty{748}{J}$. Then the gas expands slowly in a bath of 360 K. Its energy stays the same, so all the work that it does comes in as heat:
$$ w = -nRT \ln\frac{V_2}{V_1} = -\qty{8.314}{} \times \qty{360}{} \times \ln 2 \;\mathrm{J} = \qty{-2075}{J}, \qquad q = \qty{+2075}{J}. $$

*Way 2, expand first.* The gas expands slowly in a bath of 300 K. The same formula with 300 K gives $w = \qty{-1729}{J}$ and $q = \qty{+1729}{J}$. Then the piston is locked, and the gas is warmed with 748 J.

*The sums.* On way 1 the heat is $748 + 2075 = \qty{2823}{J}$ and on way 2 it is $1729 + 748 = \qty{2477}{J}$. The two differ by 346 J, and so do the works. But
$$ \qty{2823}{} - \qty{2075}{} = \qty{748}{J} \qquad \text{and} \qquad \qty{2477}{} - \qty{1729}{} = \qty{748}{J}. $$

*A look back.* The formula for $U$ gives the change without any way: $\frac{3}{2} \times 8.314 \times (360 - 300) = \qty{748}{J}$.
:::

::: figure fig:zer-two-ways-one-state {fig=p3-01-two-ways-one-state width=0.98 interactive=two-ways-one-state}
The two ways of @ex:zer-two-ways-one-state on the map of states. The area under the path is the work that the gas gives. Way 1 runs higher, because the gas is hot while it expands.
:::

Read @fig:zer-two-ways-in-numbers from right to left. The last column is easy: you need only the two ends. The other two columns you cannot fill in before somebody tells you the way. This is the reason why chemists love state functions. If you want $\Delta U$ for a process that nobody can follow, an explosion for example, choose a slow and simple way between the same two states, and calculate there. The real way does not matter. In Chapters 3, 5 and 6 you will do this many times.

::: figure fig:zer-two-ways-in-numbers {fig=p3-01-two-ways-in-numbers width=0.9}
The account of both ways in joules. A plus enters the gas, and a minus leaves it. Only the last column does not care about the way.
:::

## Three tests {#sec:zer-three-tests}

You meet a new quantity. How do you find out if it is a state function? There are three tests, and one that fails is enough.

**The question.** Can you find its value from the system as it is now, without its history? The volume, yes. The amount of heat that the stove has given, no.

**The round trip.** Go away from a state and come back to it. A state function has its old value again, so its changes add up to zero on each round trip. Go out on way 1 and come home on way 2. The temperature, the pressure and the energy return (@fig:zer-round-trip). The work does not: the gas has given 2075 J and got back 1729 J. In each round 346 J of heat go in and 346 J of work come out. A machine that does this again and again is an engine, and Chapter 4 looks at it.

::: figure fig:zer-round-trip {fig=p3-01-round-trip width=0.96}
One round, step by step: out on way 1, home on way 2. Left: what the gas has. Right: what has crossed the border since the start. The left curve closes and the right ones do not.
:::

**The small step.** The third test is for formulas. F1 has it in @eq:var-exact-test. Write a small change as $a\,\mathrm{d}x + b\,\mathrm{d}y$. If a function stands behind it, the slope of $a$ with $y$ equals the slope of $b$ with $x$. Let us use it with $T$ and $V$ as the two directions of the map. The heat pays for the energy and for the work that the gas gives, and in a slow step this work is $p\,\mathrm{d}V$ (@der:var-heat-capacities, step 3). With $p = nRT/V$ we have for the gas of single atoms
$$ \mathrm{d}U = \tfrac{3}{2}nR\,\mathrm{d}T + 0\,\mathrm{d}V, \qquad \text{heat} = \tfrac{3}{2}nR\,\mathrm{d}T + \frac{nRT}{V}\,\mathrm{d}V. $$ {#eq:zer-two-steps}

::: derivation der:zer-heat-not-exact (No function has the heat as its change)
1. For $U$ we have $a = \frac{3}{2}nR$ and $b = 0$. The slope of $a$ with $V$ is 0, because no $V$ is in it. The slope of $b$ with $T$ is 0. They are equal, and $U = \frac{3}{2}nRT$ is the function.
2. For the heat, $a$ is the same, and its slope with $V$ is 0.
3. But now $b = nRT/V$, and its slope with $T$ is $nR/V$. This is not 0.
4. So the test fails in every state, and no function of $T$ and $V$ has the heat as its change.
:::

::: lean der:zer-heat-not-exact
**A computer checked this.** Lean checked a little more. It did not use the test. It assumed that somebody has a function with the heat as its change, and led this to a contradiction, for any amount of gas. In the same way as for the work in F1, Chapter 6, the function cannot exist. Lean took from physics that $U = \frac{3}{2}nRT$ and $p = nRT/V$.
:::

::: figure fig:zer-small-steps {fig=p3-01-small-steps-and-exact width=0.96}
The test for the energy and for the heat of one mole of a gas of single atoms. The second row fails.
:::

There is a surprise in the second row, and you can try it with a pencil. Divide the heat by $T$. Then $a = \frac{3}{2}nR/T$ and $b = nR/V$. The slope of $a$ with $V$ is 0, and the slope of $b$ with $T$ is 0 as well. The test passes! This is only a hint, but here we can write the function down:
$$ \tfrac{3}{2}nR\ln T + nR\ln V. $$ {#eq:zer-heat-over-t}
Its slope with $T$ is $a$, and its slope with $V$ is $b$. So there *is* a state function behind the heat, if each small portion is divided by the temperature at which it enters. On both ways of the example it changes by $\frac{3}{2} \times 8.314 \times \ln\frac{360}{300} + 8.314 \times \ln 2 = 2.274 + 5.763$, and this is 8.04 J/K. We leave it there for now. It gets its name in Chapter 4, and it answers the question why coffee cools.

::: pitfall pit:zer-delta-heat (No Δ before heat and work)
Write $\Delta U$, $\Delta T$, $\Delta V$. But write $q$ and $w$, and not $\Delta q$ and $\Delta w$. The Δ says "value at the end minus value at the start". There is no heat at the start and none at the end, so there is nothing to subtract.
:::

::: check chk:the-path-forgets
1. @fig:zer-check-state-or-path has eight quantities. Which are state functions?
2. A mole of helium goes from 300 K to 360 K at a constant volume. Another mole gets there on a wild way, with much stirring and squeezing, and it ends in the same volume. Compare $\Delta U$, $q$ and $w$.
3. A gas goes out on way 2 and comes back on way 1. How much work has crossed the border after one round, and in which direction?
4. "This battery has 5 kJ of work in it." What does the battery have, and what does the speaker mean?
5. Test the small step $V\,\mathrm{d}T + T\,\mathrm{d}V$. Is there a function?
:::

::: figure fig:zer-check-state-or-path {fig=p3-01-check-state-or-path width=0.87}
For question 1. Which of the eight can you find out from the system as it is now?
:::

You have now the tools of this chapter: a temperature that all thin gases agree on, a border, a map of states, and a test for the quantities on it. The next chapter opens the account book for the energy.
