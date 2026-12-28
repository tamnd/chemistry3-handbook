---
title: A loop that remembers
---

"It remembers a little" is no number, and a maker of speakers needs numbers. So a laboratory puts the material into a coil, changes the current slowly, and writes down what the material answers. The curve that comes out is the passport of a magnet.

## One walk round {#sec:dom-one-walk-round}

The coil gives the field $H$. The answer is the magnetization $M$, which we write as $\mu_0M$ in tesla. Follow the point in @fig:dom-walk-round-the-loop.

Start with a strong field to the right. All moments point along it, and the answer is as large as it can be. Now make the field weaker and weaker, down to zero. In a hard magnet the answer hardly falls. Without any field from outside, most of the order is still there.

Now turn the current round, so that the field points against the magnet. At first little happens. The walls are held, or there are no walls at all. Then, in a small range of fields, one grain after the other gives up. The magnetization falls to zero and goes on to the other side. With a strong field to the left all moments point to the left.

On the way back the same thing happens, mirrored. The two ways are not the same way. At one and the same field the magnet has two answers, and the past decides which one you get.

::: definition def:dom-hysteresis (Hysteresis) {lean="none: a definition, with nothing to prove"}
A material shows **hysteresis** when its answer to a field depends on the fields before. The closed curve that it draws while the field goes up and down is called a loop.
:::

::: figure fig:dom-walk-round-the-loop {fig=m3-08-walk-round-the-loop width=1 interactive=walk-round-the-loop}
A walk round the loop of a hard magnet, with four stops. Beside each stop stand the domains at that moment. A model, and not a measurement.
:::

## Three numbers {#sec:dom-three-numbers}

Three numbers tell most of the story, and the loop shows them as two lengths and an area.

::: figure fig:dom-three-numbers-of-a-loop {fig=m3-08-three-numbers-of-a-loop width=1}
A loop and its three numbers. The height at zero field is what stays. The width to the left is what it takes to turn the magnet. The area inside is the heat of one round.
:::

**What it gives.** The height of the curve at zero field is the *remanence*, $B_\mathrm{r}$. There the flux density comes from the magnet alone. It can never be more than $\mu_0M_\mathrm{s}$, so the atoms set a roof over it.

**How hard it is to turn.** The second number has the name of the page.

::: definition def:dom-coercivity (Coercivity) {lean="none: a definition, with nothing to prove"}
The **coercivity** $H_\mathrm{c}$ is the field against a magnet that brings its magnetization back to zero, after the magnet was full.
:::

**What a round costs.** To turn moments, the coil must do work, and the work does not come back. It becomes heat in the material. For one cubic metre and one round it is the area inside the loop,
$$ w = \oint H\,\mathrm{d}B, $$
and the units agree: ampere for each metre times tesla is joule for each cubic metre. A narrow loop is cheap to walk round. A wide one is dear.

The coercivity has an enormous range. A special soft alloy has 0.0002 kA/m [@wikipediacoercivity2026]. A magnet of SmCo₅ has 2000 kA/m [@constantinides2012]. That is a factor of ten million, while the remanence of all useful magnets lies within a factor of about ten. Iron lies near the soft end, with about 0.16 kA/m for a common piece [@wikipediacoercivity2026].

Now you can read the sentence "this magnet is strong" with care. It can mean three things. It gives much, or it is hard to turn, or it has both, and only then can it do much work. Iron wins the first and loses the second by a factor of thousands.

## Where hardness comes from {#sec:dom-where-hardness-comes-from}

Two things make a magnet hard. One is in the cell, the other is in the grains.

*The cell.* In iron the cell is a cube. Up, right and forward are equal, so the moments have six cheap directions, and the way from one to the next is not steep. Look at Nd₂Fe₁₄B instead. Its cell is a tall box, 0.88 nm wide and 1.22 nm high [@cod1540077]. It has one axis that is like no other. The moments want to lie along it, up or down.

::: figure fig:dom-one-easy-axis {fig=m3-08-one-easy-axis width=1}
The cell of Nd₂Fe₁₄B with its 68 atoms, seen from the side. The long axis is the easy one: the moments lie along it, up or down.
:::

The rare earth is the reason. A neodymium atom in this crystal has three electrons in a 4f shell, and their cloud is not round. It has one best position between its neighbours, like a key in a lock. The moment of the atom is tied to this cloud. When the moment turns, the cloud must turn, and the neighbours push. And because the moments of iron go with those of neodymium by exchange, one atom in the lock holds seven others.

So the two kinds of atoms share the work. Iron gives the moment, neodymium holds the direction. In SmCo₅ it is the same with cobalt and samarium. The family of this compound was the first with a rare earth, and it was announced in 1967 [@strnat1967].

*The grains.* An easy axis is not enough. A perfect large crystal of Nd₂Fe₁₄B has almost no coercivity [@coey2020]. How is this possible? Because it is enough that one small block somewhere turns. Its wall can then run through the whole crystal, and nothing stops it.

::: figure fig:dom-walls-that-get-stuck {fig=m3-08-walls-that-get-stuck width=1}
Left, one large crystal: a wall that has started runs through all of it. Right, small grains with a thin border of another solid. A wall must start anew in each grain.
:::

So a good magnet is no single crystal. It has small grains, a few micrometres wide, and a thin layer of another solid between them. Now a wall that has crossed one grain stands at a border and dies there. The next grain has to be turned by its own field. The smaller the grains, the harder the magnet, as measurements show [@bance2016].

This is the lesson of Chapter 2 in one example. The cell gives the best that is possible, and the grains decide how much of it you get. For Nd₂Fe₁₄B the cell alone would allow a coercivity of about 6000 kA/m. The first good magnets had 960 [@sagawa1984]. Between them lie edges, corners and faults where the first block turns too early.

::: figure fig:dom-check-hard-or-soft {fig=m3-08-check-hard-or-soft width=1}
For the first question below. Two loops with the same height and different widths. The axis at the bottom has another scale for each.
:::

::: check chk:a-loop-that-remembers
1. In @fig:dom-check-hard-or-soft, which loop belongs to the lock of a cupboard door, and which to the core of a transformer that turns its field a hundred times in a second?
2. A loop is a rectangle with 1.0 T up and down and 200 kA/m to both sides. How much heat does one round give in a cubic centimetre?
3. Two magnets have the same cell and the same formula. One has grains of 3 µm, the other of 30 µm. Which of the three numbers will differ most?
:::
