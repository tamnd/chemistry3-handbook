---
title: One Substance or Two
---

A herb is no bottle from a factory. Its oil has dozens of substances. Oil of thyme has between 20 and 54 percent of thymol [@wikipediathyme2026], and the oils of some kinds of thyme have between 5 and 75 percent of carvacrol [@wikipediacarvacrol2026]. So both can be in one jar, and in one tube. How would we notice?

## Two sets, one ratio {#sec:noe-two-sets}

Think of a tube with thymol *and* carvacrol. The spectrum is the sum of both. The two do not disturb each other, so each molecule sings its own song. We find two septets, two sharp $\ce{CH3}$ lines, and up to six signals of ring hydrogens.

That is a crowd. But there is order in it. If there are four molecules of the one for each molecule of the other, then *each* signal of the first is four times as large as the same signal of the second. The factor is the same everywhere.

::: figure fig:noe-two-sets {fig=a2-11-two-sets-one-ratio width=1}
A mixture of two phenols, 80 to 20. In each of the three windows there is a large and a small signal, and the ratio of the areas is the same. The large set has the shifts of carvacrol. The small set and all areas are invented.
:::

That is the mark of a mixture: *two sets of lines, and one ratio through the whole spectrum*. Write the areas down in pairs. When one pair does not fit, it is no pair, or there is a third substance.

::: example ex:noe-shares (How much of each?)
*Given.* A spectrum has two septets. Each comes from one hydrogen atom, the CH of a propan-2-yl group. The areas are 1.00 and 0.25. (The numbers are invented.)

*Compute.* Per hydrogen atom the areas are 1.00 and 0.25, so the numbers of molecules are as 4 to 1. The shares are

$$\frac{\qty{1.00}{}}{\qty{1.00}{} + \qty{0.25}{}} = \qty{0.80}{} \quad\text{and}\quad \frac{\qty{0.25}{}}{\qty{1.00}{} + \qty{0.25}{}} = \qty{0.20}{},$$

80 percent and 20 percent *of the molecules*.

*Check with another pair.* The two $\ce{CH3}$ lines of the rings have the areas 3.02 and 0.74. For three hydrogen atoms each, that is 1.007 and 0.247 per hydrogen atom, a share of 80.3 percent. The ratio is the same. Good.

*Careful.* First divide by the number of hydrogen atoms, then compare. If you compare the septet of the one substance (1H) with the $\ce{CH3}$ line of the other one (3H), you are wrong by a factor of three.

*Shares of what?* The area counts hydrogen atoms, so our shares count molecules. Thymol and carvacrol have the same molar mass, and so the shares are also shares of the mass. For two substances with different masses they are not.
:::

You need no pure standard for this. In Chapter 7 the area counted hydrogen atoms inside *one* molecule. Here it counts molecules against each other. Few other methods can do that so directly.

## Two lines that are no mixture {#sec:noe-no-mixture}

Now the opposite mistake. A spectrum has two $\ce{CH3}$ lines on a ring, at 2.24 and 2.20 ppm. Are these two substances?

::: figure fig:noe-not-mixture {fig=a2-11-not-a-mixture width=1}
Two spectra with two $\ce{CH3}$ lines each. Left, the lines have equal areas, and all other signals stand there once. Right, the areas are as 3 to 1, and the other signals are doubled in the same ratio. Computed, with invented shifts.
:::

Look at the areas and at the rest (@fig:noe-not-mixture). In the left spectrum both lines have 3H against 1H for each signal of the ring. That is *one* molecule with two $\ce{CH3}$ groups in different places. On the right the two have the ratio 3 to 1, and the signals of the ring stand there twice, with the same ratio. That is a mixture.

And what about two substances in *equal* parts? Then the areas do not help, for the ratio is 1 to 1 in each pair. Three things can part them:

- *Count.* A ring with three groups has three hydrogen atoms. If you find six signals of 1H each on the ring, there must be two rings.
- *A map.* In COSY and HMBC no thread leads from the one set to the other. Two islands on the map are two molecules, or two parts of one that do not talk.
- *Another tube.* In the laboratory people shake the substance with another solvent, or they take the next fraction from the column. In a mixture the ratio changes. In one molecule it does not, however you treat it.

::: remark rem:noe-two-shapes (Two sets, and only one substance)
There is a trap. Some molecules have two shapes that change into each other so slowly that the spectrum shows both (Chapter 9). Then you see two sets with one ratio, and yet there is one substance in the tube. People in the laboratory warm the tube. The lines of two shapes run together, and those of two substances stay apart.
:::

## The substance that you do not see {#sec:noe-hidden}

The list of our spectrum has seven signals, and all seven belong to carvacrol. So the tube has no thymol. Is that what we may say?

::: figure fig:noe-hidden {fig=a2-11-hidden-tenth width=1}
The $\ce{CH3}$ line of a second substance beside the line of the first, with 10, 3 and 0.5 percent. The noise is the same in all three. In the third one you could believe in the line or not. Simulated.
:::

In @fig:noe-hidden the noise has a scatter of 0.25, when the tall line has the height 100. A line of 10 is easy to see, and one of 3 as well. A line of 0.5 has only two times the scatter of the noise, and there are other bumps like it. In A1 Chapter 11 we took three times the scatter as the least that counts. Here this is 0.75. So for this tube the honest sentence is: *we would have seen the line of a second substance if it had more than about one percent. Less than that we cannot exclude.*

Two more things hide a small substance.

- *The large lines.* If the line of the small one falls on the foot of a tall one, you can miss much more than one percent. This is why one looks at all signals and not only at one.
- *The satellites.* One carbon atom in ninety is $\ce{^{13}C}$ (Chapter 3). A hydrogen atom on such a carbon atom has a doublet of 120 to 170 Hz. So each tall proton line has two small companions, one at each side, each with $1.1/2 = 0.55$ percent of its area. They look like a second substance with half a percent. They are none, and they sit at the same distance left and right.

Now leave the simulation and go to the real tube. Between its seven tall signals the measured curve has small ones [@bmrb2026]. We read them from the file of @lab:noe-two-phenols. A height of 1 is the tallest line, at 1.22 ppm.

| Small signal, ppm | Height | What it is |
| --- | --- | --- |
| 7.23 | 0.020 | the solvent: $\ce{CHCl3}$ in the $\ce{CDCl3}$ |
| 2.34 and 2.08 | 0.005 and 0.008 | the companions of the line at 2.21, about 63 Hz on each side |
| 1.34 and 1.09 | 0.006 and 0.015 | the companions of the doublet at 1.21, about 62 Hz on each side |
| 2.15, a shoulder | 0.018 | we do not know |
| 1.76 | 0.016 | we do not know |

So something else *is* in the tube, or two bumps come from the instrument. We cannot name them from one line each. But we can ask a smaller question: is there *thymol*? Its CH would give a septet. We expect it near 3.2 ppm, a little to the left of the septet of carvacrol. (We found no measured list of thymol that we may show you, so this place is no measurement of ours.) From 3.0 to 4.6 ppm nothing in the curve is higher than 0.0005, and the septet of carvacrol has the height 0.078. That is a share of $0.0005/0.078 = 0.6$ percent. If thymol is there, and if its septet stands in this part of the spectrum, it has less than about one percent.

Now we can put our verdict into words. Read it slowly. Each part has its own strength.

> The main substance in the oil has the pattern 1, 2, 4 on its ring, by its combs. Its $\ce{CH3}$ group sits beside the OH and beside a CH that has a neighbour, by two spots of the HMBC map. Of the ten substances with this ring and these groups only 2-methyl-5-(propan-2-yl)phenol, carvacrol, fits. Of thymol we found nothing, and less than about one percent of it would not have been noticed. Two small lines, at 2.15 and 1.76 ppm, are not explained.

And the leaves? They could be oregano, whose oil often has much carvacrol. But some kinds of thyme have it as well. The spectrum names the *substance*. It does not name the *plant*. For that the laboratory would look at the leaves under a lens, and that is work for another kind of detective.

::: check chk:noe-mixture
A spectrum shows four $\ce{CH3}$ lines, at 2.31, 2.27, 2.20 and 2.18 ppm, with the areas 3.0, 0.60, 3.0 and 0.60. (Invented numbers.)

1. How many substances are in the tube at least, and how many $\ce{CH3}$ groups has each?
2. Compute the shares.
3. Somebody says: "It is one substance with four $\ce{CH3}$ groups." Which number speaks against it?
4. Could a third substance be there with 0.3 percent?
:::
