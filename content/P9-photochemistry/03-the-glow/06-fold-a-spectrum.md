---
title: Fold a Spectrum
---

**Not yet tested by a person.** We planned this lab on paper and did its steps with a program. No class has done it.

::: lab lab:glo-fold-the-spectrum (Fold a spectrum) {kind=data data=P9/glowing-spectra materials=none}

*The question.* Is the glow of a protein the mirror image of the light that it takes? Where is the mirror, and where does it fail?

*You need* squared paper, one sheet of thin paper that a pencil line shows through, a pencil, a ruler and a pocket calculator. You need no lamp and no liquid. All light in this lab is on paper.

*Before you start.* Which protein fits its mirror better, the yellow one or the blue one? How many of ten points will lie on the curve? My guess: ______.

The points are read from the open curves [@fpbasespectra2026]. In each half the highest point is 1. Six wavenumbers are missing.

| Way in, nm | cm⁻¹ | height | Way out, nm | cm⁻¹ | height |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 450 | *(1)* | 0.05 | 505 | 19,802 | 0.04 |
| 470 | 21,277 | 0.16 | 515 | *(4)* | 0.33 |
| 485 | *(2)* | 0.34 | 522 | 19,157 | 0.78 |
| 495 | 20,202 | 0.40 | 529 | *(5)* | 1.00 |
| 505 | 19,802 | 0.63 | 540 | 18,519 | 0.71 |
| 515 | *(3)* | 1.00 | 550 | 18,182 | 0.47 |
| 525 | 19,048 | 0.48 | 560 | 17,857 | 0.36 |
| 535 | 18,692 | 0.08 | 580 | 17,241 | 0.20 |
| | | | 600 | *(6)* | 0.09 |

: The yellow protein, mVenus.

| Way in, nm | cm⁻¹ | height | Way out, nm | cm⁻¹ | height |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 380 | 26,316 | 0.15 | 455 | 21,978 | 0.12 |
| 400 | 25,000 | 0.40 | 465 | 21,505 | 0.63 |
| 410 | 24,390 | 0.58 | 475 | 21,053 | 1.00 |
| 420 | 23,810 | 0.75 | 485 | 20,619 | 0.80 |
| 435 | 22,989 | 1.00 | 491 | 20,367 | 0.74 |
| 448 | 22,321 | 0.92 | 502 | 19,920 | 0.80 |
| 454 | 22,026 | 0.93 | 515 | 19,417 | 0.59 |
| 465 | 21,505 | 0.62 | 530 | 18,868 | 0.36 |
| 475 | 21,053 | 0.14 | 550 | 18,182 | 0.22 |

: The blue protein, mTurquoise2.

*What you do.*

1. *Convert.* Fill the six gaps with $10^7/\lambda$.
2. *Draw.* Put the wavenumber to the right, from 16,500 to 22,500 cm⁻¹, with 2 cm for 1,000. Put the height up, with 5 cm for 1. Mark the points of mVenus and join each half with a smooth line.
3. *Find the crossing.* Where do the two lines meet? Draw an upright line there, from the bottom to the top. This is the fold.
4. *Copy.* Lay the thin paper on top. Trace the glow, the fold and the bottom line.
5. *Turn over.* Turn the thin paper over like the page of a book. Lay fold on fold and bottom on bottom. The glow now lies over the way in.
6. *Slide.* Move the thin paper a little to the left and to the right. Does another place fit better?
7. *Again.* Do steps 2 to 6 with mTurquoise2, on an axis from 18,000 to 26,500 cm⁻¹.

*Questions.*

- *(a)* Where is the fold of each protein? Compute $E_{00}$ for a mole.
- *(b)* Where does the mirror of mVenus fit, and where does it fail?
- *(c)* What is right in the mirror of mTurquoise2, and what is wrong?
- *(d)* Draw the points of mVenus on an axis of nanometres and fold again. What goes wrong with the far ends?
:::

::: figure fig:glo-lab-fold {fig=p9-03-lab-fold width=1}
What the program found for the points of @lab:glo-fold-the-spectrum. Filled dots are the way in. Open rings are the way out after the fold. All points are measured [@fpbasespectra2026].
:::

## Compare {#sec:glo-lab-fold-compare}

*Step 1.* 22,222, then 20,619, then 19,417 on the way in. 19,417, then 18,904, then 16,667 on the way out.

*(a)* With straight lines between the points the crossings are at 19,200 and 21,510 cm⁻¹. Drawn by hand, 50 more or less is good. Multiply by 0.011963 to get kJ/mol: $E_{00}$ is 230 kJ/mol for mVenus and 257 kJ/mol for mTurquoise2. The full curves, with a point at each nanometre, give 229 and 257.

*(b)* The top, the shoulder and the long tail fit within about 0.13. The two tops do not lie on each other exactly. If you slide the thin paper by about 80 cm⁻¹ to the left, they do, and then the steep side fits less well.

*(c)* Both hills come out near their places. But their heights are wrong: the second hill is the taller one on the way in, and after the fold it is the lower one. Beyond 24,000 cm⁻¹ the way in is about twice as strong as the mirror says.

*(d)* The glow gets too long. From its top to the height 0.20 it needs 51 nm on the red side. The way in needs only 42 nm for the same fall on the blue side. In wavenumbers both need about 1,700.

*What it does not show.* That a mirror fits does not prove that both valleys have the same springs. And the curves "in" are excitation spectra. They show the light that led to a glow, not all the light that was taken.

## Change one thing {#sec:glo-lab-fold-change}

The folder `glowing-spectra` has a third protein, EGFP, with a height for each nanometre. Choose ten points on each side yourself. Where do you need them close together, and where is one point enough?
