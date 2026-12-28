---
title: The sugar lets it go
---

Now the milk sugar comes. The gene must open, and all that can open it is a small molecule. How does something with two rings push a protein off the DNA that is several hundred times as heavy? *It does not push.* Look at the protein first.

## A protein with two hands {#sec:swi-two-hands}

::: figure fig:swi-turn-repressor {fig=b3-10-turn-repressor-on-dna interactive=turn-repressor-on-dna width=1}
The repressor on its place, from a crystal [@pdb1efa]. Each corner of a line in the protein is one amino acid, and each small dot is a phosphate of the DNA. The two chains of the protein have two colours, and the two large dots are the pockets. In the moving figure you turn it.
:::

Take the moving figure and turn it until the DNA points at you. Two chains of protein stand on it like a person with two feet on a round beam. Each chain has a small head at the DNA and a large body away from it. The heads lie in the wide groove. Between head and body is a short piece that leans into the narrow groove at the middle.

We measured in the coordinates. The two heads are 39 Å apart, and 34 Å of this go along the axis of the DNA. That is about one turn of the helix. So both reach the DNA from the same side. The two pockets for the sugar are in the bodies, and each of them is 46 Å above the axis of the DNA. *No pocket touches the DNA.* The nearest phosphorus is 37 Å away. The sugar cannot elbow the DNA out of its place, for they never meet.

What the crystal does not show you: it has two chains, and the protein in the cell has four, which make two such pairs. Its DNA is a symmetric piece made for the crystal. And in its pockets sits a relative of the sugar that makes the protein hold *tighter* [@bell2000].

## Two shapes {#sec:swi-two-shapes}

The repressor has two shapes. In one the two heads stand at the right distance and hold. In the other the bodies are turned a little against each other, and the heads no longer fit into two grooves at once [@wikipedialacrepressor2026]. The protein goes back and forth between the two all the time, with the sugar and without it.

::: figure fig:swi-two-shapes {fig=b3-10-two-shapes width=1}
The shape that holds and the shape that lets go. The sugar fits better into the pocket of the second one. Drawn without a scale, and the change is too large.
:::

The pocket is better for the sugar in the shape that lets go. So each sugar that sits down there keeps the protein in this shape. The balance moves over, and the DNA is left. You know this from haemoglobin (@sec:hbn-halves). There oxygen at one pocket changed the other pockets, and we called it an *allosteric* effect (@def:hbn-allosteric). Here a sugar at one end of a protein changes its grip at the other end, 40 Å away. *Something small is felt far away, because the whole protein has only two ways to stand.*

## The sugar that is not the sugar {#sec:swi-not-the-sugar}

Which sugar sits in the pocket? One would say milk sugar. It is not. It is a close relative with the name *allolactose*.

::: figure fig:swi-the-other-sugar {fig=b3-10-sugar-that-is-not-the-sugar width=1}
Milk sugar and allolactose have the same two rings, galactose on the left and glucose on the right. In milk sugar the link goes to carbon 4 of glucose, in allolactose to carbon 6.
:::

Now it becomes odd. Who makes the allolactose? The splitting enzyme itself. Most of the time it cuts the milk sugar and lets the halves go. Sometimes it moves the galactose from carbon 4 to carbon 6 of the glucose before the halves are away [@wheatley2013; @wikipediaallolactose2026]. So the signal for making the enzyme comes from the enzyme. And to get in at all, the milk sugar needs the door, which stands on the same message.

Do you see the trap? A cell with a perfect lock would have no enzyme and no door. Milk sugar would come, and the cell would never notice. *The switch works because it leaks.* The few copies of enzyme and door that come from the free spells of @sec:swi-in-time are the feelers of the cell. That is the answer to our question from the first page, at least half of it: the milk sugar was noticed by a few enzymes that were there by chance.

## One lock and two locks {#sec:swi-locks}

How does the number of holding repressors fall when the sugar rises? Each half of the repressor has its own pocket. Let $x$ be the concentration of the sugar divided by its dissociation constant. One pocket is empty with the share $1/(1 + x)$. If the repressor holds only with *both* pockets empty, both must be empty at the same time:

$$ \text{share that holds} = \frac{1}{(1 + x)^2} . $$ {#eq:swi-two-locks}

::: example ex:swi-two-locks (How much is still at work?)
A sugar has 1, 3 and 10 times the concentration of its constant. Which share of the repressors still holds, with one lock and with two?

One lock leaves $1/2$, $1/4$ and $1/11$, so 50, 25 and 9.1 percent. Two locks leave the squares of these: *25, 6.25 and 0.83 percent.*

*Is that enough to open the gene?* Let the weight of the repressor be 60 without sugar, so that the gene is free for $1/61 = 1.6$ percent of the time. With 0.83 percent of the repressors the weight is $60 \times 0.0083 = 0.5$, and the gene is free for 67 percent. With one lock the weight is still 5.5, and the gene is free for 15 percent.
:::

::: figure fig:swi-one-lock-two-locks {fig=b3-10-one-lock-two-locks interactive=one-lock-two-locks width=1}
The free share of the gene against the sugar, for a repressor with one lock and for one with two. Without sugar its weight is 60. In the moving figure you choose the weight and the sugar, and two bars show the way from 10 to 90 percent.
:::

In @fig:swi-one-lock-two-locks both curves begin and end at the same height. But the way is different. With one lock, the sugar must rise 95-fold to bring the gene from 10 to 90 percent. With two locks 14-fold is enough. *Two pockets that must both be empty make a steeper switch.* The molecule does no arithmetic. It has two pockets, and chances multiply.

The formula is a good first guess and no more. It says that a repressor with full pockets never holds. The truth is milder: also with two sugars in it the protein stands in the holding shape now and then, about once in 800 times by the fit of Razo-Mejia and others [@razomejia2018]. When a cell has many copies, this small rest is felt.

::: check chk:swi-too-much-sugar
::: figure fig:swi-check-sugar {fig=b3-10-check-too-much-sugar width=1}
How far a gene is open against a sugar that opens the switch, in cells with 1740 pairs of hands. Measured [@razomejia2018]; the point at the left edge has no sugar at all.
:::

1. How far is the gene turned down without sugar?
2. At which sugar is it half as open as it ever gets?
3. The curve goes flat, but not at 1. Which sentence of this page explains it?
:::
