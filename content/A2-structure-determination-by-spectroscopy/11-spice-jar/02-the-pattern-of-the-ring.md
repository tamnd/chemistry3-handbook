---
title: The Pattern of the Ring
---

Three groups sit on the ring, and three hydrogen atoms sit in the places that are left. We cannot see the groups in the combs. But we can see who is *next door* to whom among the hydrogen atoms, and an empty chair says as much as a taken one.

## Three patterns, three kinds of combs {#sec:noe-three-combs}

Take the families one at a time, and draw only the hydrogen atoms.

*Groups on 1, 2, 3.* The hydrogen atoms sit on 4, 5 and 6, side by side. The one in the middle has a neighbour on each side. Its line is split two times by 8 Hz, and this gives a triplet (or something that looks like one). The two outer ones have one near neighbour each, so each is a doublet of 8 Hz, with a small step of 2 Hz from the other outer one.

*Groups on 1, 3, 5.* The hydrogen atoms sit on 2, 4 and 6. Between any two of them there is a group. Nobody has a near neighbour, and no signal has a step of 8 Hz. All steps are small.

*Groups on 1, 2, 4.* The hydrogen atoms sit on 3, 5 and 6. Those on 5 and 6 are next door to each other. The one on 3 is apart. So there are two signals with 8 Hz, and one without. The one on 5 has also a small step of 2 Hz, because it is meta to the one on 3.

::: figure fig:noe-three-patterns {fig=a2-11-three-ring-patterns width=1}
The three families and their combs. Look for the large step of 8 Hz: it stands in all three signals, or in none, or in two. Computed at 500 MHz with steps of 8, 2 and 0 Hz; the shifts are invented, so compare the combs and not the places.
:::

You do not need to learn three pictures. One question is enough: *how many of the three signals have a large step?*

| Signals with a large step | Groups on | Suspects |
| --- | --- | --- |
| three | 1, 2, 3 | 1, 2, 3 |
| two | 1, 2, 4 | 5, 6, 7, 8, 9, 10 |
| none | 1, 3, 5 | 4 |

A large step never belongs to one signal only. A coupling has always two ends, and when a has 7.7 Hz from b, then b has 7.7 Hz from a. If you find only one, look for the partner under another line, or measure again.

## The ring from the jar {#sec:noe-ring-measured}

::: figure fig:noe-ring-measured {fig=a2-11-carvacrol-ring width=1}
The three signals of the ring in our spectrum. Two of them have a large step, and it is the same step. The third one is a single line. Measured: record 1154 of the BMRB, by M. Nesterova, L. Clos, C. Stancic, M. Anderson and J. Markley, 500 MHz, in CDCl₃; we cut out one range.
:::

::: example ex:noe-carvacrol (Which pattern has the ring?)
*See.* @fig:noe-ring-measured has two doublets and one narrow line. The record lists the lines [@bmrb2026]: 7.0425 and 7.0272; 6.7316 and 6.7163; 6.6494.

*Compute the steps.* At 500 MHz one ppm is 500 Hz.

- $(7.0425 - 7.0272) \times 500 = 7.65$, so a has 7.7 Hz.
- $(6.7316 - 6.7163) \times 500 = 7.65$, so b has 7.7 Hz.
- c has one line. Its step is smaller than the line is wide.

*Read.* Two signals with a large step, and the same step in both. So a and b are next door to each other. c is apart. The pattern is 1, 2, 4.

*Strike out.* The suspects 1, 2 and 3 are excluded, because they would need a third signal with a large step. Suspect 4 is excluded, because it could not have any. Six are still on the list: 5 to 10.

*What is left over.* By the rule b should be split once more, by c, with about 2 Hz, and c by b. In the measured curve the lines are broader than that, and we cannot see it. We say so in the report. The verdict does not need it.
:::

One figure of combs took four names off the list. But the count is six and not two. Do not let the names of the herbs hurry you.

::: figure fig:noe-six-left {fig=a2-11-six-are-left width=1}
The board after the first clue. Four suspects are struck out, and beside each of them stands the reason. The six others all have the pattern 1, 2, 4.
:::

## What the combs do not say {#sec:noe-combs-silent}

The combs say *which* chairs are taken. They do not say *by whom*. For the hydrogen atoms at a and b it is all the same whether an OH or a $\ce{CH3}$ sits round the corner. The six suspects of the last family have one and the same pattern.

Now comes the temptation. The three signals have not only combs, they have also *places*: 7.03, 6.72 and 6.65 ppm. An OH group pushes electrons into the ring, and the hydrogen atoms ortho and para to it move to the right (Chapter 7). So you could say that b and c are near the OH, that a is far from it, and choose a suspect.

As a hint this is good. It even points the right way, as you will see. But look at what you would need for a verdict. Thymol and carvacrol both have two hydrogen atoms that are ortho or para to the OH and one that is not. (Check it on @fig:noe-ten-ways: in both of them one hydrogen atom is meta to the OH.) So both have two signals further right and one further left. The difference between them is some hundredths or a tenth of a ppm. And a tenth is about what another solvent can do to a line, or another amount in the tube.

A clue that needs a hundredth, and a mistake that makes a tenth: this is not a good clue. We want a question to which one suspect says yes and the other says no.

::: figure fig:noe-check-pattern {fig=a2-11-check-pattern width=1}
For @chk:noe-pattern. Three rings, A, B and C, each with three groups. Computed at 500 MHz; the shifts are invented.
:::

::: check chk:noe-pattern
Look at @fig:noe-check-pattern.

1. How many signals have a large step in A, in B and in C?
2. Which pattern has each ring?
3. In one of the rings two signals have the same shift and stand on top of each other. In which one, and how do you notice?
4. One of the rings has a signal d, 8.2 Hz, and a partner with 8.2 Hz. Could it be a ring with *two* groups?
:::
