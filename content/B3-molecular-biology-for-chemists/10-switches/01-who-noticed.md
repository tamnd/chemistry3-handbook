---
title: Who noticed?
---

In 1941 a young man in Paris, Jacques Monod, let bacteria grow on two sugars at once for his thesis. One smooth curve would have surprised nobody. He got two curves with a step between them [@wikipediadiauxie2026].

## Two sugars, one pause {#sec:swi-two-sugars}

::: figure fig:swi-two-sugars {fig=b3-10-two-sugars-one-curve width=1}
Cells in a glass with grape sugar and milk sugar. First they grow on the one, then they stop, then they grow on the other. Computed with numbers that we chose for this page: a doubling in 40 minutes, a pause of 40 minutes, then a doubling in 60 minutes.
:::

Look at the step in @fig:swi-two-sugars. The milk sugar was there from the first minute, and the cells left it lying. When the grape sugar was gone, they stopped. *Nothing seemed to happen for a while.* Then they grew again, now on milk sugar. In the pause the cells built something that they did not have before.

What did they build? Milk sugar is a pair of two sugars, galactose and glucose (@sec:swe-name). To use it, a cell needs an enzyme that cuts the pair. We call it the *splitting enzyme*. (Its name in the books is β-galactosidase.) It also needs a door in its skin, because milk sugar does not come through by itself.

So the cell makes these proteins when they are of use, and otherwise it hardly makes them. That saves work. But a saving is no explanation. Coins do not sort themselves because it would be useful. *Some molecule must be different when milk sugar is there.* Which one?

::: definition def:swi-gene-regulation (Gene regulation) {lean="none: a definition, with nothing to prove"}
**Gene regulation** is everything in a cell that sets how often a gene is copied into RNA and how much of its product is made.
:::

## Three genes in a row {#sec:swi-three-genes}

The gene of the splitting enzyme does not stand by itself. Behind it comes the gene of the door, and then a third gene, for an enzyme that hangs acetyl groups on sugars like these. In front of them is one promoter, and the polymerase runs through all three. So there is one long message with three texts [@wikipedialacoperon2026].

::: figure fig:swi-three-genes {fig=b3-10-three-genes-in-a-row width=1}
The three genes to scale, with one promoter in front. The gene of the protein that blocks them has 1080 letters [@uniprotlaci2026]. It stands beside them and has a promoter of its own. The place where this protein sits is drawn too wide: to scale it would be thinner than the line.
:::

::: definition def:swi-operon (Operon) {lean="none: a definition, with nothing to prove"}
An **operon** is a group of genes in a row that share one promoter and are copied into one message.
:::

The three proteins have 1024, 417 and 203 amino acids [@uniprotlacz2026; @uniprotlacy2026; @uniprotlaca2026], so their texts have 3072, 1251 and 609 letters, without the stop words. One switch at the front rules all of them. This is common in bacteria. In our own cells each gene has its own promoter as a rule.

::: example ex:swi-first-enzyme (How soon can the first enzyme be there?)
The polymerase copies 40 to 80 letters in a second when the cell is at its best. A ribosome adds about 20 amino acids in a second [@bionumbersrates2026]. The splitting enzyme has a text of 3072 letters and 1024 amino acids.

The copy takes between $3072/80 = 38$ and $3072/40 = 77$ seconds. The chain takes $1024/20 = 51$ seconds. In a bacterium the ribosomes start on the message while it is still being written, so the two times do not add up. The first chain can be ready *after one minute or a little more*.

*Back.* It then still has to fold, and four chains must meet. But one sees that "some minutes" is a fair price for a cell that has only the text.
:::

## The idea of 1961 {#sec:swi-idea}

François Jacob and Jacques Monod could not see any of these parts. They had cells in which something was broken, and they looked at what came out. From this they concluded that there must be two kinds of parts. One is a *substance*: something that a gene of its own makes, that travels through the cell and turns the three genes down. The other one is a *place* on the DNA where this substance acts.

::: definition def:swi-repressor (Repressor) {lean="none: a definition, with nothing to prove"}
A **repressor** is a protein that sits on a certain stretch of DNA and so keeps a gene from being copied.
:::

Why does it block? Its place lies just behind the start of the copy and reaches into the ground of the promoter. When the repressor sits there, the polymerase cannot get to work. That is no lock with a clever spring. It is a parked car in front of a garage.

And the sugar? The repressor has a pocket for a small sugar. With the sugar in the pocket it does not hold the DNA any more (@sec:swi-two-shapes). So here is our list of who noticed:

- *the sugar* fills a pocket;
- *the repressor* lets go;
- *the polymerase* finds the place free and copies.

Nobody on the list knows anything about food. Each one only bumps, holds and lets go. **The cell does not decide. Its molecules bind.**

## What if a part is broken? {#sec:swi-broken}

A good picture of a machine must tell you what happens when a part fails. Cover the right side of @fig:swi-broken-parts with your hand and try it, line by line.

::: figure fig:swi-broken-parts {fig=b3-10-what-if-a-part-is-broken width=1}
Six cases, and what one finds with and without milk sugar.
:::

Look at the lines 2 and 3. The repressor is broken, or its place is broken. In both cases the enzyme is there all the time, and from outside the two cells look the same. *How can one tell a broken substance from a broken place?*

Give the cell a second piece of DNA with all parts whole. If the repressor was broken, the second DNA makes good repressor. It travels through the cell and sits on both places, and the switch works again. If the place was broken, the second DNA does not help. Good repressor was there all the time. It has nothing to sit on, and the broken operon runs on. *What travels can be replaced from elsewhere. A place cannot.* With this argument Jacob and Monod told the two kinds of parts apart, on paper and with a table of results [@wikipedialacoperon2026].

::: check chk:swi-which-part
::: figure fig:swi-check-part {fig=b3-10-check-which-part width=1}
Three cells with one broken part each. Every cell gets a second DNA with whole parts. For each cell you see the product with the first DNA and nothing else, and then with both.
:::

In @fig:swi-check-part each case is written for the operon on the *first* DNA.

1. In which cell is the repressor broken, and in which one its place?
2. The repressor of cell C holds the DNA but has lost its pocket for the sugar. Why does the second DNA not heal it?
3. A friend says: "The operon notices the sugar." Which part would you name instead?
:::
