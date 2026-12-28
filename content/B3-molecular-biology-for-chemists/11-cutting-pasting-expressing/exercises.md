---
title: Problems
---

Where nothing else is said, all four letters are equally common and follow each other by chance, and a cut goes through both strands. All texts, ladders and maps without a source are invented for this page.

## First steps

::: exercise exr:gtl-ten-thousand {level=1 kind=computation}
*How often?* A thread of DNA has 10,000 pairs.

1. How many places do you expect for a certain word of four letters, of five, of six and of eight?
2. The word of six letters stands there at three places. How many pieces does the enzyme leave? How many would it be if the DNA were a ring?
3. What is the chance that a certain word of six letters does not stand there at all? Use $\mathrm{e}^{-N}$.
:::

::: exercise exr:gtl-word-on-both {level=1 kind=context views=true}
Here are the letters 105 to 125 of our gene, on the strand that has the letters of the message [@ensemblinsulin2026].

5′-CCCAGCTCTGCAGCAGGGAGG-3′

1. Write the other strand below it, with its two ends.
2. Find a word of six letters that reads the same on both strands. At which letter of the gene does it begin?
3. Find two words of *four* letters that read the same on both strands.
4. Now turn your paper upside down and look for the word again. Why must you find it at the same six pairs?
:::

::: exercise exr:gtl-which-end {level=1 kind=context views=true}
::: figure fig:gtl-problem-end {fig=b3-11-problem-which-end width=1}
Four drawings of one cut. An open ring is an OH group, and a filled one is a phosphate.
:::

*Which end?* An enzyme cuts GAATTC behind the G, on both strands. Four students drew what is left.

1. Which drawing is right?
2. What is wrong in each of the others?
3. A ligase gets the two pieces as each student drew them. In which case can it make the thread whole again?
:::

::: exercise exr:gtl-letters-for-a {level=1 kind=computation}
Chain A of insulin has 21 amino acids and chain B has 30.

1. How many letters does one strand of a gene for chain A need, with a stop word and with a word for methionine in front?
2. The chemists of 1978 made genes of 77 and 104 pairs, from 29 short pieces [@crea1978]. How many letters does a piece have on average? Count both strands.
3. How many pairs of each gene are left for signs in front and behind?
:::

## Two ideas at once

::: exercise exr:gtl-none-at-all {level=2 kind=computation}
*How often?* Our gene has 1431 letters.

1. What is the chance that a certain word of six letters does not stand in it?
2. Three enzymes read three different words. What is the chance that at least one of them cuts the gene?
3. There are 64 words of six letters that read the same on both strands. How many of them should be missing in the gene? We counted 52 that are.
4. Give one reason why 52 is more than you found.
:::

::: exercise exr:gtl-what-was-cut {level=2 kind=data views=true}
::: figure fig:gtl-problem-ladder {fig=b3-11-problem-what-was-cut width=1}
Left: the pieces of one thread after a cut with enzyme P, with enzyme Q, and with both. Right: three maps of the thread.
:::

A thread of 5000 pairs has one place for P and one place for Q.

1. Read the lengths of the pieces from the ladder. Do they add up to 5000 in each lane?
2. In one lane they seem not to. What does the darker stripe tell you?
3. Which of the three maps fit?
4. Two of them do. What do these two have in common, and what kind of measurement could decide?
:::

::: exercise exr:gtl-rare-letters {level=2 kind=computation}
In the DNA of some living things G and C are rare. Take a text with 30 percent A, 30 percent T, 20 percent G and 20 percent C, and one million pairs.

1. How many places do you expect for GAATTC? Compare with equal letters.
2. The same for CCCGGG, and for the word GCGGCCGC of eight letters.
3. Which share of A and T together makes GAATTC most common? Write the chance as $(x/2)^4\,((1-x)/2)^2$ and try $x$ = 0.5, 0.6, 0.67, 0.7 and 0.8.
4. Someone wants long pieces of such a text. Which kind of word would you look for?
:::

::: exercise exr:gtl-foreign-seam {level=2 kind=context views=true}
One enzyme cuts GAATTC behind the G, and another one cuts CAATTG behind the C.

1. Draw the right piece of the first cut and the left piece of the second one. Do they fit?
2. A ligase closes them. Write six pairs of the seam. Which of the two enzymes can cut it?
3. Two other enzymes cut GGATCC and AGATCT, each behind the first letter. What are their free letters, and what does the mixed seam read?
4. A third enzyme reads the four letters GATC. Can it cut this seam?
5. Pieces from both cuts of question 1 swim in one glass, and all ends are equally common. Which kinds of seams come out, and which share of them can the first enzyme open?
:::

::: exercise exr:gtl-six-atoms {level=2 kind=computation}
Insulin has six cysteines, two on chain B and four on chain A.

1. In how many ways can six sulfur atoms form three pairs?
2. In how many of these ways are the two chains not joined at all?
3. All pairs are equally likely. Which share of the molecules is right?
4. A protein has eight cysteines. How many ways are there now? Find the rule.
5. In the glass of 1978 the bridges could open and close many times. Why is this better than one closing for good?
:::

::: exercise exr:gtl-why-a-message {level=2 kind=context}
There are three ways to get a text for a human protein: cut the gene out of human DNA, copy the finished message of a cell into DNA, or write a text with the table of the code.

1. Which of the three gives a text with introns, and what does a bacterium make of it?
2. Take insulin. From which cells would you take the message, and why not from the skin?
3. What must be known before one can write the text?
4. A protein has 1500 amino acids, and nobody knows their order. Which way is left?
5. Which of the three texts tells you something about signs in front of the gene?
:::

::: exercise exr:gtl-six-questions {level=2 kind=context}
Here are six questions that one could have asked in 1975.

(a) Can a new ring of DNA still be copied after a week outside a cell?

(b) Is a risk that nobody can measure a reason to wait?

(c) Do ends of human DNA and of bacterial DNA fit each other?

(d) Who should decide which experiments are done?

(e) Can a changed *E. coli* live in the bowel of a person beside the others?

(f) How much energy does it take to break one bond of the backbone?

1. Sort them into three groups: chemistry already had the answer, an experiment could give it, or no experiment can.
2. Take one question of the third group. What can chemistry still add to it?
3. About 140 people met, and most of them did such research themselves. Who was missing, in your opinion? Give one reason for their presence and one against it.
:::

## A long evening

::: exercise exr:gtl-mean-length {level=3 kind=derivation}
A word of $k$ letters begins at each place of a long text with the chance $p = 1/4^k$. Take the places as independent.

1. Show that a piece has exactly $m$ letters with the chance $p\,(1 - p)^{m-1}$.
2. Derive the mean length of a piece.
3. Show that for small $p$ the share of pieces longer than $L$ is $\mathrm{e}^{-pL}$. Which share is longer than twice the mean?
4. Pick one *letter* of the text by chance. How long is the piece in which it lies, on average? Compare with @lab:gtl-count-the-places: compute $\sum L^2/\sum L$ for the six pieces.
:::

::: exercise exr:gtl-share-of-ends {level=3 kind=derivation}
In a solution there are two kinds of ends, each with the concentration $c$. An end of the one kind fits an end of the other kind with the constant $K$, in L/mol.

1. Derive the share $f$ of joined ends from $K$ and $c$. Show that $f \approx Kc$ when $Kc$ is small.
2. Take the hold of the long pieces in @ex:gtl-four-letters-hold, $-15$ kJ/mol at 37 °C. Compute $f$ for 1 µmol/L and for 1 mmol/L.
3. Do the same for 1 µmol/L with the free helix of $-1.7$ kJ/mol. By which factor do the two answers differ?
4. At which concentration are half of the ends joined?
5. Both ends sit on one thread. What takes the place of $c$?
:::

::: exercise exr:gtl-once-in-our-genome {level=3 kind=estimation}
The human genome has 3.1 thousand million pairs.

1. How many letters must a word have to stand there about once?
2. A word that does not read the same on both strands can stand on either strand. How does this change the answer?
3. How many letters are needed so that another place comes by chance in less than one case of a hundred?
4. Our genome is not a text of chance. Some stretches stand in it many thousand times. What does this do to your answers?
:::

::: exercise exr:gtl-count-the-bonds {level=3 kind=estimation}
In the wide groove a pair of A and T shows three groups in this order: it takes a hydrogen bond, gives one, takes one. A pair of G and C shows: takes, takes, gives. For the turned pairs, T with A and C with G, the order is turned round.

1. Write the four patterns. Which groups must an enzyme feel to tell all four apart, and how many bonds are this at least?
2. How many bonds are needed at least for six pairs, and how many are there at most? Compare with the 15 to 20 of @sec:gtl-fingers.
3. How many words of six letters differ from GAATTC in exactly one letter?
4. Assume that one lost bond costs 6 kJ/mol and that a wrong letter costs two of them. By which factor is a wrong word held less at 37 °C?
5. Take the numbers of 3 and 4 together. How many wrong cuts are there for one right cut, if the enzyme judges by its grip and by nothing else? What does the second test in @sec:gtl-fingers do?
:::
