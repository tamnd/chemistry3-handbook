---
title: Cold and Warm
---

One cation with two poor places waits for one bromide ion. If the bromide gives its pair to the second carbon atom, you get 3-bromobut-1-ene. If it gives the pair to the fourth one, you get 1-bromobut-2-ene, and the double bond has moved to the middle. Both are in @fig:cjg-two-products.

::: figure fig:cjg-two-products {fig=o1-11-two-places-two-products width=1}
The same cation and the same bromide ion give two products.
:::

::: definition def:cjg-one-two-and-one-four (1,2-addition and 1,4-addition) {lean="none: a definition, with nothing to prove"}
Count the four carbon atoms of the conjugated row from 1 to 4. When the two parts of the reagent end up on neighbours, this is a **1,2-addition**. When they end up on the two ends of the row, it is a **1,4-addition**, and the double bond that is left stands between atoms 2 and 3.
:::

The numbers count along the row of four, and they are not the numbers in the name of the product. To keep the two apart we say *near product* and *far product*. In the near product the bromine sits beside the carbon atom that got the hydrogen, and in the far product it sits at the other end.

## Two answers from one flask {#sec:cjg-two-answers}

What did you predict for the flask that is warmed? @fig:cjg-cold-and-warm has the shares from two textbooks. The first book is one of Elsheimer. We did not open it. Its numbers stand in a drawing on Wikimedia Commons, and an article of Wikipedia names the book for them [@commonsbutadiene2026; @wikipediakinetic2026]. The second book is an open map of the textbook of Wade [@libretextswade2026].

::: figure fig:cjg-cold-and-warm {fig=o1-11-cold-and-warm width=1}
Shares of the near and the far product, in percent, at four temperatures. E is the first book and W is the second one.
:::

At 0 °C most of the molecules are the near product. At 40 °C most of them are the far product. The ratio turns round. And what of the flask that you were asked about, which was filled in the cold and then warmed? Its molecules do not stay as they are. Lecture notes of the University of Alberta say it: when it is warm, 3-bromobut-1-ene can turn back into the cation and then become 1-bromobut-2-ene [@albertadienes2013]. So this flask moves towards the mixture of 40 °C, with 15 to 85.

The two books do not agree at 0 °C. One says 71 to 29, and the other 60 to 40. Neither the drawing nor the page of the second book names the paper from which its numbers come. The addition was measured in 1936 by Kharasch and his co-workers [@kharasch1936], but this paper is closed and we could not read it. So take the numbers as good to about 10 in 100 at 0 °C. That the ratio turns round is not in doubt.

It is the change in the standing flask that gives the secret away. If the temperature only made the bromide ion choose in another way, the molecules that were finished in the cold would stay as they were. They do not. So there must be a way back. A molecule of the near product can lose its bromide ion again, and then the same cation is there, with the same two poor places. It gets a second chance, and a third one.

## The lower hill and the lower valley {#sec:cjg-crossing}

Draw the heights, and it becomes clear (@fig:cjg-crossing). The cation lies in the middle. On the left there is a low hill, and behind it a valley. On the right there is a higher hill, and behind it a deeper valley.

::: figure fig:cjg-crossing {fig=o1-11-cross-over-profile width=1}
Two ways down from one cation. The way to the near product has the lower hill, and the way to the far product ends in the lower valley. The differences are those of the two examples below. The heights are not to scale.
:::

In the cold, a molecule gets over the low hill more often than over the high one. Once it is in the valley, it stays there, because the way back is long and there is little energy for it. So the hills decide.

In the warm, the molecules climb back out, again and again. In the end each valley has as many molecules as belong to its depth. The hills do not count any more. They only say how long it takes.

::: definition def:cjg-kinetic-control (Kinetic control) {lean="none: a definition, with nothing to prove"}
A mixture is under **kinetic control** when the products do not change into each other during the time of the reaction. The ratio of the products is then the ratio of the rates at which they form.
:::

::: definition def:cjg-thermodynamic-control (Thermodynamic control) {lean="none: a definition, with nothing to prove"}
A mixture is under **thermodynamic control** when the products have changed into each other until their ratio does not move any more. The ratio is then an equilibrium constant, and it does not depend on the hills.
:::

Read the two definitions again and look for the word "temperature". It is not there. What counts is whether the way back was open for long enough. Warmth opens it. So does time.

::: example ex:cjg-cold-ratio
**What the cold ratio says.** *At 0 °C the first book gives 71 to 29. By how much does the height of the two hills differ?*

*Solution.* Both products form from the same cation and with the same bromide ion, so all amounts cancel in the ratio of the rates. With the equation of Arrhenius (@law:fas-arrhenius) and the same factor $A$ on both ways,
$$ \frac{\text{near}}{\text{far}} = \mathrm{e}^{\Delta E_\mathrm{a}/(RT)}, \qquad \Delta E_\mathrm{a} = RT \ln\frac{71}{29}. $$ {#eq:cjg-hills}
$R$ is the gas constant, \const[4]{R}. With $RT = \qty{2.271}{kJ/mol}$ at 273.15 K and $\ln(71/29) = 0.895$,
$$ \Delta E_\mathrm{a} = \qty{2.271}{kJ/mol} \times \qty{0.895}{} = \qty{2.0}{kJ/mol}. $$

*Check.* With 72 or 70 in place of 71 you get 2.1 or 1.9, so the last digit is about right for this book. With the 60 to 40 of the second book it would be only 0.9 kJ/mol. The same factor $A$ is an assumption. We have not seen it tested for this cation.
:::

::: example ex:cjg-warm-ratio
**What the warm ratio says.** *At 40 °C both books give 15 to 85. By how much does the depth of the two valleys differ?*

*Solution.* If the exchange has come to rest, the ratio is the constant of the equilibrium between the two bromides. The law that ties a constant to a difference of Gibbs energies is @eq:far-gibbs-constant:
$$ \Delta G^\circ = -RT \ln\frac{85}{15}. $$ {#eq:cjg-valleys}
At 313.15 K, $RT$ is 2.604 kJ/mol, and $\ln(85/15) = 1.735$. This gives
<!-- chb:allow N007 the constant is the measured ratio of the shares, not a value from a table of the volume -->
$$ \Delta G^\circ = -\qty{2.604}{kJ/mol} \times \qty{1.735}{} = \qty{-4.5}{kJ/mol}. $$
The far product lies 4.5 kJ/mol lower.

*Check.* It has its double bond inside the chain, and the near product has it at the end. For the butenes this by itself was 10 kJ/mol, so the sign is right and the size is not strange.
:::

Two or four kilojoules are little. A single hydrogen bond in water is worth several times more. And still they decide what the main product is.

## Why is the near one faster? {#sec:cjg-why-near}

You could think that the charge prefers the second carbon atom, which has two carbon neighbours, to the fourth one, which has only one. That is a part of the answer. But there is a neat experiment, published in 1979 by Nordlander and two co-workers [@nordlander1979]. They took penta-1,3-diene. After a hydrogen ion has gone to its end, the two poor places of the cation are alike, except for the heavy hydrogen atom itself: each has one methyl group. To tell the two products apart, they used heavy hydrogen, D, in place of H.

If only the charge counted, the result would have to be 50 to 50. But at −78 °C about 75 of 100 molecules were still the near product [@libretextsdienes2026]. The reason is simple. When DCl gives its D⁺ away, its chloride ion is right beside the place where this happened. It does not have to look for the far end. It is already standing at the near one.

## The question to the flask {#sec:cjg-tests}

Move the slider in @fig:cjg-slider and watch what cold does. It does not change the end. It only puts it off. In this computation the near product is the main one for four days at 0 °C, for five hours at 20 °C, and for only twenty minutes at 40 °C.

::: figure fig:cjg-slider {fig=o1-11-cold-warm-slider width=1 interactive=cold-warm-slider}
The share of the near product against the time, at 0, 20 and 40 °C. Computed with the two differences of the examples. The height of the way back, 95 kJ/mol, is our choice, so trust the shape and the order of the curves and not the times.
:::

How do you find out which control rules in a real flask? The ratio by itself does not say it. A ratio of 71 to 29 can be the one or the other. You need a second look, and @fig:cjg-two-tests has two kinds of it.

::: figure fig:cjg-two-tests {fig=o1-11-two-tests-for-control width=1}
Two tests. If the ratio changes with time, or if a pure product changes into the mixture, then there is a way back.
:::

*Look early and look late.* If the ratio is the same, either nothing goes back or all is at rest already. If it has moved, you saw a mixture on its way.

*Put the pure product back.* In the second test a chemist starts from the pure near product, under the same conditions and with the acid. If the far one appears, the way back is open. This test is the stronger one.

And there are reactions for which you need no test. When both valleys lie far below the hills, no molecule comes back in a human lifetime (@fig:cjg-closed). Then the hills decide for ever, and the product that forms faster is the one that you will find, however long you wait. Many reactions of this volume are of this kind.

::: figure fig:cjg-closed {fig=o1-11-when-the-ways-back-are-closed width=1}
The same two hills over valleys that lie high and over valleys that lie low.
:::

One more thing about dienes, for later. A diene in the shape of a hook can catch an alkene with both of its ends at once, and a ring closes. This is one of the most useful reactions for building molecules, and Volume O7 has it.

::: check chk:cjg-control
1. In @fig:cjg-check-control you see the share of the near product against time in three flasks. Which flask is under kinetic control, which one has come to thermodynamic control, and which one is still on its way?
2. In the cold flask, does no molecule at all form the far product?
3. A friend says: "At 40 °C the far product forms faster." What would you answer?
4. By what factor does the ratio near to far change between 0 and 40 °C if only the hills count, with 2.0 kJ/mol?
:::

::: figure fig:cjg-check-control {fig=o1-11-check-which-control width=1}
Three flasks for question 1.
:::
