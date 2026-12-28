---
title: From snips to a book
---

A thousand million snips lie on the table. None of them says where it comes from. How do they become a text?

## Ends that fit {#sec:sqc-ends-that-fit}

Two snips from places near each other share a piece. The end of the one is the beginning of the other. Lay them over each other there, and you have a longer snip. Go on in the same way, and the rows grow.

::: figure fig:sqc-snips-to-text {fig=b3-13-snips-to-text width=1}
Seven reads of the gene of insulin, put in order by their overlaps. In one column a read has another letter. The column votes, and the text wins.
:::

How long must such an overlap be? You know this sum from the primers (@sec:pcr-how-long). A word of $k$ letters has $4^k$ forms. If two snips share four letters, this means nothing, for it happens by chance everywhere. If they share thirty, chance is out of the question: $4^{30}$ is $10^{18}$, and no text has so many places.

Gaps remain where no two reads overlap. How many? A row ends at a read when no other read begins inside it. This has the chance $\mathrm{e}^{-c}$, and so of $N$ reads about
$$ N\,\mathrm{e}^{-c} $$ {#eq:sqc-gaps}
are the last one of their row. Eric Lander and Michael Waterman worked out sums of this kind in 1988, for maps that are made of chance pieces [@lander1988]. You will use it in @exr:sqc-number-of-gaps.

Often nobody must begin at zero. If a text of the same kind is known already, each read is looked up in it and laid in its place. This is much faster. But it has a blind spot: *whatever is not in the known text finds no place and is easily thrown out.*

## The same words twice {#sec:sqc-repeats}

Coverage closes gaps. There is an enemy that it does not beat. Suppose that a long piece R stands in the text three times:

A R B R C R D

The reads that lie inside R look the same, wherever they come from. The reads that cross a border tell you that R follows on A, on B and on C, and that B, C and D follow on R. Now go through the text. You leave A, you go through R, and you stand at a crossing: B or C? *Both orders, A R B R C R D and A R C R B R D, give the same reads.*

::: figure fig:sqc-repeat {fig=b3-13-repeat-longer-than-a-read width=1}
Two texts and one heap of snips. No short read reaches from one side of R to the other. A long one does, and it decides.
:::

A thousand times more reads of the same kind do not help, for all of them say the same. Only a read that is *longer than R* helps: it sees both sides at once. So for repeats it is the length that counts, and not the number.

How common is this? In the human text it is common. The short reads of 150 letters are too short for many of its repeats, and some repeats are longer than any read of the year 2001.

::: figure fig:sqc-check-orders {fig=b3-13-check-two-orders width=1}
Two texts with a piece R that stands more than once. All copies of R are the same, letter by letter, and they point the same way.
:::

::: check chk:sqc-two-orders
Look at @fig:sqc-check-orders. The reads are shorter than R.

1. In text 1 the piece R stands twice, with B between. Is there a second order that gives the same reads?
2. In text 2 a third R has come in. How many orders are there now?
3. A single read is longer than R and B together. What does it tell in each of the texts?
4. In a third text R stands ten times in a row, with nothing between. What can short reads still tell, and what not?
:::

## The last eight percent {#sec:sqc-last-eight}

In 2001 the draft of the human text was in every newspaper [@ihgsc2001]. In 2003 the project was declared complete. About 92 percent of the text was there [@wikipediahumangenomeproject2026]. The rest was not a matter of money or of patience. It was made of repeats, and nobody had reads that were long enough.

It took until 2022. Then a large group of people from many laboratories published a text without a gap for all chromosomes except Y [@nurk2022]. It has 3,054,815,472 pairs, and about 200 million of them had never been seen in order. Most of what was new lies in the middle of the chromosomes, where short pieces stand thousands of times one after the other.

Two kinds of reads made it possible. One was about 20,000 letters long with one error in a thousand. The other was longer than 100,000 letters with many more errors. The first gave the letters, and the second one gave the order. The text of a Y chromosome followed in 2023 [@wikipediahumangenomeproject2026].

::: figure fig:sqc-price-and-years {fig=b3-13-price-and-years width=1}
Five texts and their years: two phages [@sanger1977phix; @sanger1982], *E. coli* [@blattner1997] and the human text as a draft [@ihgsc2001] and without a gap [@nurk2022]. The bars are on a log scale.
:::

So "the genome was read" is a sentence with a date. Each great text was read, found to have gaps and faults, and read again. The first of them is no exception. In 1977 the phage ΦX174 had approximately 5375 letters [@sanger1977phix], and today it has 5386 [@wikipediaphix2026].

## Whose text is it? {#sec:sqc-whose-text}

::: remark rem:sqc-whose-text (A text that belongs to somebody)
The reads in this chapter come from a phage, and nobody has to be asked. With the DNA of a person this is different. A person's text says something about parents, brothers, sisters and children too, and they were not asked. A name can be taken away from a text, but the text itself stays the same for life. So there are questions that come before any machine. Who agreed, and to what? Who keeps the text, for how long, and who may look? What happens when somebody changes their mind? What will a person be told, and what not, if something is found that nobody was looking for?

This book has no answers to these questions, and it gives no advice. It is enough here to know that they are there, and that people are trained to talk about them.
:::
