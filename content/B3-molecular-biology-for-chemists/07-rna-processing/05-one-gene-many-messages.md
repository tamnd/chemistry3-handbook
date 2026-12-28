---
title: One gene, many messages
---

If a gene comes in pieces, one can put the pieces together in more than one way. This was seen in 1977 too, in the same virus with the loops. Is it an accident, or is it of use?

## Keep it or leave it {#sec:rnp-keep-or-leave}

::: definition def:rnp-alternative-splicing (Alternative splicing) {lean="none: a definition, with nothing to prove"}
**Alternative splicing** means that the copies of one gene are spliced in more than one way, so that one gene gives several different messages.
:::

There are a few ways to do it. An exon may be left out. An exon may begin or end at another border. Or an intron may stay in. In mammals the first one is the most common and the last one the rarest [@wikipediaalternativesplicing2026].

::: figure fig:rnp-keep {fig=b3-07-keep-or-leave interactive=keep-or-leave width=1}
A gene with five exons. The first and the last one always stay, and each of the three between them may stay or go. On the screen you choose.
:::

::: example ex:rnp-how-many-messages (Three switches)
In @fig:rnp-keep there are three exons that may stay or go. Each choice is free of the others. How many messages are possible?
$$ 2 \times 2 \times 2 = 2^{3} = 8 . $$
With ten such exons there are $2^{10} = 1024$. In another plan one of several exons is chosen. A gene of the fruit fly has four such groups, with 12, 48, 33 and 2 exons [@schmucker2000; @wikipediaalternativesplicing2026]. It can give
$$ 12 \times 48 \times 33 \times 2 = \qty{38016}{} $$
messages. That is more than the fly has genes.
:::

Does it matter for the protein? Look at one case that is well known. In the fruit fly a gene with six exons gives two messages. In a male exons 1, 2, 3, 5 and 6 are joined, and in a female exons 1, 2, 3 and 4. The two proteins switch different genes on and off, and one leads to a male fly and the other one to a female fly [@wikipediaalternativesplicing2026]. One gene, two proteins, and two bodies.

Who chooses? No one does. A border has a weak sign. In one kind of cell there is a protein that sits down beside it and helps U1 or U2 to hold on. In another kind of cell this protein is missing, or another one covers the place. So the same RNA meets different partners in different cells.

## And our own gene? {#sec:rnp-three-messages}

::: figure fig:rnp-three-messages {fig=b3-07-three-messages-one-gene width=1}
Three messages of the insulin gene that Ensembl lists, to scale. The dark part is the text for the protein, and it is the same in all three.
:::

Ensembl lists six messages for the insulin gene [@ensemblinsulin2026]. Three of them are in @fig:rnp-three-messages. INS-202 is the one that this book uses. INS-201 begins at another place, with a longer exon 1. In INS-203 the machine has left intron 1 in, and so the message has 639 letters in place of 465. And what is the difference between the three proteins? There is none. All three have the same 110 amino acids, because intron 1 lies in front of the text.

So "many messages" does not mean "many proteins". You meet the other three in @lab:rnp-messages-of-insulin, and there you will also see what such a list does not tell.

How common is it? In 2008 two groups read millions of short pieces of messages from human tissues. They found that 92 to 95 percent of the human genes with several exons give more than one message [@pan2008; @wang2008]. The number stands in most books today. But read it with your doubts from @sec:rnp-how-often-wrong. A machine that is wrong in one of a thousand introns also gives more than one message from each gene. If you read enough pieces, you find every slip.

Some of the messages are choices of use, and others are noise. How large each part is, is a dispute among those who study it. Some say that most rare messages are errors, and that whoever claims a use for one has to show it [@wikipediaalternativesplicing2026]. In the study of 2008 the second message had a share of 15 percent or more in 86 percent of the genes [@wang2008]. That is not a slip. But it is also no proof that a cell needs it.

## A cap and a tail {#sec:rnp-cap-and-tail}

A message has two more changes, and they are at its ends. A chain of RNA has the same weak points as every chain: enzymes come to a free end and eat it, letter by letter. A message protects both of its ends.

::: figure fig:rnp-cap-tail {fig=b3-07-cap-and-tail width=1}
The two ends of a message. In front a letter G sits the wrong way round, held by three phosphates from 5′ to 5′. At the end is a tail of many letters A.
:::

*The cap.* When some letters of the chain are out of the copying machine, an enzyme puts a G in front of them. It does so the wrong way round, from 5′ to 5′, with three phosphates between the two sugars (@fig:rnp-cap-tail). Then the G gets a $\ce{CH3}$ group at its nitrogen atom 7. The front of the message now looks like an end of the kind 3′. An enzyme that eats from the 5′ end finds nothing that it knows. And the ribosome uses the cap later as a handle [@wikipediafiveprimecap2026].

*The tail.* The copying machine runs on beyond the end of the gene. Proteins find a signal in the new RNA and cut the chain there. Then an enzyme adds letters A, one after the other, about 250 of them. It uses ATP, and it needs no template [@wikipediapolyadenylation2026]. So the tail is written in no gene. In the cell it gets shorter with time, and when it is short, the message is destroyed. It is a candle that burns down.

All three, the cap, the seams and the tail, are made while the copy is still growing or shortly after it. Only then does the message leave the nucleus. We count the letters of our message from the first to the last one of the exons, 465, and leave out cap and tail.

So why all this? Back to the question of the first page: why write a text with two thirds of it to be cut out? We can now say what the pieces are *good for*. They let one gene give several proteins. Some introns hold signals, or pieces of RNA that have work of their own [@wikipediaintron2026]. But "good for" is not "came because of". For most introns nobody knows a task. Perhaps they are guests that cost little enough to stay. What do they cost? You can compute it in @exr:rnp-price-of-letters.
