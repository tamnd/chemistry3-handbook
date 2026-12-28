---
title: Count the places
---

**A lab on paper.** You need a pencil, a ruler and a pocket calculator with a key for roots.

## The question {#sec:gtl-count-question}

@eq:gtl-expected-places comes from a text in which the letters follow each other by chance. Lambda is not such a text. It is a virus, and its 48,502 letters have a history. *How well does chance foretell where four words stand in it?* I expect that ______ of the four counts are within twice the scatter of chance.

::: lab lab:gtl-count-the-places (Count the places) {kind=data data=B3/places-in-lambda}

These places were counted in the open text of lambda [@enalambda2026]. A place has the number of its first letter. All four words read the same on both strands, and in each of them the enzyme cuts behind the first letter or, in CTGCAG, behind the fifth.

| Word | First letters of its places |
| --- | --- |
| GAATTC | 21,226; 26,104; 31,747; 39,168; 44,972 |
| AAGCTT | 23,130; 25,157; 27,479; 36,895; 37,459; 44,141 |
| GTCGAC | 32,745; 33,244 |
| CTGCAG | 28 places, listed in the table of the data set |

**Your work.**

1. **Expect.** How many places does @eq:gtl-expected-places foretell for one word? When only chance is at work, a count scatters by about the root of the expected number. Compute this root, too.
2. **Compare.** How many of these scatters is each count away from the expected number?
3. **Cut.** GAATTC is cut behind its first letter. The DNA in the particle of the virus is a thread with two ends. Compute the lengths of the six pieces. Add them, and see whether nothing got lost.
4. **Draw.** Draw the six pieces as strips, sorted by length, 1 cm for 2000 pairs. What is the mean length?
5. **Close the ring.** In a cell lambda closes to a ring. Which pieces does the same enzyme leave now?
6. **Judge.** Which word is rarer than you would believe from chance, and which one is more common?
:::

## Compare {#sec:gtl-count-compare}

*Step 1.* $48{,}502/4096 = 11.8$, and $\sqrt{11.8} = 3.4$.

*Step 2.* GAATTC is 2.0 scatters below, AAGCTT 1.7 below, GTCGAC 2.9 below, and CTGCAG 4.7 above.

*Step 3.* 21,226, 4878, 5643, 7421, 5804 and 3530 pairs. The first cut comes behind letter 21,226, and the last piece goes from there to letter 48,502. The sum is 48,502.

*Step 4.* The mean is 8084 pairs. One piece is longer than twice the mean, and none is near zero. Chance is patient with long pieces: about one in seven is longer than twice the mean (@exr:gtl-mean-length).

*Step 5.* Five pieces. The first and the last one hang together now, and make one of 24,756 pairs. A ring with five cuts gives five pieces, and a thread with five cuts gives six.

*Step 6.* GTCGAC is rare. By chance a word would have two places or fewer in one text of 1700. CTGCAG is common, and by chance 28 places or more would come in one text of 22,000.

## Is it only our choice? {#sec:gtl-count-choice}

We picked four words out of 64. Whoever looks for odd ones will find some. So the fair way is to look at all of them, and the table of the data set has them.

::: figure fig:gtl-data-lambda {fig=b3-11-data-map-of-lambda width=1}
Above: the places of four words along lambda. Below: how many of the 64 words have how many places. The grey line is what chance foretells for a text with equal letters. Counted in the public text [@enalambda2026].
:::

Chance foretells a hill around 12. The real counts have no such hill. Of the 64 words 19 have two places or fewer, and by chance not a single one would. Most words are too rare, and a few are too common. The mean is 7.2 in place of 11.8.

What could be the reason? It is not the share of the letters, for each of the four makes up close to a quarter of lambda. One idea is near at hand. *A virus with many places to cut has a hard life in a bacterium with scissors.* A change of one letter takes a place away, and the children of such a virus come through more often. This fits, but the table does not prove it. We have not read a study on it. And why should CTGCAG then be so common? How would you test the idea? Think of the words that some enzyme in *E. coli* cuts, of the words that none does, and of the text of another virus.

*This is what a rule of chance is good for.* It is seldom the truth about a text. It is the line against which one sees that something is going on.
