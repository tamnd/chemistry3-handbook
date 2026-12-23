---
title: When the Map Lies
---

A map is made by a machine that has been told what to wait for. It can show spots where no thread belongs, and it can keep silent where one does. All examples in this section are from the two measured files.

## A spot of one bond slips through {#sec:crs-one-bond}

HMBC is made for small couplings, and the machine tries to remove the large ones. It does not succeed for a signal as tall as this one. Look at the strip of the $\ce{CH3}$ at 1.28 again, at the height of its *own* carbon atom, G at 27.9.

::: figure fig:crs-slips-through {fig=a2-10-one-bond-slips-through width=1}
Two spots at the level of G, one at each side of the proton signal, and nothing under the signal itself. Their distance is 126 Hz, and this is the coupling over one bond. Measured: record 1138 of the BMRB, by M. Nesterova, L. Clos, C. Stancic, M. Anderson and J. Markley, 500 MHz, in CDCl₃; we drew the lines from the raw file.
:::

There are two spots, at 1.407 and at 1.155, and the proton signal at 1.28 stands in the middle between them, where the map is empty. Multiply the distance by the frequency: $0.252 \times 499.8 = 126$ Hz. So large is only a coupling over one bond. In the HSQC map the machine pushes the carbon atoms while it listens, and the two halves fall together. In HMBC it does not, so the pair stays.

The rule is easy: *a pair to the left and to the right of a signal, 120 to 180 Hz apart, is one bond.* Only a hydrogen atom at the end of a triple bond, on $\ce{C#C}$, has a wider pair, about 250 Hz. The danger lies in one half of the pair. If it falls near another proton signal, somebody takes it for a spot of that signal.

## Four bonds, and more {#sec:crs-four-bonds}

The table of @sec:crs-hmbc-linalool has the spots i with D (259) and i with I (223). In the finished structure both ways are four bonds long: H, G, E, A, D. In COSY c has weak spots with f and with g, and that is four bonds, too. So the words "two or three bonds" are a custom of nature and no law. A coupling over four bonds is most often smaller than 1 Hz or 2 Hz, but a tall signal makes even such a small one visible.

Compare within one column. The spots of i over two and three bonds have more than 5000, and those over four bonds have less than 300. That is a factor of twenty. This comparison is fair, because all spots of a column come from the same protons. To compare the 259 of i with the 211 of c is not fair.

## The spot that is missing {#sec:crs-missing}

Now the opposite case, and it is the more dangerous one. Proton c sits on C, and beside it stands B, two bonds away. This spot should be in the map. We looked at the place, and there is only noise.

Why? The machine waits a fixed time for the small couplings to do their work. In this file the time was 0.0625 s. It fits a coupling of 8 Hz, since half a turn of an 8 Hz coupling takes $1/(2 \times 8)$ s. In a simple model the share of the signal that goes over is

$$ \text{share} = |\sin(\pi J t)| $$ {#eq:crs-share}

with the coupling $J$ and the waiting time $t$.

::: example ex:crs-window (What does a map for 8 Hz do with 2 Hz?)
Take $t = 0.0625$ s and compute the share for couplings of 8, 4, 2 and 1 Hz.

| $J$ | $\pi J t$ | share |
| --- | --- | --- |
| 8 Hz | 1.571 | 1.00 |
| 4 Hz | 0.785 | 0.71 |
| 2 Hz | 0.393 | 0.38 |
| 1 Hz | 0.196 | 0.20 |

A pair with 2 Hz loses nearly two thirds of its signal, and a pair with 1 Hz loses four fifths. The model is kind. In the real tube the signal also dies away while the machine waits, and a small coupling hides more easily under the width of the lines. If the map has much noise, such a spot is gone.

And the window has another edge. At $J = 16$ Hz the share is zero, because the signal has gone over and come back.
:::

::: figure fig:crs-missing {fig=a2-10-spot-that-is-missing width=1}
The share of the signal that goes over, for a map made for 8 Hz, from @eq:crs-share. Two and three bonds have couplings from nearly 0 to more than 10 Hz. Those at the left edge give weak spots or none. Computed.
:::

A coupling over two bonds can be anything from strong to nearly zero, and with a double bond it is often small. In linalool this fits what we see for c with B. We have not measured this coupling, so "fits" is all we may say. The same map has a with D at only 8 times the noise, also over two bonds at a double bond.

So here is the rule for all maps of this volume: **a spot is a clue, and a missing spot is a weak one.** Never strike out a suspect because one spot is missing. If you need the clue, repeat the map with a longer wait, or ask another proton that should see the same carbon atom. For B there are three others: f, g and e.

## The strips of a tall signal {#sec:crs-strips}

The last trap has nothing to do with bonds. Look at the whole height of the map at 1.28 ppm.

::: figure fig:crs-strips {fig=a2-10-strips-of-a-tall-line width=1}
The column at 1.28 ppm, over the whole carbon axis. Between the true spots stands a strip of false ones. At 136.0 and 153.3 ppm they reach 73 and 75 times the noise. The one at 75.98 has 93, but it stands close to the tall spot of E and may be the foot of it. The same range beside it, at 0.95 ppm, is clean. Measured: record 1138 of the BMRB, by M. Nesterova, L. Clos, C. Stancic, M. Anderson and J. Markley, 500 MHz, in CDCl₃; the curves are our cuts through the raw file.
:::

When the machine repeats its measurement a few hundred times, the tall signals never come back with exactly the same height. The temperature moves a little, a truck drives by, an amplifier drifts. For a small signal this does not matter. For a tall one it leaves a trace over the whole column. At 153.3 ppm in this column there is a spot with 75 times the noise, and linalool has no carbon atom at all there. By its height it would pass for a clue: the true spot of b with F has only 55.

How do you tell a strip from a spot? Check three things. Does the spot stand exactly under a tall signal? Are there more of them above and below, at shifts where the carbon list is empty? Then compare its height with the strip, and not with the noise of the clean places.

In COSY it is the same, with one trap more. In the raw file of linalool a whole row of spots stands at 4.62 ppm, where no signal is. It is the middle of the spectrum, the frequency at which the machine sends. This is why we kept in @fig:crs-cosy-linalool only what stands on both sides of the diagonal. A row has no twin.
