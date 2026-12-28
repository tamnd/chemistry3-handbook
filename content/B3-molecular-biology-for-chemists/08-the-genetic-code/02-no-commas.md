---
title: No commas
---

Write a sentence without spaces: THEOLDCATSAWTHEDOG. You can still read it, because you know the words and look for them. A machine that takes three letters at a time knows no words. It needs one thing only: the place where it must begin. From there the text falls into words by itself. But what happens when the machine begins one letter too late?

## Three ways to read one text {#sec:cdn-three-frames}

::: figure fig:cdn-frames {fig=b3-08-without-commas width=1}
The beginning of the message of insulin, cut into words in three ways. Only the first way gives insulin. The pale letters belong to no whole word of the piece.
:::

::: definition def:cdn-reading-frame (Reading frame) {lean="none: a definition, with nothing to prove"}
A **reading frame** is one of the three ways to cut a message into words of three letters that follow each other without a gap. The first word fixes it.
:::

Why are there three ways and not four? Begin at the first letter, at the second or at the third. If you begin at the fourth letter, you leave out one word, and all other words are the same as before. So this is the first frame again.

The letters in @fig:cdn-frames are the same in all rows, and yet the chains have nothing to do with each other. A sentence shows the same: HEO LDC ATS AWT HED OG. Nothing in the text tells the machine that something went wrong. It builds a chain from any frame.

::: example ex:cdn-other-frames (Insulin, one letter later)
Read the text of our gene from ATG to its stop. The first frame gives 110 amino acids. What do the two others give?

A program read them for us. One letter later the chain has 25 amino acids, and then a stop word comes. Two letters later there are 18, and then a stop comes. Neither chain has a part in common with insulin that is worth a name.

*Back.* Count the first stop of the second frame. It is the word number 26 of this frame. So it begins with letter $1 + 3 \times 25 + 1 = 77$. Look at the letters 77 to 79 of the text in @lab:cdn-read-insulin: they are TGA.
:::

## One, two, three letters in {#sec:cdn-one-two-three}

The sum in @sec:cdn-count-words left the length of a word open. In 1961 four people answered the question without reading one word: Francis Crick, Leslie Barnett, Sydney Brenner and Richard Watts-Tobin. They worked with one gene of a virus of bacteria, the phage T4. In this gene a letter can be lost, or one can be put in between. They could not see the letters. They could see only one thing: whether the gene still did its work [@crick1961; @wikipediacrickbrenner2026].

This is what they found.

- With *one* letter more or less the gene did not work.
- With *two* letters more it did not work either.
- With *three* letters more, not far from each other, it worked again.
- One letter more at one place and one letter less at a place near it: the gene worked again.

::: figure fig:cdn-letters-in {fig=b3-08-one-two-three-in interactive=one-two-three-in width=1}
Letters put into the message of insulin. A green line marks the words that say what they said before. After three letters the old words come back. The text is that of insulin, but the three new letters are invented for this page.
:::

Follow @fig:cdn-letters-in from top to bottom. One letter pushes everything behind it out of its frame. A second one pushes it further. The third one completes a word, and from there on each old word is whole again. Between the first and the third new letter the chain is wrong, and it has one bead more. If this piece of the protein is not needed much, the protein does its work.

::: law law:cdn-three-letters (Three letters, no commas) {lean="none: a rule from experiments, with a few exceptions in living things"}
A message is read from a fixed start in words of three letters. The words follow each other without a gap, and they do not overlap.
:::

*Where does this come from?* Go through the parts of the law. If words had four letters, three new letters would not heal the text, and four would. If there were a sign like a comma between the words, a new letter would spoil only one word, and the text behind the next comma would be right. So there is none.

And could the words overlap, so that each letter belongs to three words? Then one changed letter would change three amino acids beside each other. In the proteins that were looked at, one changed letter as a rule changed one amino acid [@nirenberg1968].

::: figure fig:cdn-open {fig=b3-08-long-open-frames width=1}
How probable it is that a text of chance has no stop word in the first words of a frame.
:::

One doubt remained. Nobody could see how many letters went in or out each time. If each change were *two* letters, then three changes would be six letters, and words of six letters would fit as well. The experiment showed "three, or a multiple of three". The answer came later, when people could give the machine words of a known length (@sec:cdn-triplets).

## Where is the frame of an unknown text? {#sec:cdn-find-the-frame}

Suppose you get a text and no one tells you where it begins. Which frame is the right one? There is a sign, and it comes from the three stop words. In a text of chance 3 of 64 words are stops. A gene cannot have one before its end.

::: example ex:cdn-open-by-chance (A long way without a stop)
Letters come by chance, and all four are equally common. One word is no stop with the chance 61/64. How far do we get?
$$ P_{n} = \left(\frac{61}{64}\right)^{n} , \qquad P_{20} = \qty{0.38}{} , \qquad P_{100} = \qty{0.0082}{} . $$
So 100 words without a stop come in 0.8 % of all tries. As a mean the first stop is the word number $64/3 = 21$. For the 110 words of insulin the chance is 0.5 %.

*Back.* The two other frames of insulin stopped after 25 and 18 words. This is what a text of chance does. The first frame goes on for 110.
:::

A piece from a start to a stop in one frame is called an *open reading frame*. When a program looks for genes in a new genome, long open frames are one of the first things that it searches for. But 0.8 % is not nothing. A genome has millions of places where a frame can begin, so many long frames come by chance. And in our cells introns cut the frame into pieces (@sec:rnp-first-step). A long open frame is a hint. The proof is the protein.

::: check chk:cdn-shift-and-repair
::: figure fig:cdn-check-shift {fig=b3-08-check-shift-and-repair width=1}
An old message and a new one, both invented for this page. One letter came in, and another one went out.
:::

1. Which chain does the new message in @fig:cdn-check-shift give?
2. Which beads are the same as in the old chain, and why these?
3. The C is not taken out. What happens now?
:::
