---
title: The doubts of a perfect ball
---

You predicted what a second ball does for the result. Before we come to it, look at the first one with less respect. It is as round and as pure as people can make it. Where can 14 parts in a thousand million hide in such a thing?

Go through the words "perfect ball of silicon" one after the other. Is it a ball? Is it all silicon? And is it perfect inside?

## Is it a ball? {#sec:con-is-it-a-ball}

Nearly. For one of the balls of 2015, the widest place and the narrowest differ by 69 nm [@azuma2015, Figure 2]. @sec:eight-atoms-in-a-cube has this unroundness blown up to the size of the Earth. It looks like bad news. If the width can differ by 69 nm, how can the uncertainty be 0.2 nm?

::: figure fig:con-hills-and-mean {fig=f3-13-hills-and-mean width=1}
The hills of a ball do no harm when you know them. Data for (b): [@azuma2015, Table 4a and Figure 2] and [@bartl2017]. The outline in (a) is invented.
:::

Because the hills are known. A map of a hundred thousand widths shows each of them, and the volume needs only the mean (@fig:con-hills-and-mean). A hill that you have measured is not an uncertainty. It is a shape. What remains is what the map itself does not know: how warm the ball was, and how flat the waves of the laser light were. In 2015 the light made up most of the line for the volume. For the balls of 2017 this line is 7 parts in a thousand million, or 0.22 nm in the width (@fig:con-diameter-in-atoms).

::: figure fig:con-diameter-in-atoms {fig=f3-13-diameter-in-atoms width=0.9}
How well the mean width is known. The bar is shorter than the distance between two neighbouring atoms. Data: [@bartl2017].
:::

## Is it all silicon? {#sec:con-is-it-all-silicon}

No. Silicon that meets air gets a skin, as aluminium does. The first layer is oxide. On it sit a little bound water and some compounds of carbon that nobody has invited. The whole skin is less than 2 nm thick (@fig:con-skin-of-the-ball).

::: figure fig:con-skin-of-the-ball {fig=f3-13-skin-of-the-ball width=1}
The skin of one of the balls of 2015. Thicknesses are to scale. Data: [@azuma2015, Tables 4a and 4b].
:::

We want to count silicon atoms in a crystal. So the skin has to be taken off, not with a tool but with a calculation. It weighs 77.7 µg, and this is subtracted from the mass of the ball. The mass in @ex:con-silicon is already what remains.

Compare the two numbers for the mass of the skin. The *size* of the correction is 78 parts in a thousand million, far more than the whole uncertainty. But a correction that you know does no harm. Its *uncertainty* does: it is 10 µg, or 10 parts in a thousand million. In that year this was the second largest line of the budget. A layer that you could never see decided how well the constant was known.

## Is it perfect inside? {#sec:con-is-it-perfect-inside}

Again, nearly. In a real crystal some places have no atom, and here and there an atom of oxygen or carbon sits where it should not. For the older crystal the empty places were found to be $0.33(10)\times10^{15}$ in each cubic centimetre [@andreas2011]. That sounds like a great many. But a cubic centimetre has $5\times10^{22}$ places. So one place in 150 million is empty, about 7 parts in a thousand million. You cannot count atoms to 14 of these parts and forget the 7.

And then there is the question which silicon. Ordinary silicon is a mixture of three isotopes, and the mixture differs a little from place to place. Its standard atomic weight is an interval, from 28.084 to 28.086 [@nistisotopes2015]. In Chapter 12 you saw why: each isotope has its votes. With such a number for $M$ the whole count would stop at 36 parts in a million (@fig:con-why-one-isotope). One can measure $M$ for the crystal in hand, and people did so for many years. But the last digits were hard to get.

::: figure fig:con-why-one-isotope {fig=f3-13-why-one-isotope width=1}
Two kinds of silicon on one axis. The band holds the values of ordinary silicon from different places. The line of silicon-28 is far thinner than it can be drawn. Data: [@nistisotopes2015], [@bartl2017].
:::

So the ball is made of silicon in which 99.99 percent of the atoms and more are silicon-28. If nearly all the voters have one opinion, you do not need to know the few others well. In the budget the molar mass is now the smallest line.

## Read the budget {#sec:con-read-the-budget}

Now all six lines are together. The uncertainties add as squares, and so @fig:con-budget-of-a-ball shows what part of the square each line has.

::: figure fig:con-budget-of-a-ball {fig=f3-13-budget-of-a-ball width=1}
The uncertainty budget of the first ball. Data: [@bartl2017].
:::

No line rules the others. This tells you how the work was done. When one line was large, people worked on it until it was as small as the others. After that there was little to win by improving one thing. Suppose that somebody finds a way to know the skin with no uncertainty. The total falls from 14 to 12, and that is all.

## A second ball {#sec:con-a-second-ball}

Here is the way out, or so it seems. A second ball is cut from the same crystal, and everything is measured again. This was done too, and the second ball gave 6.022140539(84), close to the first one. With $\sqrt{2}$ in mind, you expect that the mean has $14/\sqrt{2} = 10$ parts in a thousand million.

But ask what the two balls *share*. The same X-ray instrument gave the edge of the cell. The same laser light went past both balls. Both were compared with the same standard of mass. If this standard is a little too heavy, both balls are wrong in the same direction, and their mean is as wrong as each of them. A mean helps only against doubts that are different from ball to ball. You know this from Chapter 4: repeating does nothing against a bias.

::: derivation der:con-shared (The mean of two values with a shared doubt) {lean="none: sums of squares, written out in the text"}
Each of two values has an uncertainty of its own, $u_1$, and a shared one, $u_2$.

The errors of its own are different in the two values. In the sum they add as squares, $u_1^2 + u_1^2 = 2u_1^2$, and the mean is half the sum. So its own part is
$$ \frac{\sqrt{2u_1^2}}{2} = \frac{u_1}{\sqrt{2}}. $$

The shared error is the same number in both values. The mean of a number and itself is this number. So the shared part stays $u_2$.

The two parts have nothing to do with each other, and so they add as squares:
$$ u = \sqrt{\frac{u_1^2}{2} + u_2^2}. $$ {#eq:con-shared}
:::

::: example ex:con-shared-balls (What the second ball is worth)
Suppose that the volume, the mass and the edge of the cell are shared, and the other three lines are not. What is the uncertainty of the mean of the two balls?

*Shared.* From the budget, $u_2^2 = 7.0^2 + 6.1^2 + 5.2^2 = 113.3$, in squares of parts in a thousand million.

*Own.* For the first ball, $7.6^2 + 4.7^2 + 1.5^2 = 82.1$. The second has $6.0^2 + 6.2^2 + 1.3^2 = 76.1$. We take the middle, $u_1^2 = 79.1$.

*The mean.* With @eq:con-shared
$$ u = \sqrt{\qty{79.1}{}/2 + \qty{113.3}{}} = \qty{12.4}{}. $$

*Look back.* It is 12, not 10. The paper joined its results with more care than we did and gives 12 as well.
:::

So the answer to the question in the opening is none of the three. One ball has 14 and two have 12. Look at the last column of @fig:con-two-balls-shared: even a thousand balls would leave 10.6. To get below this line you need another instrument, not another ball.

::: figure fig:con-two-balls-shared {fig=f3-13-two-balls-shared width=1}
Squares of uncertainties. The mean makes the upper parts smaller and leaves the lower ones as they are. Computed from the budgets of [@bartl2017], with the choice of @ex:con-shared-balls.
:::

This is true in every laboratory. Ten titrations with one bottle of standard solution share this bottle. If you want to test the bottle, take a second one from another maker. And if you want to test all of the silicon at once, you need a way to $N_\mathrm{A}$ that has *no silicon in it*.

::: check chk:the-doubts-of-a-perfect-ball
1. The two balls gave 6.022140516 and 6.022140539. What is their mean, and how far is it from 6.02214076 in parts in a thousand million?
2. A friend says: "The skin weighs 78 µg, so the uncertainty of the mass is 78 µg." What has he mixed up?
3. Which line of the budget would become larger if the ball were made of ordinary silicon?
4. In @eq:con-shared, what is $u$ if nothing is shared? And if everything is?
:::
