---
title: Slide the lines
---

**Not yet tested by a person.** We worked out all numbers with a program. Nobody has cut the strips for the book yet.

## The question

Six computed lines and six measured bands. Can you find the scale factor with paper and scissors, and how near does your eye come to the formula? Write down a guess first: which end of the strip will tell you more, the high waves or the low ones?

::: lab lab:irn-slide-the-lines (Slide the lines) {kind=activity materials=none}

You need a sheet of squared paper, a pencil, a ruler and scissors. The work takes about 40 minutes.

**The sheet.** Draw a line of 16 cm. Its left end is 0 and its right end 3200 cm⁻¹, so *1 mm is 20 cm⁻¹*. Mark the six measured bands of formaldehyde above the line: 1167, 1249, 1500, 1746, 2782.5 and 2843 cm⁻¹. Formaldehyde is only a row of numbers here.

**The strips.** Cut three strips of paper, 18 cm long and 1 cm wide. On each of them mark the left end as 0. Now draw the six computed lines of HF/6-31G* on the strips:

| computed wave | strip 100 %, mm | strip 95 %, mm | strip 90 %, mm |
| ---: | ---: | ---: | ---: |
@striptable

**Slide and look.** @fig:irn-lab-strip shows how the first strip lies.

1. Lay the first strip under the line, zero on zero. For each line write down how many millimetres it is too far to the right.
2. Now slide the strip to the left until the lines fit as well as they can. Which lines fit, and which do not? Why can sliding not work?
3. Put the zeros together again, and take the second strip and then the third. Which one fits best?
4. Is the best strip still between two of yours? Guess the factor to two digits.

**The formula.**

5. Work out $\sum\tilde\nu_i\omega_i$ and $\sum\omega_i^2$ from the table and from @eq:irn-best-factor get $f$.
6. Multiply the six waves by $f$. Which band has the largest misfit?

:::

::: figure fig:irn-lab-strip {fig=q2-10-lab-slide-the-lines width=1}
The sheet with the first strip. Zero lies on zero.
:::

## What you should find {#sec:irn-lab-strip-found}

Do your own strips first.

*Point 1.* The first strip is @stripmm mm too far to the right, from the lowest line to the highest. The misfit grows along the strip.

*Point 2.* Sliding takes the same number of millimetres from each line. If you make the two high lines fit, the low ones stand too far to the left. So the misfit is no shift of the zero.

*Points 3 and 4.* @stripbest

*Points 5 and 6.* @stripsums

**What the result rules out.** "The program is wrong by some number of cm⁻¹." A constant error would have fitted by sliding.

**What it does not say.** It does not say why the lines are too high. A paper strip cannot tell the error of the method from the shape of the valley (@sec:irn-two-gaps).

*Change one thing.* Fit the factor to the two highest bands only, and then to the two lowest. You get @fhigh and @flow. Which one would you use for a C=O band?
