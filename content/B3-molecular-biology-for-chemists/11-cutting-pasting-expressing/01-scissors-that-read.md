---
title: Scissors that read
---

Take a pencil and write down the six letters GAATTC. Under each letter write its partner. Now read the lower row from *its* 5′ end, that is from right to left. What do you get?

## A word that reads the same twice {#sec:gtl-same-twice}

You get GAATTC again. The two strands say the same word, each in its own direction.

::: figure fig:gtl-same-on-both {fig=b3-11-same-on-both-strands width=1}
Six pairs, and the same word on both strands. Turn the page upside down, and the drawing does not change. The two marks show where the enzyme cuts.
:::

A word like this looks the same after half a turn. And the protein that reads it has the same property. It is a pair of two equal chains [@pingoud2001]. One chain looks at one half of the word, and its twin looks at the other half. So a bacterium needs the gene for one chain only, and each chain has to know three letters only. Together they know six.

::: definition def:gtl-restriction-enzyme (Restriction enzyme) {lean="none: a definition, with nothing to prove"}
A **restriction enzyme** is an enzyme that finds a certain short word in double-stranded DNA and cuts both strands there or near it.
:::

The odd name is older than the enzyme. Around 1950 people saw that a virus which had grown well in one kind of bacterium grew badly in another. Its yield fell by a factor between a thousand and a hundred thousand [@wikipediarestrictionenzyme2026]. The second kind *restricted* it, and nobody knew how. In 1970 the first enzyme was found that cuts exactly at its word. Eight years later Werner Arber, Daniel Nathans and Hamilton Smith got a Nobel Prize for this work. Today more than 3600 such enzymes are known, with more than 250 different words.

What does the cut look like to a chemist? Water does it. A molecule of water attacks the phosphorus between two sugars, and the bond to the oxygen on the 3′ side breaks. A magnesium ion holds the parts in place. One strand now ends with a 3′ OH group, and the other piece begins with a 5′ phosphate [@pingoud2001]. *Remember these two ends.* They are the two groups that a ligase needs.

## How a protein reads a letter {#sec:gtl-fingers}

The pairs are inside the helix, and the protein is outside. It does not open a single pair. So what can it feel?

Look at the edge of a pair in the wide groove. The groups that pair with the other letter are taken, but others stick out. A has an NH group there, and beside it a nitrogen with a free electron pair. T has an oxygen. G and C have others, in another order. Each pair shows its own pattern of groups that give a hydrogen bond and groups that take one. A side chain with the right groups at the right place fits to one pattern and not to the others.

::: figure fig:gtl-turn-the-reader {fig=b3-11-turn-the-reader interactive=turn-the-reader width=1}
The enzyme on its word. The two chains have two colours, and the DNA runs between them. On the screen you can turn it. Then you see that the chains reach round the helix and touch it in the wide groove. Drawn from the crystal 1ERI [@pdb1eri].
:::

In the crystal one can follow a single "finger". It is the side chain of an asparagine, number 141 in the chain. Its end has an oxygen and an NH₂ group, and it lies between the two letters A of GAATTC. The oxygen takes a hydrogen bond from the first A and one from the second. The NH₂ group gives a hydrogen to the ring of the first A. A letter G has an oxygen where A has this NH₂ group. It has no hydrogen to give there, so a G in place of either A would not fit.

::: figure fig:gtl-fingers {fig=b3-11-fingers-in-the-groove width=1}
One side chain and two letters. In the helix the letters lie one above the other, and here they are drawn side by side. The distances run between the heavy atoms, in ångström, and were measured in the coordinates of 1ERI [@pdb1eri]. The dashed lines are hydrogen bonds.
:::

In all, about 15 to 20 such bonds run from an enzyme of this kind to the letters of its word [@pingoud2001]. A wrong letter costs at least one of them. And there is a second test: the enzyme bends the DNA of its word while it grips, and only the right word gives in at the right place. Only then do the cutting groups come together. *It reads first and cuts later, and a wrong word gets no cut.*

And how does it find the word among millions of others? It binds to any DNA, loosely, and slides along it. At its best it takes about a million steps in one visit. But it steps back as often as forward, so it gets only some 1000 pairs away from where it landed [@pingoud2001]. You have met this kind of search with the repressor in Chapter 10.

## How often? {#sec:gtl-how-often}

If all four letters are equally common and follow each other by chance, then a place has the first letter right in one case of four, and the first two in one case of 16. A word of $k$ letters stands at a given place with the chance $1/4^k$. In a text of $n$ letters there are about $n$ places where it can begin. So one expects

$$ N = \frac{n}{4^k} $$ {#eq:gtl-expected-places}

places. For six letters $4^6 = 4096$.

You need to count one strand only. The word reads the same on the other one, so each place is a place of both.

::: example ex:gtl-one-in-4096 (One in 4096)
**How often do you expect a certain word of six letters in the gene of insulin, in the virus ΦX174 and in the virus lambda?** They have 1431, 5386 and 48,502 letters.

*Gene of insulin:* $1431/4096 = 0.35$.

*ΦX174:* $5386/4096 = 1.3$.

*Lambda:* $48{,}502/4096 = 11.8$, so about 12.

*What does 0.35 of a place mean?* It is a mean over many words or many texts. For rare events the chance to find none is $\mathrm{e}^{-N}$. Here it is $\mathrm{e}^{-0.35} = 0.71$. So with the gene of insulin the best answer to the prediction is *none*: seven words of ten do not stand in it at all.
:::

::: figure fig:gtl-places-against-length {fig=b3-11-places-against-length width=1}
Expected places against the length of the text, for words of four, six and eight letters. Both scales go in steps of ten. Computed with @eq:gtl-expected-places. The dots are the texts of @ex:gtl-one-in-4096 and the genome of *E. coli*.
:::

Now to the real text. Does it follow the rule?

::: example ex:gtl-count-in-our-gene (Count in our gene)
We let a program look for two words in the 1431 letters.

*GAATTC* does not stand there. This is what we expected.

*CTGCAG* stands there *four* times, and begins at the letters 112, 419, 1254 and 1281.

By chance a word comes four times or more in one text of 2100. Is this a wonder? Think about how we came to it. There are 64 words of six letters that read the same on both strands. We counted all of them, and CTGCAG is the one with the most places. When you look at 64 words and tell people about the best, you should not be surprised that it is a good one. But 64 chances in 2100 are still few. The other reason is in the text: G and C make up 65 percent of this gene. A word with four of them is then 1.4 times as likely as we said.

*All 64 words together* have 16 places. The rule expects $64 \times 0.35 = 22$. *Chance foretells a mean and promises nothing about one word.*
:::

::: figure fig:gtl-map-of-our-gene {fig=b3-11-map-of-our-gene width=1}
The gene of insulin and the places of six words. Two of the six do not stand in it. Counted in the text of the database [@ensemblinsulin2026].
:::

::: example ex:gtl-words-of-eight (Longer words)
**How many places has a certain word of eight letters in the 4.64 million letters of *E. coli*?** $4^8 = 65{,}536$, and $4.64 \times 10^6 / 65{,}536 = 71$. The pieces are 66,000 letters long on average.

*With four letters* the same text has 18,000 places, and the pieces have 256 letters. Each letter more makes the pieces four times as long.
:::

::: check chk:gtl-find-the-word
::: figure fig:gtl-check-find {fig=b3-11-check-find-the-word width=1}
Three double strands. Only the upper strand has its letters.
:::

1. Write down the lower strands. Which of the three words P, Q and R reads the same on both strands?
2. How many letters must you check to be sure, if you are lazy?
3. A word of five letters cannot read the same on both strands. Why not?
:::

## Why not itself? {#sec:gtl-why-not-itself}

Now back to the bacterium. It has 4.64 million letters, and the rule foretells 1133 places for GAATTC. The text of one much studied *E. coli* is open to all, and there we counted 646 [@blattner1997; @enaecoli2026]. This one does not carry the scissors for GAATTC itself. Only some *E. coli* do, and we take its text in place of theirs. The count is lower than chance. But one cut is enough to break a ring, and 646 cuts leave nothing that could be copied.

The answer is a second enzyme. It reads the *same* word and does not cut. It puts one methyl group on the second A of GAATTC, on each strand [@uniprotmtecori2026]. For the pairing this changes nothing, since the group stands in the wide groove and not between the strands. For the scissors it changes everything.

::: figure fig:gtl-why-not-itself {fig=b3-11-why-not-itself width=1}
Left: the NH₂ group of the second A gives one hydrogen to its partner T and the other one to the finger of the enzyme. Right: a methyl group has taken the place of the second hydrogen. The pair is as before, and the finger finds no hydrogen and no room.
:::

Look at @fig:gtl-fingers again. The hydrogen bond at the right, to the second A, is the one that is lost. Two hydrogens sat on this nitrogen. One is needed for the pair, and the other one went to the enzyme. Now a methyl group is there, a ball with a radius of 0.2 nm, just where the oxygen of the asparagine should be.

So the bacterium does not know its own DNA. It *marks* it. A virus that comes in has the same words without the mark, and the scissors close. If the marking enzyme comes first, the virus is safe, and so are its children. That was the rare case in the experiments of 1950: one in a thousand, or one in a hundred thousand.

*The answer to the opening question is one carbon atom with three hydrogens, 646 times on each strand.* The scissors were not made for our laboratories. They are half of a pair, and the other half has been there all the time.
