---
title: One Sum That Knows Everything
---

A shop gives you a receipt. The names of the goods are torn off, and only the last line is left: 18.40. What was bought? Nobody can tell. A sum forgets its parts, and this is why shops print the long list too.

::: figure fig:prt-opening {fig=p6-03-opening-receipt width=1}
Two sums. Left: a torn receipt, from which nobody can find what was bought. Right: a strip with one sum for one molecule at three temperatures.
:::

On the right of @fig:prt-opening is another strip with sums. A molecule has two states, and the upper one lies 1 kJ/mol above the lower one. For three temperatures somebody added up two numbers. The results are 1.0902 at 50 K, 1.3004 at 100 K and 1.6697 at 300 K. That is all we know.

From this strip you will find the energy of a mole of these molecules at each temperature. You will find how much heat it takes to warm them, and the entropy, and how much work they can do. You need no list of the goods. How can a sum know more than its parts?

::: figure fig:prt-three-views {fig=p6-03-three-views-two-states width=1}
A sample with two states in three views. Left: it is warmed, and a thermometer shows the temperature. Middle: a hundred molecules sit on two levels. Right: the heat that one more kelvin takes, with a hump in the cold.
:::

@fig:prt-three-views shows the sample on a thermometer, on its ladder and on a graph. The graph has a hump. At 10 K the sample hardly takes heat, at 50 K it takes most, and at 300 K it has nearly stopped. The heat capacities of the crystals in P3 climbed when it got warmer. This one climbs and comes down again. At the end of the third section you can draw it by hand.

The answer to the question is short. This sum is not one number. It is a number *for each temperature*, and what it knows is in the way it changes.

## Goals

After this chapter you can:

- say in words what the sum $q$ counts, and work it out for two states, for three and for a ladder;
- find the share of each level, also when several states have one energy;
- get the mean energy from the shares, and once more from the slope of $\ln q$;
- say why the heat capacity of two states has a hump, and find the gap from its top;
- get the entropy and the Helmholtz energy, and say what each has to do with ways;
- say when a sample has $q^N$, and what changes when heat comes in and when a wall moves.

## Are you ready?

1. Two states lie one $kT$ apart. How many molecules are in the upper one for each hundred in the lower one?
2. Who loses ways when a molecule goes up?
3. What is $\mathrm{d}(\ln y)/\mathrm{d}T$, when $y$ depends on $T$?
4. What is $C_V$, as a slope?
5. A steel vessel stands in a room at a constant temperature. Which quantity gets smaller when something happens in it by itself?

The answers: 37 (@eq:bol-ratio). The store loses them (@law:bol-store). In question 3 it is $\frac1y\frac{\mathrm{d}y}{\mathrm{d}T}$, the change as a part of the whole. In question 4 it is the slope of $U$ against $T$ (@eq:acc-capacities). In question 5 it is $A = U - TS$ (@def:gib-helmholtz-energy).

## Predict

A molecule has two states. You make it hotter and hotter, without end. Which share of the molecules is then in the upper state: all of them, half, or as much as you want? Write it down with a reason. The first section has the answer.
