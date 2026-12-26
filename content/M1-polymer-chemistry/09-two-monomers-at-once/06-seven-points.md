---
title: Seven Points
---

**Not yet tested by a person.** The sums below come from a program. Nobody has done this lab with paper and pencil for us yet.

## The question {#sec:cop-data-lab}

A paper prints seven points and two ratios. Do the ratios fit the points? This is a fair question to every paper, and you need nobody's leave to ask it. You need a sheet, a pencil and an hour.

The points are from Table 2 of the paper of 2020 [@peltekoff2020]. The first monomer is pentafluorostyrene and the second one is methyl methacrylate. The runs were ended before a tenth had reacted, so the mixture was still nearly the one at the start. The composition of the chains was read from the areas of peaks in magnet spectra, of hydrogen and of fluorine. You know areas of this kind from Volume A2.

| | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| mixture $f_1$ | 0.05 | 0.20 | 0.35 | 0.50 | 0.60 | 0.75 | 0.95 |
| chain $F_1$ | 0.08 | 0.31 | 0.56 | 0.65 | 0.83 | 0.95 | 0.99 |

The authors fitted a curve to them and give $r_1 = 3.50 \pm 0.70$ and $r_2 = 0.20 \pm 0.21$.

::: lab lab:cop-two-ratios-from-points (Two ratios from seven points) {kind=data data=copolymer-points}

There is no substance here, only numbers and paper.

1. *Draw.* Put the seven points into @fig:cop-empty-square. Which side of the diagonal are they on? Is there a point that you trust less than the others?
2. *Guess.* Draw a smooth curve through the points with a free hand, from corner to corner. Nobody has told you yet what is right.
3. *Compute the printed pair.* Put 3.50 and 0.20 into @eq:cop-mayo-lewis for each of the seven mixtures. Draw this curve too, in another colour.
4. *Compare.* At each point write down the gap between the measured and the computed share. Are the gaps above and below by chance, or do they have a side?
5. *One number for the misfit.* Square the seven gaps and add the squares (Volume F3, Chapter 9).
6. *Do it better.* Leave $r_1$ at 3.6 and try 0.4, 0.8 and 1.2 for $r_2$. Which sum is the smallest?
7. *How far can you go?* Try the pairs 2.5 with 0.6, and 5 with 1.1. Compare their sums with your best one.
8. *Judge.* Write two sentences: what do these points say about $r_1$, and what about $r_2$? Then read on.

:::

::: figure fig:cop-empty-square {fig=m1-09-datalab-empty-square width=1}
The empty square for your points and curves.
:::

## What we found {#sec:cop-lab-found}

Do your own work first.

| mixture | chain, measured | with 3.5 and 0.2 | with 3.6 and 0.8 |
| ---: | ---: | ---: | ---: |
| 0.05 | 0.08 | 0.198 | 0.068 |
| 0.20 | 0.31 | 0.510 | 0.311 |
| 0.35 | 0.56 | 0.678 | 0.542 |
| 0.50 | 0.65 | 0.789 | 0.719 |
| 0.60 | 0.83 | 0.847 | 0.807 |
| 0.75 | 0.95 | 0.915 | 0.903 |
| 0.95 | 0.99 | 0.985 | 0.985 |
| sum of the squares | | 0.089 | 0.008 |

*The printed pair does not fit the points of its own paper.* The first four computed shares are all too high, by 0.12 to 0.20. This is no scatter. With 0.8 in place of 0.20 the sum of the squares falls to less than a tenth.

Were you surprised? We were. So we looked for our own mistake first. The points were typed a second time and compared with the page. We looked whether the two monomers could have changed places. And we looked at the curve that the authors have drawn in their Figure 4. It passes near 0.31 at the mixture 0.20, and near 0.71 at 0.50. That is *our* curve, with an $r_2$ of about 0.8, and not the curve of 0.20.

So the drawing in the paper and the points in the paper agree with each other. The printed number does not agree with them. We do not know why. It may be a slip of the pen. We have not asked the authors, and nobody should call it more than that. Such slips are in many papers, and surely in this book.

*And how sure is the better pair?* This is the second lesson, and it is the more important one.

| $r_1$ | $r_2$ | sum of the squares |
| ---: | ---: | ---: |
| 2.0 | 0.4 | 0.019 |
| 2.5 | 0.6 | 0.012 |
| 3.6 | 0.8 | 0.008 |
| 5.0 | 1.1 | 0.010 |
| 7.0 | 1.7 | 0.015 |

Go down the table. $r_1$ grows more than three times, and the misfit hardly changes, as long as $r_2$ grows with it. The points hold the *two together* on a kind of leash, but they do not say where on the leash. If we ask for the region that the usual rule allows with 95 % (Volume F3), it goes from about 1.7 to 15 for $r_1$ and from 0.3 to 3.8 for $r_2$. The sum of the squares may be up to 0.026 in it.

That is much worse than any single "$\pm$" can say. Two errors with a "$\pm$" tell you nothing about the leash. For this you need the region, or the points. So if you ever publish a pair of ratios, print the points too. Without them nobody could have done this lab. For this the authors of 2020 deserve thanks.

What *is* safe? The curve. At equal amounts all five pairs of the table give a share between 0.68 and 0.75. If you stay between the points, you can foretell well with two ratios that you know badly.
