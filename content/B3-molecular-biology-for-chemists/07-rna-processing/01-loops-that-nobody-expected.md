---
title: Loops that nobody expected
---

If you want to know which part of a gene a message came from, you can ask the message. It has the letters of one strand of the gene, so it pairs with the other one. Lay the two together, and each letter finds its partner. That was the idea, and it needs no more than Chapter 1.

## A picture from 1977 {#sec:rnp-picture-1977}

In 1977 two groups did this, one around Phillip Sharp and one around Richard Roberts. They worked with a message that a virus makes, because there was plenty of it. Susan Berget, Claire Moore and Sharp looked at the pairs with an electron microscope, and so did Louise Chow and Thomas Broker with Roberts [@wikipediarnasplicing2026; @wikipediasharp2026]. A strand of nucleic acid looks like a thread there, and a double strand like a thicker one.

One expects one thick thread with two thin tails. What they saw was a thick thread from which thin loops stood out. The message held on to the gene in one place, then in another place far away, and then in a third. In between lay gene to which the message had no answer. So the gene went out in a loop and came back.

::: figure fig:rnp-loops {fig=b3-07-loops-of-1977 width=1}
What the picture means. The message pairs with the gene at three places. The gene between these places has no partner, and it stands out as a loop. Our own drawing after the idea of the pictures, not a copy of one.
:::

The first message of this kind had four pieces [@berget1977]. They came from places far apart in the DNA. But in the message they were neighbours, without a gap. Go through @fig:rnp-loops with a finger, once along the message and once along the gene. How many loops do you get for three pieces? Two. Each loop is a stretch that is in the gene and not in the message.

Was the stretch never copied, or was it copied and then taken out? The picture does not say. But a nucleus holds many RNA chains that are much longer than the messages outside. Now they had a meaning: these long chains are what one has *before* the cut. Sharp and Roberts got a Nobel Prize for the split genes in 1993 [@wikipediasharp2026].

Walter Gilbert gave the pieces their names in 1978 [@wikipediaintron2026]. The two names sound alike, so keep a help in mind. The *ex*ons *ex*it from the nucleus with the message, and the *in*trons stay *in*.

::: definition def:rnp-intron (Intron) {lean="none: a definition, with nothing to prove"}
An **intron** is a stretch of a gene that is copied into RNA and then cut out. It is not in the finished message.
:::

::: definition def:rnp-exon (Exon) {lean="none: a definition, with nothing to prove"}
An **exon** is a stretch of a gene that is still in the finished message. It may hold text for a protein, or a part of the message in front of the text or behind it.
:::

The second sentence on the exon matters. Many people think that an exon is text for a protein. Our gene shows at once that it is not so.

## The gene of insulin in five pieces {#sec:rnp-five-pieces}

::: figure fig:rnp-insulin {fig=b3-07-insulin-with-introns width=1}
The gene of insulin to scale. The boxes are the three exons, and in the dark part of them is the text for the protein. The thin lines are the two introns.
:::

The gene has 1431 letters. Letters 1 to 42 are exon 1, 43 to 221 intron 1, 222 to 425 exon 2, 426 to 1212 intron 2, and 1213 to 1431 exon 3 [@ensemblinsulin2026]. The text for the protein begins with ATG at letter 239 (@fig:tfp-gene-of-insulin). So exon 1 has no text at all. It is a front piece of the message, and it stays because a machine sits down there later.

::: example ex:rnp-insulin-cut (How much of the gene is read)
Intron 1 has $221 - 43 + 1 = 179$ letters, and intron 2 has $1212 - 426 + 1 = 787$. The message has
$$ 1431 - 179 - 787 = 465 $$
letters. This is $465/1431 = 0.325$, or 32 percent of the copy. The rest, 966 letters, is made and thrown away.

*Back.* The three exons have $42 + 204 + 219 = 465$ letters. Did you forget the "+ 1"? From letter 43 to letter 221 there are 179 letters and not 178, as from Monday to Wednesday there are three days.
:::

Our gene is a small one with small introns. The mean human gene for a protein has about ten introns, of about 6000 letters each [@wikipediahumangenome2026]. The largest one that we have read about is in a fly. It has at least 3.6 million letters, and the machine that copies it needs three days [@wikipediaintron2026]. The shortest ones in human genes have about 30 [@piovesan2019].

::: example ex:rnp-share-of-the-genome (What is left of three billion)
There are about 20,000 human genes for proteins, and the text for a protein has about 1300 letters. How large a part of one set of the genome is this text?
$$ \frac{\qty{20000}{} \times 1300}{\qty{3.055}{} \times 10^{9}} = \frac{\qty{2.6}{} \times 10^{7}}{\qty{3.055}{} \times 10^{9}} = \qty{0.0085}{} , $$
or about 0.9 percent. The sources say 1 to 2 percent [@wikipediahumangenome2026]. So our two round numbers are of the right size, and perhaps a little small. The introns take many times more, because they are so long.
:::

## Where does an intron begin? {#sec:rnp-borders}

A machine that cuts must know where. So look at the letters at the four borders of our gene.

::: figure fig:rnp-borders {fig=b3-07-borders-of-an-intron width=1}
The letters at the ends of both introns, from the gene of insulin. Each intron begins with GT and ends with AG.
:::

Both introns begin with GT and end with AG. In the RNA it is GU and AG. This is so in more than 99 of 100 introns in messages [@wikipediarnasplicing2026]. A little before the end there is often a stretch with many letters C and T. You can see it in @fig:rnp-borders in front of the last AG.

So is this the rule: find GT, find AG, cut? Count first.

::: example ex:rnp-gt-and-ag (Seventy times GT)
How often does GT stand in a text of 1431 letters by chance? There are 1430 places where a pair of letters can begin. With four letters that are equally common, one in $4 \times 4 = 16$ of them is GT:
$$ \frac{1430}{16} = 89 . $$
We counted in the gene of insulin. GT stands there 70 times, and AG 107 times. The machine uses two of each.

Take each GT with each AG behind it, and keep only stretches of 30 letters or more. There are 3272 of them in this small gene. Two are introns.
:::

::: figure fig:rnp-everywhere {fig=b3-07-gt-and-ag-everywhere width=1}
All 70 places of GT and all 107 places of AG along the gene of insulin. The four that are used stand out. Counted by a program from the text of the gene.
:::

GT and AG are needed, and they do not suffice. The machine reads some more letters around each border, it reads the stretch of C and T, and it needs one certain letter A in between. This A has a great part in the next section. All of these are weak signs, and no single one decides. The machine puts them together, and now and then it is wrong. It is a search for a partner that fits a little better than the others. You know this kind of search from the letters themselves.

There is one thing that you cannot read from the texts, even if you have both, the gene and its message. In our gene exon 1 ends with CAG, and intron 1 ends with CAG too. So where was the cut? You can move both borders one, two or three letters to the left, and the message comes out the same. Four pairs of borders explain the same seam. Only the rule with GT and AG picks one of them.

::: check chk:rnp-find-the-intron
::: figure fig:rnp-check-find {fig=b3-07-check-find-the-intron width=1}
A piece of a gene, and below it the message that comes from it. Invented for this page, and far too short for a real intron.
:::

1. In @fig:rnp-check-find, which letters are the intron?
2. How many times does GT stand in the piece of the gene, and how many times AG?
3. Somebody says that the intron begins one letter earlier and also ends one letter earlier. Does the message tell him that he is wrong?
:::
