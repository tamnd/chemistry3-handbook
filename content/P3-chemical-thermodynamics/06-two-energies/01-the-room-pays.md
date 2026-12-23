---
title: The Room Pays
---

## Two bags, two accounts {#sec:gib-two-accounts}

Start with the cold bag. The border runs around the bag, and everything outside is the room, at 25 °C. Many cold bags have the salt ammonium nitrate in them. For one mole of it the tables give $\Delta H^\circ = 25.69$ kJ and $\Delta S^\circ = 108.7$ J/K (@ex:why-cold-pack). The room gives away the heat, so it loses entropy:

$$ \Delta S_\mathrm{room} = -\frac{\qty{25690}{J}}{\qty{298.15}{K}} = \qty{-86.2}{J/K}. $$

The sum is $108.7 - 86.2 = +22.5$ J/K. It is above zero, so the salt dissolves by itself.

Now the warm bag. One mole of iron takes oxygen from the air and becomes rust. We write the rust without the water in it: $\ce{Fe + 3/4 O2 -> 1/2 Fe2O3}$. The tables of NBS give $\Delta H^\circ = -412.1$ kJ and $\Delta S^\circ = -137.5$ J/K [@wagman1968]. A gas has gone into a solid, so the bag loses entropy. But the room gets the heat:

$$ \Delta S_\mathrm{room} = \frac{\qty{412100}{J}}{\qty{298.15}{K}} = \qty{+1382.2}{J/K}. $$

The sum is $1382.2 - 137.5 = +1244.7$ J/K. In one bag the salt pays and the room is in debt. In the other the room gets so much that the loss of the iron does not matter. @fig:gib-three-views-cold-bag shows the cold bag in three ways.

::: figure fig:gib-three-views-cold-bag {fig=p3-06-three-views-cold-bag width=1}
The cold bag in three views. The hand notices the cold. The ions leave their places in the crystal and spread through the water. The symbols say that $G$ falls.
:::

## Why the room needs no account of its own {#sec:gib-g-falls}

Look at where the two numbers of the room came from. Nobody measured anything in the room. We took $\Delta H$ of the bag, turned the sign, and divided by $T$. The room is so large that it knows only one thing about the bag, the heat. And this heat is written in the state of the bag. So the account of the room can be kept inside the bag. @fig:gib-from-two-accounts-to-one shows the way in three boxes.

::: figure fig:gib-from-two-accounts-to-one {fig=p3-06-from-two-accounts-to-one width=1}
From two accounts to one. The entropy of the room is a property of the bag in disguise.
:::

::: derivation der:gib-g-falls (Two energies that fall) {lean="none: the second law with one substitution"}
**The border.** The system is all that is inside the wall. The room around it has the constant temperature $T$, and the only work is the push of the surroundings on the wall. The second law says for each small step (@eq:one-clausius)
$$ \mathrm{d}S \ge \frac{\mathrm{d}q}{T}, \qquad\text{so}\qquad \mathrm{d}q - T\,\mathrm{d}S \le 0. $$ {#eq:gib-clausius-turned}

**An open cup.** The pressure is that of the air and it stays. Then the heat is the change of the enthalpy, $\mathrm{d}q = \mathrm{d}H$. Put it in:
$$ \mathrm{d}H - T\,\mathrm{d}S \le 0. $$
Since $T$ is constant, the left side is the change of one quantity, $H - TS$.

**A steel vessel.** The volume cannot change, so there is no work, and the heat is the change of the energy, $\mathrm{d}q = \mathrm{d}U$. Then
$$ \mathrm{d}U - T\,\mathrm{d}S \le 0, $$
and the left side is the change of $U - TS$.

**The result.** By itself, a system in open air can go only where $H - TS$ gets smaller, and a system in steel only where $U - TS$ gets smaller:
$$ \mathrm{d}G \le 0 \ \text{at constant } T, p; \qquad \mathrm{d}A \le 0 \ \text{at constant } T, V. $$ {#eq:gib-both-fall}
At rest the equals sign holds. The quantity has reached its lowest value.
:::

You know the first of the two from volume P2. Here it has got a proof that needs no atoms, and it has got a sister.

::: definition def:gib-gibbs-energy (Gibbs energy) {lean="none: a definition, with nothing to prove"}
$G = H - TS$. It is a function of state. At constant temperature and pressure $\Delta G = \Delta H - T\,\Delta S$.
:::

::: definition def:gib-helmholtz-energy (Helmholtz energy) {lean="none: a definition, with nothing to prove"}
The **Helmholtz energy** is $A = U - TS$. It is a function of state. At constant temperature $\Delta A = \Delta U - T\,\Delta S$.
:::

@fig:gib-a-or-g shows when to ask which. Look at the wall and not at the substance. If the wall gives way and the air presses on it, ask $G$. If the wall is rigid, ask $A$. Chemists work in open vessels most of the time, so tables have $G$. A person who burns a sample in a steel vessel, or who computes with a fixed box of molecules, needs $A$. The letter comes from the German word *Arbeit*, work, and @sec:gib-most-work shows why.

::: figure fig:gib-a-or-g {fig=p3-06-a-or-g width=0.85}
The wall decides. In an open cup the pressure is fixed and $G$ falls. In a rigid vessel the volume is fixed and $A$ falls.
:::

Now multiply the sums of the two bags by $-T$. For the cold bag, $-298.15 \times 0.0225 = -6.71$ kJ. For the warm bag, $-298.15\times1.2447 = -371.1$ kJ. These are the values of $\Delta G^\circ$, up to the rounding: −6.72 kJ and −371.1 kJ. So $\Delta G$ is not a new kind of energy that sits somewhere in the bag. It is the entropy of everything, multiplied by $-T$. The unit is the joule, and the subject is the second law. @fig:gib-room-pays has both parts as bars.

::: figure fig:gib-room-pays {fig=p3-06-room-pays width=1 interactive=room-pays}
Both accounts for four changes at 25 °C, each for one mole. The left bar is the system, the middle bar is the room, the right bar is their sum. Below stands the sum times $-T$, which is $\Delta G^\circ$.
:::

## Four cases {#sec:gib-four-cases}

The temperature stands in front of $\Delta S$ and not in front of $\Delta H$. So a change can be allowed in the cold and forbidden in the heat, or the other way round. Take $\Delta H$ and $\Delta S$ as constant. Then $\Delta G$ against $T$ is a straight line. It starts at $\Delta H$ at 0 K, and its slope is $-\Delta S$. @fig:gib-four-cases has the four kinds of line.

::: figure fig:gib-four-cases {fig=p3-06-four-cases width=1}
Four signs, four lines. The change can run where the line lies below zero. Two of the lines cross the zero, one never comes down, and one is always below.
:::

Where a line crosses the zero, the two directions are in balance:

$$ T = \frac{\Delta H}{\Delta S}. $$ {#eq:gib-turning}

For ice that melts this is $6007/21.99 = 273.2$ K, as it must be. For the cold bag it would be $25690/108.7 = 236$ K. Do not take this number to a freezer: the water in the bag is ice there, and the two values belong to 25 °C. The formula says that the bag stops working somewhere in the cold. It does not say where.

## The small circle {#sec:gib-standard-or-actual}

One more thing has to be kept apart. $\Delta G^\circ$ is the number of the table. It belongs to a change in which everything is in its standard state, with 1 mole of each ion in a litre. $\Delta G$ is the number of your bag at this moment. @fig:gib-standard-or-actual follows one bag. At the start there are few ions in the water, and $\Delta G$ is far below $\Delta G^\circ$. While the salt dissolves, $\Delta G$ climbs. When the crystals stop dissolving, it is zero, whatever the table says.

::: figure fig:gib-standard-or-actual {fig=p3-06-standard-or-actual width=1}
One bag, one $\Delta G^\circ$, and a $\Delta G$ that moves. The values for thin solutions use the rule of volume P2 for ions that do not notice each other.
:::

So $\Delta G^\circ$ is one number for one equation at one temperature, and it can be above zero for a change that runs. The direction hangs on $\Delta G$ without the circle. Chapter 8 joins the two with a formula, and Chapter 9 makes an equilibrium constant from it.

::: check chk:gib-room
1. @fig:gib-check-hot-or-cold has four changes. Which of them run by themselves at 25 °C? In which one does the room lose entropy?
2. A gas mixture reacts in a closed steel vessel in a bath of 25 °C. Which quantity falls, $G$ or $A$?
3. A change has $\Delta H < 0$ and $\Delta S < 0$. Does it help to warm it?
4. "The bag has lost 6.72 kJ of Gibbs energy, so somewhere there are 6.72 kJ of heat." What is wrong?
:::

::: figure fig:gib-check-hot-or-cold {fig=p3-06-check-hot-or-cold width=0.85}
Four changes at 25 °C, for the check above.
:::
