---
title: Stacks that cannot decide
---

A and B and C allow every row. Does nature use this freedom, or do all crystals take one of the two short ones?

## A letter for what a layer sees {#sec:ccp-h-and-c}

The letters A, B, C have a weakness. Push the whole crystal by a short step, and each A becomes a B. The crystal is the same, and the letters are not. We want a name that belongs to the layer.

Ask a layer what it sees. Below it lies a layer, and above it lies one. If both have the *same* letter, call the layer **h**. If they differ, call it **c**. That is all. So a layer marked h has the neighbours of the hexagonal stack, and one marked c those of the cubic stack (@fig:ccp-twelve-neighbours-twice).

| Stack | Letters | Marks | Share of h |
| ---------------- | ------------------ | ------------------ | --------: |
| hexagonal | A B A B A B | h h h h h h | 1 |
| cubic | A B C A B C | c c c c c c | 0 |
| lanthanum | A B A C | c h c h | 1/2 |
| samarium | A B A B C B C A C | c h h c h h c h h | 2/3 |

: Two metals between the two simple stacks [@wikipediametalstructures2026]. The rows go on without end, so the first layer has a neighbour below: the last one of the row before.

Check one of them yourself. Take the second layer of lanthanum: it is B, with A below and A above. So it is h. The third is A, with B below and C above. So it is c.

## Sixty layers and then again {#sec:ccp-sixty}

Four letters, nine letters. Where does it end?

::: definition def:ccp-polytype (Polytype) {lean="none: a definition of a word"}
**Polytypes** are crystals of one substance that are built of the same layers in different stacks. [[polytype]]
:::

Silicon carbide is the famous case. More than 250 of its polytypes were known in 2006, and in one of them the pattern begins again only after 301.5 nm [@wikipediasicpolymorphs2026]. Zinc sulfide has many, too. Here is one from a database, with 60 layers in the cell (@fig:ccp-sixty-letters).

::: figure fig:ccp-sixty-letters {fig=m2-03-sixty-letters width=1}
One polytype of zinc sulfide and one of cadmium iodide, layer for layer, from two records [@cod2310814; @cod2106999]. Each box is a layer. Dark means h, light means c.
:::

Zinc sulfide has layers of sulfur that are stacked like balls, with the zinc in the gaps. How it sits there is a question for Chapter 4. Cadmium iodide has layers of iodine with cadmium in every second gap. (Compounds of cadmium are poisonous. We use the numbers of a record, and nobody needs the solid.)

Read the strip of zinc sulfide as marks. Of its 60 layers only 6 are h, always two in 20. So this crystal is nearly cubic. Now think about what that means. A layer feels its neighbours, and perhaps their neighbours. It cannot count to twenty. And yet the pattern of twenty comes back again and again, through a crystal of many thousand layers. Who counts?

This is a real question, and the short range of forces does not answer it. One idea is that the crystal grows around a screw axis like a spiral staircase, so that each turn copies the one below. We did not open a paper that shows this for the crystals in the figure. So take it as an idea and not as a result.

The stack is no small matter for the owner of the crystal. In silicon carbide the energy gap that decides about colour and current goes from 2.3 eV in the cubic form to 3.3 eV in the hexagonal one [@wikipediasicpolymorphs2026]. The atoms are the same, the bonds are the same, and the number of neighbours is the same.

## A wrong letter {#sec:ccp-fault}

A crystal grows fast, or somebody bends it. One layer comes to lie on the wrong hollow. What then?

Take a cubic stack and leave out one layer, an A:

A B C A B C | B C A B C

At the bar an A is missing. After C comes B at once. From there on the row climbs in its old order, one step pushed. This is a *stacking fault* (@fig:ccp-a-fault-in-the-stack).

::: figure fig:ccp-a-fault-in-the-stack {fig=m2-03-a-fault-in-the-stack width=1}
A cubic stack with a fault. Left: from the side, with the missing step. Right: the marks. Two layers see hexagonal neighbours, and all the others see what they always saw.
:::

Mark the layers. Two of them became h, the C before the bar and the B behind it. All others are still c. No ball has lost a neighbour. Each still has twelve, at the same distance. So a fault should cost nearly nothing. Does it?

## Almost equal, and not quite {#sec:ccp-almost-equal}

It can be measured. The energy of a fault is given for its area, because twice the area costs twice as much.

| Metal | Energy of a fault, mJ/m² |
| ---------------- | -----------------: |
| silver | 25 |
| copper | 70 to 78 |
| aluminium | 160 to 250 |

: Three metals with a cubic stack [@wikipediastackingfault2026].

Is that much? Turn it into a number for each mole of atoms in the faulty layer. In copper an atom owns the area $\frac{\sqrt3}{2}d^2$ in its layer, with $d = 255.6$ pm. That is $5.66\times10^{-20}$ m². For 75 mJ/m²:
$$ 0.075\times5.66\times10^{-20}\times6.022\times10^{23} = \qty{2.6e3}{J/mol} . $$

So 2.6 kJ for a mole of atoms along the fault. To take copper apart into single atoms costs 338 kJ/mol [@wagman1968]. The fault is a matter of less than one percent, and only for the layer where it lies (@fig:ccp-two-stacks-almost-equal).

::: figure fig:ccp-two-stacks-almost-equal {fig=m2-03-two-stacks-almost-equal width=1}
A sketch without a scale. The two stacks lie deep below the free atoms, and close beside each other. Which one lies lower differs from metal to metal.
:::

Now several things fall into place. The two stacks are nearly equal in energy, because a ball sees the same twelve neighbours. So a small thing decides, and from one metal to the next another one wins. Cobalt is hexagonal at room temperature and cubic above about 450 °C, and in a real piece both stacks grow through each other [@wikipediacobalt2026]. Many alloys of copper have cheap faults, and they are full of *twins*, places where the stack turns back, A B C B A. In aluminium a fault costs more, and twins are rare [@wikipediastackingfault2026].

The number also shows where the picture of balls ends. Hard balls would give zero for each fault. Nature gives a small number that is not zero, and it differs from metal to metal by a factor of ten.

::: check chk:stacks-that-cannot-decide
1. Write the marks h and c for the stack A B C B, which goes on without end. Which share is h?
2. Turn all letters of a stack: A becomes B, B becomes C, C becomes A. What happens to the marks?
3. A fault in silver costs 25 mJ/m². Two neighbours are 288.9 pm apart. How much is it for a mole of atoms along the fault?
:::
