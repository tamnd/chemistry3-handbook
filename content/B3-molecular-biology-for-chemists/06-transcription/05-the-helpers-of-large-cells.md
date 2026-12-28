---
title: The helpers of large cells
---

Now take the blind machine out of the small library and put it into yours. A human cell has 6.11 billion letters on the two strands of one set. TATAAT stands there 1.5 million times by chance. Two boxes of six letters, both without a mistake, would still turn up 360 times by chance, and with the usual bad spelling far more often.

And it gets worse. Only about a quarter of human genes have a TATA box at all [@wikipediatatabox2026]. It is a cousin of the −10 box, and it stands some 30 letters before the start. The others do without.

So how can a large cell find a start? *By not leaving the job to one reader.*

## A helper {#sec:trx-helper}

::: definition def:trx-transcription-factor (Transcription factor) {lean="none: a definition of a word, with nothing to prove"}
A **transcription factor** is a protein that binds to DNA at certain letters and makes it easier or harder for an RNA polymerase to begin at a gene.
:::

About 1600 of the human proteins are thought to be such factors [@wikipediatranscriptionfactor2026]. We say *helper* for those that make a start easier.

The words that the helpers read are short, too. One helper is as lost in the genome as the machine was. But if a start needs the words of *several* helpers side by side, then the letters add up, and with 17 letters in all you are on the safe side.

::: figure fig:trx-helpers {fig=b3-06-helpers-on-the-line width=1}
A start in a large cell, as a sketch. Some helpers sit just before the gene. One sits far away on the line, and the DNA bends round until it touches the others. The machine is held from several sides.
:::

It also explains how one set of books can make a nerve cell and a liver cell. The books are the same. The helpers are not. How many addresses can one write with 1600 helpers, if each gene asks for four of them? You may choose 4 out of 1600 in 270 billion ways. There are only some 20,000 genes to be addressed.

## Many weak hands {#sec:trx-many-weak}

What does a helper *do*? Some change the shape of the DNA. Some call other proteins. But the simplest thing that a helper can do is to hold on: with one side to its word on the DNA and with the other side to the machine. It is a hand on the sleeve.

How much is a hand worth? Let us compute it, with invented numbers.

::: example ex:trx-many-weak-hands (Four weak hands)
The machine binds badly at some start. The place is taken for one part in a thousand of the time. A helper that sits beside it touches the machine, and the touch is worth 5.94 kJ/mol. That is not much. The warm jostling of the water is worth 2.6 kJ/mol all the time.

But 5.94 kJ/mol is just a factor of ten at body temperature, since $e^{5.94/(0.00831 \times 310)} = 10$. The weight of the taken place was 0.001 against 1 for the empty one. Each helper makes it ten times larger:

| Helpers | Weight | Share of the time |
| ---: | ---: | ---: |
| 0 | 0.001 | 0.1 % |
| 1 | 0.01 | 1.0 % |
| 2 | 0.1 | 9.1 % |
| 3 | 1 | 50 % |
| 4 | 10 | 91 % |

*Check.* The share is $w/(1 + w)$, so for a weight of 1 it must be one half.

*Back.* Each helper adds the same small energy. *The energies add, and so the factors multiply.* Four touches, each too weak to matter, turn a gene that is nearly silent into one that is nearly always taken.
:::

::: figure fig:trx-many-weak {fig=b3-06-many-weak-make-one-strong width=1}
The share of the time that a start is taken, with zero to four helpers (invented energies). The first helper seems to do nothing. The third one makes the difference.
:::

Look at the shape. If you add *one* helper to a silent gene, you see nearly nothing, one percent. A student might report that this helper has no effect. If two others are already there, the same helper lifts the share from 9 to 50 percent. *What a helper does depends on who else is there.* In a cell this is useful: a gene is opened only when several messages have come in at the same time.

A helper can also work the other way. A protein that sits *on* the start keeps the machine away. Chapter 10 counts the states of such a switch.

## Beads in the way {#sec:trx-beads}

There is one more thing in a large cell that you do not find in *E. coli*. The DNA is not bare. It is wound around beads of protein, about 147 pairs on each bead in 1.67 turns [@wikipedianucleosome2026]. Chapter 3 tells how two metres of thread get into a nucleus by this.

::: figure fig:trx-bead {fig=b3-06-bead-in-the-way width=1}
Two starts. The first one lies on a bead, and the machine finds only the back of it. The second one lies in a free piece between two beads.
:::

A word that lies on a bead is hard to read. Half of its letters look at the protein. So a gene can be closed without any change in its text, only by a bead in the wrong place. In front of genes that are in use the beads are pushed aside, and a piece of about 200 letters lies free. Some helpers do just this: they call in enzymes that move beads or loosen their grip.

In *E. coli* the line is open unless something closes it. In a large cell it is closed unless something opens it. It is the same machine with the opposite starting point.

## A hand from far away {#sec:trx-far}

The strangest helpers sit nowhere near the gene. Their words lie in pieces of 50 to 1500 letters that are called *enhancers*. Such a piece can lie before the gene, behind it or in an intron, and up to a million letters away [@wikipediaenhancer2026]. How can something act over such a distance?

Is it far? Along the line it is. A million pairs, pulled straight, are a third of a millimetre long, and a nucleus is only about a hundredth of a millimetre wide. But the line is not pulled straight. It lies in loops, and two places that are far apart on the line may be neighbours in space. Think of a ball of wool. The beginning and the end of the thread can touch.

So the DNA forms a loop, the helper at the far place touches the machine at the start, and proteins at the foot of the loop hold it closed. For some genes such a piece makes the number of messages a hundred times larger.

::: check chk:trx-far-place
::: figure fig:trx-check-far {fig=b3-06-check-far-place width=1}
The same gene in four cells. The orange piece is the far place, the round body its helper, and the grey ball is a bead.
:::

1. In which of the four cells do you expect many messages?
2. What is missing in each of the others?
3. Somebody cuts out the far place in cell b. Which letters of the *message* change?
:::

One last look back. In this chapter the word "reads" came up all the time. The machine reads, sigma reads, the helpers read. None of them has eyes. A side chain of a protein lies in the groove of the helix and touches the edges of the pairs, and where the edges fit it stays a little longer. All the rest, from the bacterium that turns on a gene in the heat to the cell in your liver, is built from staying a little longer.
