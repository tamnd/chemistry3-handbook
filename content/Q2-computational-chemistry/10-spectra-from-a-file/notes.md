---
title: Notes
---

## History

::: note {for=history}
Lists of scale factors have been in use for at least thirty years. A long one is that of A. P. Scott and L. Radom from 1996 [@scottradom1996]. We have seen its title only. The factors in this chapter come from a data base that anybody can read [@cccbdbscale2022]. It lists one for each of many pairs of method and set.
:::

::: note {for=history}
In 2010 S. G. Smith and J. M. Goodman gave a way to turn misfits of shifts into a probability, with the name DP4 [@smithgoodman2010]. We know this paper from its summary only. We read the one on a newer program, which goes on its own from the raw signal of the instrument to the probability [@howarth2020].
:::

## Our numbers

*The computed ones.* The waves and strengths of formaldehyde with B3LYP/6-31G* are our own run. They are in `data/Q2/spectra-5`, with the program that made them. All other computed waves come from the data base of NIST [@cccbdbwaves2022], and we copied them into `data/Q2/waves-6-31gs`. For formaldehyde we have both, and they differ by 2.3 cm⁻¹ at most. Three more runs for waves and those for shieldings are still to come. @rem:irn-pair-to-come and @rem:irn-shifts-to-come say what will come from them.

*The set.* 6-31G* is a small set. For strengths and for shieldings many people would take a larger one. We stay with this one set, and mostly with one method, because the factor and the line repair a part of its error, and because you can repeat the runs on a small computer.

*The measured curves.* The films are at about 10 K, and some of them are glasses. The curves of ethanol, methanol, propene and acetic acid contain a little light that was thrown back at the surfaces. So do not compare heights closer than to ten or twenty per cent.

*Two kinds of numbers for one band.* For formaldehyde the bands are the rounded ones of a table from 1972. The strengths are those of a paper of 1982, taken from the data base.

*What nobody has done.* No person has yet worked through the two labs. The three curves of the check question about deciding are invented.

## One open question

Why does one factor do so well for so many kinds of motions? We named two errors, and for hydrogen chloride we could give the size of the second one. For a molecule with many atoms the second one is a sum over all pairs of motions. Some of these pairs lower a band and some raise it. Nobody promised that the sum is the same part of each wave. A program can compute these pairs, at a price. Is what is left after that nearer to one factor, or farther away?

## Where it goes

Chapter 11 leaves the ground state of the cloud. Q8 has colours, where a number from a file misses the band for another reason. A2 goes on with the reading of spectra, and its Chapter 13 has the odds of a hypothesis.

## Other books

A2, Chapters 2, 6 and 7 are the measured side of this chapter. P5, Chapters 4, 6 and 10 have the reasons for the bands and for their widths.

## Talk about it

1. A journal asks authors to put a computed spectrum beside the measured one. What does a good fit show, and what does it not?
2. A company sells a program that names a substance from its spectrum and prints "99 %". Which three questions do you ask?
3. You may compute ten candidates with a cheap method or two with a dear one. When would you choose which?

And one thing to do. Find a paper with a computed infrared spectrum. Look for four things: the method, the set, the factor and the width. Tell somebody which of them you did not find.
