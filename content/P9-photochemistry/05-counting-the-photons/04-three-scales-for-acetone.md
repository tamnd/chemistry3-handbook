---
title: Three Scales for Acetone
---

Back to the three benches. We have the numbers behind them, for Michael Link and his colleagues put them into an open archive [@link2025]. So for once we need not believe anybody. We can compute.

## What was measured {#sec:qyd-what-was-measured}

M. A. Blitz, D. E. Heard and M. J. Pilling sent light of many colours into acetone vapour with helium in it. They wanted to know how many acetyl radicals each photon gives, and they turned each radical into something that glows in a laser beam. A brighter glow meant more radicals.

But how many is "more"? They compared every colour with one of them. The measurement at 248 nm was the reference [@blitz2006]. So the file does not hold yields. It holds how many *times* better the light of 248 nm was than the light of another colour.

Helium spoils the reaction. An excited molecule that hits a helium atom can lose its energy before it breaks. The more helium, the smaller the yield. What we want is the yield of a molecule that nobody disturbs. So we lay a straight line through the points of each colour and draw it back to no helium at all. (Chapter 6 is about such lines.)

A straight line is a rough tool here. Blitz and his colleagues saw the points bend for light above 300 nm, and all our colours lie there. They take the bend as a sign that acetone can break from two excited states [@blitz2006]. Keep this in mind for the table below.

::: figure fig:qyd-against-colour {fig=p9-05-acetone-against-colour width=1}
Acetone at 295 K, drawn back to no helium. The yield at 248 nm is set to 1. Each dot is our own fit of a straight line through the points of one colour, and the doubt of the fit is smaller than the dot [@link2025]. On these lines a photon of 302 nm is about ten times as good as one of 320 nm.
:::

Look at the scale in @fig:qyd-against-colour. At 302 nm the yield is 2.89 times that at 248 nm. This is no contradiction. At 248 nm a photon brings so much energy that many acetyl radicals fall apart again. At 302 nm it brings 86 kJ/mol less, and nearly all acetyl radicals stay whole. So you count more of them.

And look at the shape. From 302 to 327.5 nm the energy of the photon falls by 8 percent, and the yield falls to a twentieth.

## An open file is not a clean file {#sec:qyd-open-file}

We took the numbers as they stand in the archive, and two things in it made us stop.

::: figure fig:qyd-row-in-error {fig=p9-05-a-row-in-error width=1}
Six rows from the file, for 310.5 nm. One of them cannot be right. You see it without knowing any chemistry.
:::

In the row with 1.0 × 10¹⁷ helium atoms in a cubic centimetre stands the value 7571, and its doubt is given as 0.049. Its neighbours are 0.664 and 0.837. No straight line on Earth goes through these three. Another sheet of the same archive has 7.571 in this place, and 0.7571 would fit well between the neighbours. So most likely a decimal point slipped, twice in different ways.

May we write 0.7571? No. It is a good guess, and it stays a guess. We left the row out and say so here.

The second surprise is quieter. The whole series for 302 nm stands in the sheet *twice*, number for number. A program that reads all rows will not complain. It will take 26 points for 13, and it will tell you that the doubt of the line is smaller than it is, by a factor of $\sqrt{2}$. We used each point once.

The lesson is no reproach to anybody. The people who publish their files do science a service. In a closed file such things stand too, and nobody sees them.

## The shape and the height {#sec:qyd-shape-and-height}

To turn "2.89 times" into a yield, we need the yield at 248 nm. And now the three benches come in, for this is the number on which they disagree. The archive has 0.37 from Blitz and his colleagues themselves, 0.45 from the group of M. Somnitz and 0.535 from the group of B. Rajakumar [@link2025; @blitz2006; @somnitz2005; @rajakumar2008].

::: figure fig:qyd-same-shape {fig=p9-05-same-shape-other-height width=1 interactive=same-shape-other-height}
The same points on three scales. The axis has equal steps for equal factors, so another scale moves the curve up or down as a whole. In the reader you move the scale. The shape stays, and the line at 1 is where a first step must stop.
:::

| Wavelength in nm | compared with 248 nm | scale 0.37 | scale 0.45 | scale 0.535 |
| ---: | ---: | ---: | ---: | ---: |
| 302 | 2.89 ± 0.06 | 1.07 | 1.30 | 1.55 |
| 305.5 | 2.37 ± 0.03 | 0.88 | 1.07 | 1.27 |
| 308 | 1.77 ± 0.03 | 0.66 | 0.80 | 0.95 |
| 310.5 | 1.23 ± 0.03 | 0.46 | 0.56 | 0.66 |
| 312.5 | 0.75 ± 0.02 | 0.28 | 0.34 | 0.40 |
| 315 | 0.69 ± 0.01 | 0.25 | 0.31 | 0.37 |
| 317.5 | 0.489 ± 0.007 | 0.18 | 0.22 | 0.26 |
| 320 | 0.299 ± 0.004 | 0.11 | 0.13 | 0.16 |
| 322.5 | 0.255 ± 0.006 | 0.094 | 0.115 | 0.137 |
| 325 | 0.211 ± 0.005 | 0.078 | 0.095 | 0.113 |
| 327.5 | 0.133 ± 0.006 | 0.049 | 0.060 | 0.071 |

Table: Yields of whole acetyl radicals at 295 K without helium, on three scales. The doubts are only those of our straight lines, and the true ones are larger, because the points bend. If only the points with little helium count, below 4 × 10¹⁷ atoms in a cubic centimetre, the value for 302 nm stays within 3 percent. The values from 308 to 325 nm grow by 20 to 50 percent.

Which sentences can you defend, whatever the scale is? "Light of 302 nm is about ten times as good as light of 320 nm." This is a *ratio*, and the scale drops out: $2.89/0.299 = 9.7$. (With only the points of little helium it would be about 7. That is a doubt of the shape, and no scale can mend it.) Which sentences hang on the scale? "Every photon of 302 nm breaks a molecule." On one scale this may be so, and on the others the sentence is nonsense, as you will see now.

So a measured curve has a shape and a height, and they come from different experiments. The people who measured the shape are not to blame for the height.

## More than one {#sec:qyd-above-one}

::: figure fig:qyd-above-one {fig=p9-05-above-one width=0.9}
The yield at 302 nm on three scales, with the doubt of our line. One photon can give one acetyl radical at most, so nothing may stand above the dashed line. The mark on the left shows the largest reference that is allowed.
:::

::: example ex:qyd-acetone-scale (A yield that cannot be)
*The question.* On the scale 0.37 the yield of acetyl at 302 nm is 1.07. Is this a small slip or a real problem?

*What is allowed.* An excited molecule breaks once in its first step and gives one acetyl radical. For a methyl radical 1.42 was fine, because the second break gives another one. For acetyl there is no second source. So $\Phi \le 1$.

*Turn it round.* We have $\Phi(302) = 2.89 \times \Phi(248)$. If the left side is at most 1, then
$$ \Phi(248) \le \frac{1}{\qty{2.89}{}} = \qty{0.35}{} . $$
All three published values are above this: 0.37 by a little, 0.45 by a third, 0.535 by half.

*Look for a way out.* Three things could be wrong.

1. *The straight line.* We drew it back to a place where nobody measured. The point with the least helium gives 1.02 instead of 1.07. The error bar of this point reaches below 1. With 0.37 this may be the whole story.
2. *The scale.* Then 0.45 and 0.535 are too large.
3. *What was counted.* If something else than whole acetyl was counted at one of the two colours, then the 2.89 is no ratio of acetyl yields.

*Look back.* For the scales 0.45 and 0.535 the first way does not help, because the lowest point itself is at 1.24 and 1.47.
:::

Then is 0.37 the winner? It would be easy to say so. But go back to the example in Section 1. A laboratory that counted methyl found $x = 0.42$, so 0.58 whole acetyl radicals at 248 nm. Two papers that counted carbon monoxide leave 0.5 to 0.55 in thin gas, and for the first of them the archive has 0.45 [@link2025]. These people did not look at 302 nm at all. For them 0.37 is low, though the methyl count has a wide doubt.

So one kind of experiment asks for a reference of at most 0.35, and another kind asks for 0.45 to 0.58. Both cannot be right as they stand, and no arithmetic in this book will tell you which. Somewhere there is an error that nobody has found yet. What helps then is a measurement that does not use the 248 nm at all. There is one. In 2013 V. Khamaganov and J. Crowley measured at 300 and 308 nm and used chlorine as their counter of photons. Their yields agreed with the formula that Blitz and colleagues had made for theirs [@khamaganov2013]. This speaks for the *height* of the Blitz curve near 300 nm. About 248 nm it says nothing.

Does anybody need to know? Acetone floats in the air, high up, and sunlight breaks it there. The pieces help to make the radicals that clean the air. When the yields were measured again in 2004, the time that acetone lives up there before light breaks it became 2.5 to 10 times as long in the models as before [@blitz2004]. The people of the archive end with a wish. More direct measurements are needed [@link2025].

::: figure fig:qyd-check-shape {fig=p9-05-check-shape-or-height width=0.95}
For @chk:qyd-shape. The same yields on three scales between 305.5 and 320 nm.
:::

::: check chk:qyd-shape
1. Which of these sentences are true on each scale in @fig:qyd-check-shape? (a) "Light of 305.5 nm is about twice as good as light of 310.5 nm." (b) "At 308 nm more than seven of ten photons give an acetyl radical." (c) "From 305.5 to 320 nm the yield falls to about an eighth."
2. A fifth laboratory finds 0.30 at 248 nm. What is the yield at 302 nm then? Does this show that 0.30 is right?
3. You draw a straight line through 13 points. Then you find out that each point was in the file twice. What changes, the line or its doubt?
:::
