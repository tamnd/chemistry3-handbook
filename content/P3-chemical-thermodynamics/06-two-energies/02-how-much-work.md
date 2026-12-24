---
title: How Much Work?
---

## The most that a change can give {#sec:gib-most-work}

A balloon with hydrogen can burn in a second, with a bang and a flame. The same hydrogen can go through a fuel cell and drive a bus. The gas is the same, the oxygen is the same, and the water at the end is the same. @fig:gib-burn-or-cell shows both ways. What is the most that a bus can get?

::: figure fig:gib-burn-or-cell {fig=p3-06-burn-or-cell width=1}
One mole of hydrogen goes two ways between the same two states. In the flame all comes out as heat. In the best cell most of it comes out as electric work.
:::

Chapter 4 has an answer for engines: the share is $1 - T_\mathrm{c}/T_\mathrm{h}$, and a hot bath has to be there. A cell has no hot bath. It works at one temperature, that of the room. So it is no engine in the sense of Chapter 4, and the limit of Carnot says nothing about it. But the second law still does.

::: derivation der:gib-most-work (Work at one temperature) {lean="none: the two laws and one substitution"}
**The first law.** The system gets heat and work: $\mathrm{d}U = \mathrm{d}q + \mathrm{d}w$. The work has two parts. One is the push of the air, $-p\,\mathrm{d}V$. The rest is all other work, for example electric work. We call it $\mathrm{d}w'$.

**The second law.** By @eq:gib-clausius-turned the heat that comes in cannot be more than $T\,\mathrm{d}S$. So
$$ \mathrm{d}U \le T\,\mathrm{d}S - p\,\mathrm{d}V + \mathrm{d}w'. $$

**Constant $T$ and $p$.** Bring the first two terms to the left. There stands $\mathrm{d}(U + pV - TS)$, and this is $\mathrm{d}G$:
$$ \mathrm{d}G \le \mathrm{d}w'. $$
The work that *you* get is $-w'$. Turn the signs:
$$ -w' \le -\Delta G. $$ {#eq:gib-most-work}

**Constant $T$ only.** Bring $T\,\mathrm{d}S$ to the left. Then the whole work counts, that of the air too:
$$ -w \le -\Delta A. $$ {#eq:gib-most-work-a}
The equals signs hold for a slow path that can turn round at each moment.
:::

In words: $-\Delta G$ is the most work that a change can give at constant temperature and pressure, beyond pushing the air. $-\Delta A$ is the most work of every kind. Now you see why Helmholtz's quantity has the letter of the German word for work.

::: example ex:gib-hydrogen (Hydrogen: heat or work)
**The border** runs around the cell with its gases. Everything starts and ends at 25 °C and 1 bar: $\ce{H2(g) + 1/2 O2(g) -> H2O(l)}$, for one mole of water.

**The numbers** come from the CODATA table [@cox1989]. The enthalpy is $\Delta H^\circ = -285.83$ kJ. The entropy is
$$ \Delta S^\circ = \qty{69.95}{} - \qty{130.68}{} - \tfrac12\times\qty{205.15}{} = \qty{-163.3}{J/K}. $$
So $T\,\Delta S^\circ = 298.15\times(-0.1633) = -48.69$ kJ, and
$$ \Delta G^\circ = -\qty{285.83}{} + \qty{48.69}{} = \qty{-237.14}{kJ}. $$

**In a flame.** The work is zero, and 285.8 kJ go to the room as heat.

**In the best cell.** Up to 237.1 kJ come out as electric work. The other 48.7 kJ go to the room as heat, and they have to go. The system loses 163.3 J/K. The room must gain at least as much, and for this it needs $298.15\times0.1633 = 48.69$ kJ.

**The share** is $237.14/285.83 = 0.830$. An engine with a share of 83.0 % between a flame and a room of 25 °C would need a flame of at least 1750 K with no gap anywhere.
:::

::: example ex:gib-methane (Natural gas)
**The border** runs around the cell again: $\ce{CH4 + 2 O2 -> CO2 + 2 H2O(l)}$ at 25 °C. The tables give −890.4 kJ for $\Delta H^\circ$ and −817.9 kJ for $\Delta G^\circ$ [@cox1989; @wagman1968].

The share is $817.9/890.4 = 0.919$. So for each 100 J of heat of a gas stove, 91.9 J of work were possible. The station of Bouchain at the end of Chapter 4 has a share of 62 % [@wikipediacombinedcycle2026]. Such stations usually count from the smaller heat, the one with steam at the end, 802.3 kJ. If this one does so too, it gets about 56 J out of our 100 J.
:::

## Heat is no limit {#sec:gib-heat-is-no-limit}

@fig:gib-share-as-work puts four fuels side by side. The share is 83.0 % for hydrogen, 91.9 % for methane, 96.7 % for methanol, and for carbon it is 100.2 % [@wagman1968]. A cell with carbon could give more work than the heat of the fire. Is this a mistake?

::: figure fig:gib-share-as-work {fig=p3-06-share-as-work width=1}
Heat of the fire and most work for one mole of four fuels, with liquid water at the end. The last pair has a taller bar for the work.
:::

No. The heat is $-\Delta H$ and the most work is $-\Delta G$, and between them stands $T\,\Delta S$. If the system gains entropy, the room may lose some, and it pays with heat. This heat goes into the cell and comes out as work. Carbon that burns only half the way shows it best: $\ce{C + 1/2 O2 -> CO}$. Half a mole of gas goes in and one mole comes out. The enthalpy falls by 110.5 kJ and the Gibbs energy by 137.2 kJ. In the best case the cell takes 26.6 kJ from the room, and all of it becomes work, as @fig:gib-more-work-than-heat shows.

::: figure fig:gib-more-work-than-heat {fig=p3-06-more-work-than-heat width=1}
A change that gains entropy. The best cell gives 137.2 kJ of work for one mole of carbon. Of these, 110.5 kJ come from the carbon and 26.6 kJ come as heat from the room.
:::

Does this break the sentence of Kelvin? It would, if the heat of one bath became work *as the only result*. But here carbon has become carbon monoxide, a poisonous gas. The cell does not come back to its start, and nobody can do the trick a second time with the same carbon.

## Haste costs {#sec:gib-haste}

"At most" is a hard word. You reach the limit only when the current is so small that the bus does not move. The reason is the one of Chapter 4: a slow path can turn round, and a real one cannot (@sec:one-small-gap).

A small model shows the price. Say that the best voltage is 1.23 V, and that each ampere eats up 0.2 V inside the cell. With the current $I$ the cell delivers the voltage $1.23 - 0.2\,I$. The work for one mole falls in the same way, because the same number of electrons passes. The power is voltage times current, and it has a top in the middle. There half of the work is lost. @fig:gib-fast-loses has both curves.

::: figure fig:gib-fast-loses {fig=p3-06-fast-loses width=1}
A model cell. The share of the best work falls from 100 % with the current. The power rises first and falls then. At its top the share is one half.
:::

This is the choice behind each battery: much work or fast work. Real cells lose in more ways than one, and volume P7 takes them apart.

## Sugar and a leg {#sec:gib-muscle}

A muscle works at 37 °C all over. There is no hot side and no cold side worth the name, so it cannot be a heat engine. It is another kind of machine, one that lives on $\Delta G$. For one mole of glucose that burns to carbon dioxide and liquid water, $\Delta H^\circ = -2805.0$ kJ [@nistglucose2026]. The entropies of the tables give $\Delta S^\circ = +262.3$ J/K [@nistglucose2026; @cox1989], so at 25 °C

$$ \Delta G^\circ = -\qty{2805.0}{} - \qty{298.15}{}\times\qty{0.2623}{} = \qty{-2883.2}{kJ}. $$

For one gram it is $2883.2/180.16 = 16.0$ kJ. How much of it turns into work is a question for the muscle and not for the law. @fig:gib-muscle-account counts with a quarter, a round number of ours for a hard ride on a bicycle. Then 4.0 kJ lift you. The enthalpy of the gram falls by $2805.0/180.16 = 15.6$ kJ, so the other $15.6 - 4.0 = 11.6$ kJ warm you and the room. This is why you sweat.

::: figure fig:gib-muscle-account {fig=p3-06-muscle-account width=1}
One gram of glucose in a leg. The Gibbs energy sets the most work. The share of one quarter is an assumption for this drawing.
:::

::: check chk:gib-work
1. In @fig:gib-check-most-work a battery gives 180 kJ of work for one mole, and its $\Delta G$ is −200 kJ. Is this allowed? And 210 kJ?
2. For this battery $\Delta H = -230$ kJ. How much heat goes to the room when it runs as slowly as possible? And how much when it runs down and does no work at all?
3. A reaction in open air has $\Delta G = 0$. How much work can it give?
4. Why does the limit of Carnot not hold for a battery?
:::

::: figure fig:gib-check-most-work {fig=p3-06-check-most-work width=0.85}
A battery with its numbers, for the check above.
:::
