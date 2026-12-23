---
title: Half and Half
---

A chemist makes 2-bromobutane from but-1-ene and hydrogen bromide. The product has a centre, so it must have a hand. She puts it into the polarimeter, and the scale says zero. Has the test of Section 6.1 failed?

## Equal parts {#sec:mir-equal}

Nothing has failed. Each molecule in the tube has a hand. But there are as many of the one as of the other, as in @fig:mir-equal, and each left-turning molecule undoes the work of a right-turning one.

::: figure fig:mir-equal {fig=o1-06-equal-parts-dark width=1}
One hundred molecules of each hand, mixed at random. The turns to the right and the turns to the left add up to zero.
:::

::: definition def:mir-racemate (Racemate) {lean="none: a definition in words"}
A **racemate** is a mixture of equal amounts of two enantiomers. It has the sign (±), as in (±)-2-bromobutane, and it does not turn light.
:::

The name comes from the Latin word for grapes on one stem. It was first given to an acid from the making of wine [@flack2009], and we shall meet it in @sec:mir-pasteur. A chemist who makes a molecule with one centre from molecules without a hand gets a racemate. Why this must be so is the last question of this chapter.

## Zero has two reasons {#sec:mir-zero}

So a zero on the scale does not say "no hand". @fig:mir-zero has the two reasons that you can expect, and a third one that is a warning.

::: figure fig:mir-zero {fig=o1-06-zero-has-two-reasons width=1}
A scale at zero, and what may be in the tube. The scale by itself cannot say which of the three it is.
:::

The third line is less rare than you may think. L-Alanine in water has a specific rotation of +2.4 only. A solution of 0.05 g/mL in a tube of 10 cm turns the light by 0.12°. An instrument of a school that reads to half a degree shows zero.

## What is left over {#sec:mir-excess}

Now the question from the beginning of the chapter. Of every 100 molecules, 90 turn light to the right and 10 to the left. By how much does the mixture turn it?

Take ten of the 90 and pair them with the 10. These twenty molecules do nothing together. What is left over? Eighty right-turning molecules in every hundred. The other twenty are only in the way, like water. So the mixture turns the light by 80 marks and not by 90. In @fig:mir-bars you can see it as a bar that is cut into pieces.

::: figure fig:mir-bars {fig=o1-06-excess-as-bars width=1}
90 of one hand and 10 of the other. Ten and ten undo each other, and eighty are left over.
:::

::: definition def:mir-enantiomeric-excess (Enantiomeric excess) {lean="none: a definition; the sum with shares follows"}
The **enantiomeric excess** $e$ of a sample is the share of one enantiomer minus the share of the other, in percent. We also say the *excess of one hand*.
:::

A pure hand has $e = 100\,\%$, a racemate has $e = 0$. In many papers you find the letters "ee" for it, as in "95 % ee".

Because the paired molecules do nothing, the excess is also what the scale tells you:
$$ e = \frac{[\alpha]\text{ of the sample}}{[\alpha]\text{ of the pure hand}} \times 100\,\%. $$ {#eq:mir-excess}
Both numbers must be from the same solvent, the same temperature and the same colour of light.

From the excess you often want to go back to the shares. How much of each hand is in the bottle?

::: derivation der:mir-share-from-angle (From the excess to the two shares) {lean="none: two linear equations"}
Let $x$ be the share of the hand in excess and $y$ the share of the other, both in percent. Two things are known:
$$ x + y = 100, \qquad x - y = e. $$
Add them, and $y$ goes away: $2x = 100 + e$. Subtract them, and $x$ goes away: $2y = 100 - e$. So
$$ x = \frac{100 + e}{2}, \qquad y = \frac{100 - e}{2}. $$ {#eq:mir-share}

*Three checks.* For $e = 100$ you get 100 and 0, one pure hand. For $e = 0$ you get 50 and 50, the racemate. For $e = 80$ you get 90 and 10, the mixture from above.
:::

Here is the same thing in words. The part of the sample that is not in excess is a racemate, and it is split into two equal halves. So the hand in excess has $e$ and half of the rest.

::: figure fig:mir-angle-share {fig=o1-06-angle-to-share width=1 interactive=angle-to-share}
The share of the right-turning hand against the angle, both compared with the pure hand. Zero is one half, and not nothing.
:::

::: example ex:mir-excess (Forth and back)
*Forth.* 90 and 10 percent: $e = 90 - 10 = 80\,\%$.

*Back.* A sample has an excess of 50 %. It does not hold 50 percent of the hand. It holds $(100 + 50)/2 = 75$ percent of it, and 25 percent of the other hand.
:::

::: example ex:mir-limonene (An oil that turns a little too little)
(+)-Limonene, a liquid from the peel of oranges, has a specific rotation of +123.8 without a solvent [@pubchem2026]. An invented sample shows +118.0. How much of the other hand is in it, if nothing else is?

*The excess.* $e = 118.0/123.8 \times 100\,\% = 95.3\,\%$.

*The shares.* $x = (100 + 95.3)/2 = 97.7$ percent of (+), and $y = 2.3$ percent of (−).

*A check from the shares.* 97.7 parts at +123.8 and 2.3 parts at −123.8 give $0.977 \times 123.8 - 0.023 \times 123.8 = 118.1$. That is the angle of the sample, up to rounding.
:::

A small loss in the angle is an even smaller share. The angle was 4.7 percent too low, and only 2.3 percent of the molecules had the wrong hand. Each wrong molecule counts twice: it is missing on one side, and it works on the other.

## A bromide of 1937 {#sec:mir-bromide}

In 1937 three chemists in London, Edward Hughes, Christopher Ingold and Standish Masterman, asked which side of a carbon atom is attacked when bromide leaves. They needed 2-bromooctane with as much of one hand as they could get. They made it from the alcohol octan-2-ol, and the angle told them how well it had worked. They did not have the pure hand. The best sample turned the light by 32.5. From several reactions they calculated what a pure hand would do, and used 33.8 [@hughes1937octyl].

::: example ex:mir-bromide-of-1937 (What was in the bottle)
One of their samples of 2-bromooctane had a specific rotation of −24.54. What was in it?

*The excess.* $e = 24.54/33.80 \times 100\,\% = 72.6\,\%$, and the sign says that it is the left-turning hand.

*The shares.* $x = (100 + 72.6)/2 = 86.3$ percent of (−)-2-bromooctane, and $y = 13.7$ percent of (+)-2-bromooctane.

*Why it matters.* If this bromide is changed into another substance, and the product is a mixture too, a part of the mixture was there before the reaction. Without the excess at the start, the excess at the end means nothing.
:::

The data lab of this chapter has more numbers of this paper (@lab:mir-angles-of-1937). Keep your table. In Chapter 8 it will tell how much of a product was turned inside out.

How sure is an excess that you get in this way? It is only as good as the number for the pure hand. If the true number is 35 and not 33.8, the excess of the sample is 70 % and not 73 %. Today other instruments count the two hands directly. They let the mixture run past a surface that has a hand itself, and one enantiomer comes out before the other. In Section 6.5 you will see why that works.

::: figure fig:mir-check-share {fig=o1-06-check-from-angle-to-share width=1}
Three samples of one substance on the same scale, for the check question. The pure hands stand at the ends.
:::

::: check chk:mir-share
1. Read the three angles in @fig:mir-check-share. Give the excess and both shares for each.
2. A sample has 60 percent of (+) and 40 percent of (−). The pure (+) hand has a specific rotation of +25. What does the sample show?
3. "The sample has an excess of 98 %, so 2 percent of it is the wrong hand." What is wrong with this sentence?
:::
