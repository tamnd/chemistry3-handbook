---
title: Printing a part
---

A sculptor takes away what is too much. A foundry fills a hollow form. In the last forty years a third way has come: put the material only there where the part shall be, a little at a time.

## A part made of faces {#sec:rte-part-of-faces}

::: definition def:rte-printing (Printing in layers) {concept=additive-manufacturing lean="none: a name for a group of processes, with nothing to prove"}
**Printing in layers** builds a part from a plan in a computer by adding material, mostly one thin layer on another. Its other names are 3D printing and additive manufacturing [@wikipedia3dprinting2026].
:::

How the material gets there differs. A nozzle lays down a soft thread of plastic. A beam of light turns a liquid into a gel and then into a solid, spot by spot (@def:gel-gel-point). A strong laser melts a line into a bed of metal powder, new powder comes on top, and the next line is melted. For all of them the chemistry is one that you know: a small melt that sets, or a small net that closes. Only the place is new. It wanders.

::: figure fig:rte-line-by-line {fig=m3-11-line-by-line width=1}
A part that is built line by line. Left: the lines lie beside each other and form a layer. Right: a slope made of layers has steps. Drawn, with layers that are much too thick.
:::

A patent of 1971 already describes a machine that builds with drops of liquid metal. Most of the ways in use began in the 1980s. Hideo Kodama wrote down in 1980 how light can build a body from a liquid, and Charles Hull filed his patent in 1984 [@wikipedia3dprinting2026]. For a long time people used such machines only to look at a shape before the real part was made. Today some of the printed parts *are* the real ones.

::: example ex:rte-print (How long is the thread?)
*Given.* A printer lays threads that are 0.1 mm wide and 0.05 mm high. The part is 50 mm high and has a volume of 10 cm³. How many layers does it have, and how long is all its thread?

*The layers.* $50/0.05 = 1000$.

*The thread.* Its cut has the area $0.1 \times 0.05 = \qty{0.005}{mm^2}$. The volume is $\qty{10000}{mm^3}$. So the length is $10{,}000/0.005 = \qty{2e6}{mm}$, or 2 km.

*Look back.* Now you see why printing is slow, and why nobody prints a million bottle tops. And you see something more important. Two kilometres of thread have two kilometres of seams, and 1000 layers have 999 faces between them. A flaw needs only one bad spot in all this.
:::

## The weak face {#sec:rte-weak-face}

A thread that is laid on a cold one must join with it. If the layer below has already set and is too cold, or if there was a bit too much powder for the beam, a flat gap stays. It does not lie anywhere. It lies *between two layers*, flat like a sheet of paper in a book.

Is this bad? Remember the crack of Chapter 4. A gap that lies *along* the pull does little harm. The lines of force pass by it. The same gap *across* the pull is a sharp crack, and the stress piles up at its edge (@def:tou-stress-concentration).

::: figure fig:rte-weak-between {fig=m3-11-weak-between-layers width=1}
The same flat gap between two layers. Left: the pull goes along the layers, and the gap hardly matters. Right: the pull goes across them, and the gap is a crack. A model.
:::

So a printed part can be strong in one direction and weak in another, although its formula is the same at each place. Wood is like this, and we do not call it a bad material for it. We only turn it the right way round. It is the same here: *the direction of building belongs to the plan of the part.*

How large is the effect? For a much used alloy of titanium with aluminium and vanadium, one overview collects the numbers of many workshops [@znidaric2026]. Three sets of bars from it, printed in three positions and pulled:

| How the bar lay when it was printed | Stress at the highest point, MPa | Stretch when it broke, percent |
| :---------------------------- | -------------------: | -------------------: |
| on its edge | 1143 | 11.8 |
| upright, pulled across the layers | 1117 | 8.9 |
| flat | 1199 | 7.6 |

Table: Printed bars of one titanium alloy, measured. The bars were pulled as they came from the machine.

The strengths differ by 7 percent. The stretch differs by a third and more. And the numbers for the flat bars had a spread of 49 MPa, so be careful with the order in the middle column. A good printed metal is no weak metal. What suffers first is how far it can stretch, and still more how often you may load and unload it, because each flat gap is a place where a crack can start.

Something else is left behind, and you know it from the melt. The beam makes a small pool. The heat goes down into the finished part, so the crystals grow upwards. They go on with the pattern of the layer below, and so long grains can go through many layers, in the direction of building [@wikipediaselectivelasermelting2026].

What can one do? One can press the finished part from all sides while it is hot. This is a kind of sintering: the pores that are closed in get smaller and vanish. In one set of upright bars of a pure kind of the alloy the stress at the highest point went down from 1296 to 996 MPa, and the stretch went up from 4.6 to 13.8 percent [@znidaric2026]. The metal lost strength, because its fine pattern got coarser. It won patience. Which of the two is better, the job decides.

## What only a printer can do {#sec:rte-only-a-printer}

So a printed part is slower to make, it has seams, and its slopes have steps. Why does anybody print at all?

::: figure fig:rte-no-mould {fig=m3-11-shape-no-mould-gives width=1}
Left: a block with a bent channel inside. No drill gets round the corner, and a core for a mould would be caught. Right: a body with a net of holes for bone to grow in. Drawn.
:::

*The shape.* A mould must open, and a drill goes straight. A printer does not mind what is inside. Channels for water can go round corners. A part can be hollow where nothing pulls on it. A replacement for a piece of bone can have a net of holes on its outside, and the bone grows into them [@wikipedia3dprinting2026].

*The single piece.* A mould is dear, and each part from it is cheap. The printer needs no mould, and each part costs the same. Say that a mould costs 4000 coins and each part from it 2, and a printed part costs 40. We invented these prices. For $n$ parts they are equal when
$$ 4000 + 2n = 40n, \qquad n \approx 105 . $$
For ten parts you print. For ten thousand you pour. For one hip that must fit one person you print, too.

And at home? A small printer gives off fumes and has hot parts, so it stands in a room with an open window and an adult near it.

Now look back at the four parcels, and at the four corners. A route is not a detail that comes after the formula. It decides where the grains end, where the pores sit, in which direction the part is weak, and how much must be thrown away at the end. The next chapter asks one more question about each thing that was made: what happens at the face where it touches the rest of the world?

::: check chk:printing-a-part
1. A ring for a finger is printed lying flat on the table. A hook is printed lying flat, too. Then the same two are printed standing. For each one, say in which position the pull in use goes across the layers.
2. A part is 30 mm high, and the layers are 0.1 mm. How many faces are there between layers? Somebody takes layers of 0.05 mm. What gets better, and what is the price?
3. Someone needs 5000 equal lids and one lid for an old pot. Which way for which, and why?
4. A small ball with a hollow inside is printed from metal powder with a beam. What is still in the hollow afterwards? What must the plan of the part have?
:::
