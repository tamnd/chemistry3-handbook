---
title: Two arrows that find one place
---

A person has two sets of chromosomes with 6.2 thousand million pairs in all. Somewhere in them stands the gene of insulin, 1431 letters long. Two primers of about twenty letters shall find it. Why do they not sit down in a hundred other places as well?

## How long is long enough? {#sec:pcr-how-long}

Think of a word that you look for in a text of random letters. A word of one letter is everywhere. Each more letter makes a chance match four times rarer.

::: example ex:pcr-how-long-an-arrow (How long must an arrow be?)
One set of human chromosomes has $3.055 \times 10^9$ pairs. A primer can sit on either strand, so it can try $6.1 \times 10^9$ places. A given word of $L$ letters stands by chance at one place in $4^L$. The expected number of matches is
$$ \frac{\qty{6.1}{} \times 10^9}{4^L} . $$

| Letters | $4^L$ | Matches by chance |
| ---: | ---: | ---: |
| 10 | $1.0 \times 10^6$ | 5800 |
| 15 | $1.1 \times 10^9$ | 5.7 |
| 16 | $4.3 \times 10^9$ | 1.4 |
| 17 | $1.7 \times 10^{10}$ | 0.36 |
| 20 | $1.1 \times 10^{12}$ | 0.006 |

With sixteen letters the number comes close to one. With twenty it is one chance in 180.
:::

::: figure fig:pcr-word-length {fig=b3-12-word-length-and-chance width=1}
Matches by chance in one set of human chromosomes, both strands counted. The line falls by a factor of four with each letter and crosses one between sixteen and seventeen.
:::

So sixteen letters are the least, and twenty have a margin. The margin is needed, for a real genome is no random text. Some stretches stand in it many thousand times. A primer in such a stretch finds them all, however long it is.

And there is a second lock on the door. *One* false place does nothing, or nearly nothing, for a strand with one set end only grows along a line (@sec:pcr-count-them). To double, two false places must lie close together, on opposite strands, and point towards each other. This happens much more seldom than one match.

## The pair on our gene {#sec:pcr-the-pair}

Here are the two primers of this book.

| Primer | Text, 5′ to 3′ | Place in the gene | Melts at |
| --- | --- | --- | ---: |
| to the right | AGCCTTTGTGAACCAACACC | 307 to 326, in exon 2 | 57.2 °C |
| to the left | AGGGAGCAGATGCTGGTAC | 1330 down to 1312, in exon 3 | 57.4 °C |

The melting temperatures are computed as in @sec:dna-melt, for 1 µmol/L of strands and 0.05 mol/L of salt. Look at three things.

*They face each other.* The right one has the letters of the upper strand, so it sits on the *lower* one. The left one has the letters of the lower strand and sits on the upper one. Read it backwards and in partners, and you find it in the gene: GTACCAGCATCTGCTCCCT.

*They melt together.* If one of them held on at a temperature at which the other one lets go, only one strand would be copied in each cycle.

*They sit in different exons.* This is the pretty part, and the next example uses it.

::: example ex:pcr-two-lengths (Two lengths, two sources)
How long is the copy? In the gene it goes from letter 307 to letter 1330, with both ends. That is $1330 - 307 + 1 = 1024$ pairs.

Now take DNA that was written from the *message*. Intron 2 with its 787 letters is cut out there. The copy has $1024 - 787 = 237$ pairs.

So the length says which text was in the glass: the gene or its message. A primer pair can ask a question, and here it asks "before or after the cut?"
:::

::: figure fig:pcr-arrows-on-gene {fig=b3-12-arrows-on-our-gene width=1}
The two primers on the gene and on the message, drawn to the same scale. Boxes are exons, and they are dark where the text for the protein is. Between the primers lie 1024 pairs of the gene, and 237 of the message.
:::

::: figure fig:pcr-check-arrow {fig=b3-12-check-which-arrow width=1}
Four pairs of arrows on the same piece of DNA. In each one the half arrowhead marks the 3′ end.
:::

::: check chk:pcr-which-arrow
1. In which rows of @fig:pcr-check-arrow does the number of copies double?
2. In the other rows the copies only add up, cycle by cycle. Take one of these rows and say why.
3. A friend writes the left primer as GTACCAGCATCTGCTCCCT, just as it stands in the gene. What goes wrong in the glass?
:::

## An arrow that sticks to itself {#sec:pcr-folds}

A primer is a single strand, and a single strand can fold (@sec:dna-rna-folds). Then it is busy with itself. How much of it is folded? We can compute this with the same table of neighbours that gave the melting temperature. One more number is needed: what it costs to bend the strand into a loop. For three or four letters in the loop it is 14.2 kJ/mol at 37 °C [@nndbdna2026].

*A good primer.* The left primer has the letters AGC and further on GCT. They can pair, with four letters in the loop. The stem gains 14.7 kJ/mol in 1 mol/L of salt, and the loop costs 14.2. The sum is $-0.5$ kJ/mol, so about half of the strands are folded at 37 °C. That sounds bad. But at 57 °C the stem gains only 10.9 and the loop costs 17.1. Now one strand in ten is folded, and in thin salt it is one in thirty. The fold comes and goes, and nobody is held up.

*A bad primer.* Take the word GCATTGTTCCACAATGCCAC. Its first seven letters pair with seven others further on, and three letters are left for the loop. At 37 °C and 0.05 mol/L of salt this fold holds with 12.7 kJ/mol, and less than one strand in a hundred is open. The fold melts only at about 57 °C. And a strand with the fitting text would hold this primer up to 57 °C too. *Fold and target ask for it at the same temperature, and there about half of it is folded.*

::: figure fig:pcr-folds {fig=b3-12-arrow-that-folds width=1}
Two primers folded back on themselves. On the left the good one with a stem of three pairs, on the right the bad one with seven. Both shares are for 0.05 mol/L of salt.
:::

(We lowered the gain of the stem for thin salt with the rule of Volume B1. For the loop we used the price in 1 mol/L of salt, since our source gives no other.)

## Arrows that meet {#sec:pcr-arrows-meet}

Two primers can also find each other. Look at the end of our left primer: GTAC. Its own partner strand is GTAC again. So two copies of it can lie end to end over four letters, and each has a pattern beyond its 3′ end. If the enzyme comes by, it writes both to the end. The result is a tiny double strand of 34 pairs with a primer at both ends. *It has two set ends, so it doubles from now on.*

::: figure fig:pcr-meet {fig=b3-12-primers-that-meet width=1}
Two copies of the left primer. Above they pair over the last four letters, and the enzyme can write on from both ends. Below they pair in the middle, with more pairs, but the 3′ ends hang free. Nothing can be written there.
:::

How often does it happen? Four pairs hold weakly. With the table of neighbours the hold at 37 °C is 4.7 kJ/mol, and at 1 µmol/L this gives about one strand in 100,000 that has such a partner at a given moment. It is rare, and in a glass with much of the right text you never see it. In a glass with *none* of it, such small copies have forty cycles of time. The dye glows for them as well. This is why the length or the melting of the copies is looked at afterwards, and not only the light.

## Salt moves both {#sec:pcr-salt}

One more thing decides whether an arrow holds: the salt in the water. Without it the two strands push each other away.

::: figure fig:pcr-salt {fig=b3-12-salt-under-two-arrows interactive=salt-under-two-arrows width=1}
The melting temperature of the two primers against the salt. Both climb together, so the pair stays a pair. Computed for 1 µmol/L of strands.
:::

From 0.01 to 1 mol/L of salt the melting temperature of both primers climbs from 49.5 to 73 °C. That is a bigger step than from sixteen letters to twenty. So "this primer melts at 57 degrees" is only half a sentence. The other half is *in which water*.
