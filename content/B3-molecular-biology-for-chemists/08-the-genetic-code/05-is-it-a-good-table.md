---
title: Is it a good table?
---

A list of names can be made in any order. Take the 20 amino acids, write them on cards, and deal them out to the words. The machine would work with this list too, if all enzymes that load were changed with it. So the table could be another one, and it is this one. Is there anything good about it? To answer that, let us do what nature does all the time: change one letter by chance.

## Change one letter {#sec:cdn-change-one-letter}

A word has three letters, and each of them can become one of three others. That makes nine changes for one word. Three things can happen: the meaning stays, it becomes another amino acid, or it becomes "stop".

::: example ex:cdn-one-letter (Nine changes, and then all of them)
Take the word CUG, leucine. What do its nine changes give?

- First letter: AUG is Met, GUG is Val, UUG is Leu.
- Second letter: CAG is Gln, CCG is Pro, CGG is Arg.
- Third letter: CUA, CUC and CUU are Leu.

So four of the nine changes do nothing, and five give another amino acid. Now do the same for all 61 words that name an amino acid. There are $61 \times 9 = 549$ changes. We counted them with a program: 134 do nothing, 392 give another amino acid, and 23 give a stop word.
$$ \frac{134}{549} = \qty{0.24}{} , \qquad \frac{392}{549} = \qty{0.71}{} , \qquad \frac{23}{549} = \qty{0.04}{} . $$

*Back.* The number 134 must be even. If a change from one word to a second one does nothing, the way back does nothing too, and we count both. And one text need not be like the table, for it uses some words more than others. In the text of insulin 254 of 990 changes do nothing. This is 26 %, nearly the same.
:::

This is the answer to the question at the beginning of the chapter. *About one change in four leaves the protein exactly as it was.* We say that such a change is *silent*. Did you write "never"? Then you forgot that most amino acids have several names.

::: figure fig:cdn-changes {fig=b3-08-549-changes width=1}
All 549 changes, sorted by the letter that changes. Each bar has 183 of them.
:::

Now sort the changes by their place, as in @fig:cdn-changes. The difference is large. At the third letter two changes in three are silent. At the first letter only eight are, and all of them belong to leucine and arginine. At the second letter there is no silent change at all.

A change to a stop word is rare, and it is the worst one. The chain ends there, and all that should follow is missing. One in 25 changes does this.

## Neighbours in the table {#sec:cdn-neighbours}

Silent changes are only half of the story. What about the 392 that give another amino acid? A valine in the place of an isoleucine may do no harm, for both are oily. A lysine in the same place brings a charge into the dry middle of a protein. So we need a measure for "how different".

There is one that you know from the map of the twenty (@sec:ami-map). The *hydropathy index* is a number for each amino acid. It is high when the side chain stays away from water, and low when it likes water. Isoleucine has 4.5, valine 4.2 and lysine $-3.9$ [@wikipediaaminoacid2026]. From isoleucine to valine the index moves by 0.3, and from isoleucine to lysine by 8.4.

We computed this step for all changes that do not lead to a stop word. A silent change counts as zero. The left part of @fig:cdn-neighbours shows the mean for each letter.

::: figure fig:cdn-neighbours {fig=b3-08-neighbours-in-the-table width=1}
Left: how far the hydropathy index moves when one letter changes. Right: the same mean for a million tables of chance. Both parts are computed for this book.
:::

The third letter moves the index by 0.4, the first by 1.7 and the second by 4.0. That is no accident of a single block. In the column with U in the middle all side chains are oily. In the column with A in the middle all of them like water. As long as the middle letter stays, you stay among similar side chains.

Now remember the third letter and its room in @sec:cdn-wobble. The place where the ribosome reads with the least care is the place where a mistake costs least. Marshall Nirenberg said both things in his lecture of 1968. When a word is misread, two of its three letters are as a rule read correctly. And the table is arranged so that the harm of such an error is often small [@nirenberg1968].

Is this order better than chance? Deal the 20 names out anew, as with cards, and leave the groups of words as they are. Compute the mean step again. Do it a million times. We did, and the right part of @fig:cdn-neighbours is the result. Our table has 2.03, and the mean of the tables of chance is 2.58. Only 3011 of the million were as good as ours or better, which is 3 in 1000 ($3 \times 10^{-3}$).

Other people asked the same question before us, with other measures. In 1991 David Haig and Laurence Hurst used a number for how much an amino acid likes a polar liquid. Only 2 tables in 10,000 were better ($2 \times 10^{-4}$) [@haighurst1991]. In 1998 Stephen Freeland and Laurence Hurst also took into account that some errors are more common than others. Then it was one table in a million ($10^{-6}$) [@freeland1998].

Why do the three numbers differ so much? Because "good" is a choice. You have to say which errors count, how much each of them counts, and which property of a side chain matters. All three answers agree in the direction: *the table is much better than most.* None of them says that it is the best. Our own million had a table with 1.69.

And none of them says why. Perhaps many tables were in use long ago, and those with less harm from errors stayed. Perhaps the first code had fewer amino acids, and new ones came in later [@wikipediageneticcode2026]. If a new one took over words of a similar old one, the neighbours are a family. Then the small harm is a gift on top. The table itself cannot tell the two stories apart, and today nobody can say which one is true.

## Other dialects {#sec:cdn-dialects}

Once a cell uses a table for thousands of proteins, it is hard to change it. One new meaning for one word changes all proteins with this word at the same time. That is why nearly all living things have the same list.

But only nearly. The first exception was found in 1979, in the genes of human mitochondria [@wikipediageneticcode2026]. These are the small bodies in your cells that make most of the ATP. They have a short DNA of their own, and they read four words in another way [@wikipediamitocode2026].

::: figure fig:cdn-dialects {fig=b3-08-other-dialects width=1}
Three blocks of the square, in the usual code and in the mitochondria of animals with a spine. The words in a frame have another meaning there.
:::

Look at what has changed in @fig:cdn-dialects. No word has a wild new meaning. AUA goes to its neighbour in the block, and UGA does so too. Both blocks are now cut into two even halves. A mitochondrion has a small DNA with few proteins, so a change can do less harm there than elsewhere.

There are more exceptions, and all known natural codes are much alike [@wikipediageneticcode2026]. In some proteins UGA does not mean "stop" but a 21st amino acid, selenocysteine, if a sign in the message says so [@wikipediageneticcode2026]. And in the laboratory people have changed the list on purpose, by a new enzyme that loads. That is a matter for *Synthetic Biology and Engineered Metabolism* (B21).

So the genetic code is no law of nature. It is an old agreement. If the words had to fit their amino acids, there would be no dialects.

::: check chk:cdn-harmless-or-not
::: figure fig:cdn-check-harmless {fig=b3-08-check-harmless-or-not width=1}
A short message, invented for this page, with four changes. Each change happens in a copy of its own.
:::

1. What does each of the four changes in @fig:cdn-check-harmless do to the chain?
2. Put them in order, from the one that you expect to do least to the one that you expect to do most.
3. Your order is a guess from the table. Name one thing that you would have to know about the protein to be sure of change B.
:::

You can now read any message, and you know which molecules do the reading. But we have left out the largest one. Something must hold the message, bring the loaded transfer RNA to the right word, join the amino acids and move on by exactly three letters. This is the ribosome, and it is the matter of the next chapter.
