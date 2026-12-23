---
title: The dyes of Kuhn
---

**A lab on paper.** You need four numbers, a calculator and squared paper. A program typed the numbers, and a second typing agrees with it. No person has compared them with the page yet.

## The question

The box of @sec:box-jump is too short for all four dyes. How much too short? And does *one* extra length repair all four?

::: lab lab:box-the-dyes-of-kuhn (One extra length for four dyes) {kind=data data=cyanine-dyes}

All the work here is with numbers. Do not buy or dissolve these dyes.

The wavelength of the strongest absorption of the four dyes [@lakehead2013, Table 7.1]:

| Electrons $N$ | 6 | 8 | 10 | 12 |
| --- | ---: | ---: | ---: | ---: |
| $\lambda$, nm | 423 | 557 | 650 | 758 |

**Your work.**

1. **The box that each dye needs.** Turn @eq:box-gap round: which length $L$ gives the measured photon? In numbers it is $L = \sqrt{0.376\,(N+1)\,\lambda/1239.8}$, with $L$ and $\lambda$ in nm.
2. **The extra piece.** Take $N \times 0.139$ nm away from each length. You get four extra lengths. Are they equal?
3. **One number for all.** Choose one extra length $d$, and compute the four wavelengths with $L = N \times 0.139\ \mathrm{nm} + d$. Try $d$ = 0.05 and 0.12 nm first. Then find the $d$ with the smallest sum of the squared errors.
4. **What is left.** Write down the four errors with your best $d$. Do they have a pattern?
5. **A forecast.** What do both boxes say for a dye with $N = 14$?

:::

## Compare

Do your own work first. These are our numbers.

- **The boxes.** 0.948, 1.233, 1.473 and 1.729 nm.
- **The extra pieces.** 114, 121, 83 and 61 pm. All four are positive, and none is longer than one bond of 139 pm. So the box ends about half a bond farther out on each side than Kuhn's simple rule says. That is a sensible number for a soft wall, and nothing in the calculation forced it to be.
- **One number.** With 50 pm the model gives 368, 495, 622 and 749 nm. With 120 pm it gives 429, 556, 683 and 811 nm. The best value is about 95 pm, or 0.68 of a bond.
- **What is left.** With 95 pm the four wavelengths are 407, 534, 661 and 788 nm. The errors are −16, −23, +11 and +30 nm. Before, they went from −52 to −104.
- **The forecast.** 832 nm without the extra length and 916 nm with it. Look at your pattern before you trust either of them.

Kuhn did this, too, with the same four dyes. He added two thirds of a bond to the length, because the clouds of the two benzene rings make the walls softer there [@kuhn1949, footnote f]. Our fit gives 0.68.

**What the data say.** One extra length takes away most of the misfit. So a good part of the error belonged to the ends.

**What stays.** The errors go from minus to plus as the chain gets longer. The true steps are 134, 93 and 108 nm, and a box always gives about 127. A longer end cannot change that. Something in the model is wrong *along the chain*, and not at its ends. The electrons push each other, and the model has no word for it. Four numbers cannot tell more.

**The question at the end.** You added one free number to the model, and it fits better. It had to: a free number can never make the best fit worse. What would convince you that the extra length is more than a repair? Think of a dye with the same chain and with other ends. Write down what you expect, and then do @exr:box-without-the-rings.
