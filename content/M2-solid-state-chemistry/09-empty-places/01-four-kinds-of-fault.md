---
title: Four kinds of fault
---

A crystal is a pattern that repeats (@def:brg-crystal). So a fault is easy to define: it is a place where the pattern is not kept. But a pattern can be broken in a very small way or in a very large one. One ion can be missing. A whole layer can end in the middle of the crystal. Two pieces with different directions can meet. Here we begin with the smallest faults, and @sec:vac-lines comes back to the large ones.

::: definition def:vac-point-defect (Point defect) {lean="none: a definition, with nothing to prove"}
A **point defect** is a fault that concerns one place of the crystal, or a few places side by side. A few steps away the pattern goes on as if nothing had happened.
:::

## What can go wrong at one place {#sec:vac-four-kinds}

Think of a theatre with numbered seats and a list of guests. At one seat four things can go wrong. The seat is empty. Somebody sits on the steps between the seats. A stranger sits there. Or two guests have exchanged their seats. In a crystal it is the same (@fig:vac-four-kinds).

::: figure fig:vac-four-kinds {fig=m2-09-four-kinds width=1}
The four kinds of point defect, each in one layer. In the second layer a fault comes with another one: the ion between the places has left its own place empty.
:::

::: definition def:vac-vacancy (Vacancy) {lean="none: a definition, with nothing to prove"}
A **vacancy** is a place of the pattern where the atom or the ion is missing.
:::

*An empty place* is the simplest fault, and in salt it is the most important one. We also say that a place is empty, and it is the same thing. We do not say "hole". In this volume a hole is the room between balls that lie packed, and it belongs to the perfect crystal. A vacancy does not.

*An ion between the places* sits where the pattern has no place at all. It needs room, and so it is mostly a small ion.

*A foreign ion* is another element on a place of the pattern: potassium in salt, bromide in salt. The red of a ruby comes from such faults, namely from chromium in a crystal of aluminium oxide (@sec:bor-skin). Foreign ions are called impurities when nobody wanted them, and a doping when somebody did. The crystal does not know the difference.

*Changed places* are found where two kinds of atoms are much alike, as in some crystals of two metals. In salt this fault is nearly absent. A chloride ion on a sodium place would have six other chloride ions around it, and it would be pushed away from all sides.

The theatre has one flaw as a picture. A guest is a guest wherever he sits. An ion has a *charge*, and when it leaves, the charge of its place changes as well. This is what Section 9.2 is about.

## Rare, and still close by {#sec:vac-rare}

How many empty places are "many"? Take one vacancy for each million places of sodium. No balance shows it, and no X-ray pattern does. It sounds as if you had to walk far to find one.

So how far? Give each vacancy its own cube of crystal. A cell with the edge $a$ has four sodium places, so a share $x_\mathrm{v}$ of empty places means $4x_\mathrm{v}/a^3$ vacancies for each volume. The cube that belongs to one of them has the edge
$$ d = \frac{a}{\sqrt[3]{4x_\mathrm{v}}} . $$ {#eq:vac-distance}

::: figure fig:vac-one-in-a-million {fig=m2-09-one-in-a-million-seen width=1}
From one empty sodium place to the next. Each dot is one step from sodium to sodium, 399 pm.
:::

For $x_\mathrm{v} = 10^{-6}$ and $a = \qty{564}{pm}$ this is $\qty{35500}{pm}$, or 89 steps from sodium to sodium (@fig:vac-one-in-a-million). A million places, and only 89 steps! The reason is the third root. A crystal has three directions, and a cube with 100 places along each edge has a million places inside. The next vacancy is around the corner.

## Not each fault is a loss {#sec:vac-not-a-loss}

The word "defect" sounds like a broken cup. Drop this feeling. The pattern gives a solid its density and its shape. The faults give it much of what we use it for. Empty places and ions between the places let charge walk through a solid, and so there can be a battery with a solid inside (Chapter 11). One foreign atom in a million decides how well silicon conducts (Chapter 8). And colours come from faults as well.

::: figure fig:vac-check-find {fig=m2-09-check-find-four width=0.75}
One layer with four faults.
:::

::: check chk:vac-find-four
1. Find the four faults in @fig:vac-check-find, and say of which kind each of them is.
2. Somebody finds *five* faults, because the ion between the places must have left a place empty. What do you answer?
3. One place in a thousand is empty. How many steps from sodium to sodium is it from one vacancy to the next?
:::
