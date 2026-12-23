---
title: Three Protons, One Step
---

## The curve of a lemon {#sec:abt-citric}

At the beginning you drew a curve for citric acid. Three protons, so how many steep places? @fig:abt-citric has the answer. Get your drawing.

::: figure fig:abt-citric {fig=a1-05-citric-one-cliff width=1}
Citric acid, 25.00 mL with 0.100 mol/L, and base with 0.100 mol/L. The dashed lines mark where one, two and three protons are gone. Computed with the constants 3.128, 4.761 and 6.396 [@harveyacpka2026].
:::

One. The curve climbs in one long slope past 25 mL and past 50 mL, and nothing happens there. Then comes a cliff at 75 mL, and all three protons are behind it.

If you drew three steps, you are in good company. The formula has three protons, the equations are written as three lines, and each line has its own constant. But the lines on the paper have an order, and the molecules in the flask have none. While some molecules lose their first proton, others lose their second. At 25 mL there should be only $\mathrm{H_2Cit^-}$ if the protons went one after the other. In truth 77 percent of the molecules have this form. The others are divided between the form before it and the form after it.

::: example ex:abt-citric (Eight rows for citric acid)
25.00 mL of citric acid with 0.100 mol/L and base with 0.100 mol/L. The mean charge has three constants in it now, and @eq:abt-volume stays the same.

| V, in mL | 0 | 12.5 | 25 | 37.5 | 50 | 62.5 | 74.8 | 75 | 75.2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| pH | 2.08 | 3.12 | 3.95 | 4.76 | 5.58 | 6.42 | 8.48 | 9.40 | 10.31 |

From 12.5 to 62.5 mL the pH climbs by 0.8 for each 12.5 mL, nearly like a ruler. The mixture is one wide buffer. This is why citric acid and its salts are in so many foods and medicines: they hold the pH over a wide range.
:::

(P2 had other constants for citric acid, 2.96, 4.38 and 5.68. The two tables do not contradict each other. A constant changes a little with the salt in the water, and the one with the larger charges changes most. This is the subject of the next chapter.)

For the analysis this is no loss. One good cliff is enough, if you know that it counts three protons. Divide the amount of base by three, and you have the acid.

## How far apart must two constants be? {#sec:abt-distance}

Phosphoric acid has three protons as well. Its constants are 2.148, 7.199 and 12.35, about five units from each other. @fig:abt-phosphoric has two cliffs.

::: figure fig:abt-phosphoric {fig=a1-05-phosphoric-two-cliffs width=1}
Phosphoric acid, computed as in @fig:abt-citric. The third proton leaves so late that the water hides its step.
:::

At 25 mL the pH is 4.70, and at 50 mL it is 9.66. At 75 mL nothing can be seen. The third step has $K_\mathrm{a} = 10^{-12.35}$, and you know from @eq:abt-height that this is hopeless.

So a step shows if two things are true. The constant must be large enough for a cliff against the *water*, and it must be far enough from the *next constant*. What is far enough? Look at the middle form of an acid with two protons. At the first equivalence point it should be the only one. Its share there depends only on the distance $d = \mathrm{p}K_{\mathrm{a}2} - \mathrm{p}K_{\mathrm{a}1}$.

::: derivation der:abt-middle (The share of the middle form) {lean="none: elementary algebra with the shares of the forms"}
An acid with two protons has the forms $\ce{H2A}$, $\ce{HA-}$ and $\ce{A^2-}$. Compare the outer two with the middle one: $[\ce{H2A}]/[\ce{HA-}] = h/K_1$ and $[\ce{A^2-}]/[\ce{HA-}] = K_2/h$. The share of the middle form is
$$ \alpha_1 = \frac{1}{1 + h/K_1 + K_2/h} . $$
It is largest when the sum of the last two is smallest. Their product, $K_2/K_1$, is fixed, and two numbers with a fixed product have the smallest sum when they are equal. So $h = \sqrt{K_1K_2}$, and
$$ \alpha_1 = \frac{1}{1 + 2\sqrt{K_2/K_1}} = \frac{1}{1 + 2 \cdot 10^{-d/2}} . $$ {#eq:abt-middle}
:::

| Distance $d$ of the constants | Factor between them | Largest share of the middle form | An acid |
| --- | --- | --- | --- |
| 0.6 | 4 | 50 % | two equal places that do not feel each other |
| 1.3 | 21 | 70 % | tartaric acid, in grapes |
| 1.6 | 43 | 77 % | citric acid, its first two constants |
| 2.7 | 500 | 92 % | a step begins to show |
| 4.0 | 9600 | 98 % | carbonic acid |
| 5.1 | 112,000 | 99.4 % | phosphoric acid |

A share of 92 percent at a distance of 2.7 is where a small step begins to show, and Harvey gives a factor of 500 as the border [@harveyac92]. To *show* is not enough for a measurement. With a distance of 5, as in phosphoric acid, the pH climbs by 1.1 units within ± 1 percent of the volume, but by only 0.14 units within ± 0.1 percent. So this step is good for a result to about 1 percent. The border for a meter and 0.1 percent was a height of about 0.4 units (@sec:abt-will-it-work), and this takes a distance of 6. An eye with a dye needs two units, and this takes a distance of 8. You can slide the constants in @fig:abt-distance.

::: figure fig:abt-distance {fig=a1-05-distance-of-constants interactive=distance-of-constants width=1}
The curve of an acid with two protons. The first constant stays at 3, and the second one moves away. In print you see three distances. In the web edition you move it.
:::

The first row of the table is a surprise. Suppose a molecule has two acid groups at its two ends, exactly alike, and so far apart that neither feels the other. Then there are still two constants, and one is four times the other. Why? Because of counting. The full molecule has two protons to lose and only one place to lose from at each end, so there are two ways to give one. The middle form has one proton to give, but two places where it can take one back. Twice the chance to go and half the chance to come back make a factor of four.

## Two acids in one flask {#sec:abt-mixture}

A mixture behaves like one acid with several constants. If a strong and a weak acid are in the flask, the strong one goes first, and the weak one waits.

::: example ex:abt-mixture (Hydrochloric acid in vinegar)
25.00 mL have 0.060 mol/L of hydrochloric acid and 0.040 mol/L of ethanoic acid. Base with 0.100 mol/L runs in. At 15 mL the strong acid is used up, and at 25 mL both are. What does the curve show?

| V, in mL | 0 | 14.9 | 15.0 | 15.1 | 20.0 | 24.9 | 25.0 | 25.1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| pH | 1.22 | 3.10 | 3.19 | 3.27 | 4.76 | 6.75 | 8.53 | 10.30 |

At 15 mL there is only a soft bend. The end of the strong acid cannot be read to better than half a millilitre, because a strong acid and ethanoic acid are too near to each other. The second end is sharp and gives the *sum* of the two. The pH at 20 mL is 4.76, and this tells you which weak acid it is.
:::

With ammonium in the place of ethanoic acid it is the other way round. The first cliff is good and the second one does not exist. So before you titrate a mixture, write down its constants in a row, from the strong acid at the left to the water at the right. Each wide gap is a cliff that you can use. Each narrow one is a slope.

## Points from 1955 {#sec:abt-real}

All the curves in this chapter were computed. Does a real flask obey them? In 1955 Vincent Bower and Roger Bates at the National Bureau of Standards in Washington published tables for people who needed a solution with a given pH. The tables say how much sodium hydroxide goes to 50 mL of a solution with 0.1 mol/L of an acid salt, or of boric acid with potassium chloride, and all of it is made up to 100 mL [@bower1955]. Read them the other way round, and they are titration curves (@fig:abt-real).

::: figure fig:abt-real {fig=a1-05-real-curve-1955 width=1}
Potassium hydrogen phthalate, potassium dihydrogen phosphate and boric acid with sodium hydroxide. The dots are the values of the tables of 1955. The lines are computed with the constants of our table. Data: [@bower1955].
:::

The shape is right, all along the way, and the end of the phthalate comes at 50 mL as it should. But the dots do not lie on the lines. The measured pH is lower than the computed one, by 0.2 to 0.35 for phthalate and phosphate, and by less for boric acid. A meter in 1955 was better than that, for the authors give an uncertainty of 0.02. So something is missing in our equation. It is not the arithmetic. The data lab lets you look at it closely, and Chapter 6 says what it is.

::: check chk:abt-how-many-cliffs
@fig:abt-check-cliffs shows three curves. Each belongs to 25 mL of an acid with two protons and 0.100 mol/L.

1. The constants are 3.0 and 4.4 for one acid, 2.0 and 7.2 for another, and 6.4 and 10.3 for the third. Which curve is which?
2. For which of the three can you stop at the first end and get a good result?
3. An acid has two protons, and the constants are 2.0 and 11.5. How many cliffs do you see?
:::

::: figure fig:abt-check-cliffs {fig=a1-05-check-how-many-cliffs width=1}
For the check. Three acids with two protons each.
:::
