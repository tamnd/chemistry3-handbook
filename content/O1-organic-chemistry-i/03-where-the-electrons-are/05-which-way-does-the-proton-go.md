---
title: Which Way Does the Proton Go?
---

So far each acid stood in water and had its own number. In this book most protons go from one molecule to another, with a base that somebody has chosen. Will the proton go at all? You need two numbers and one subtraction to answer.

## Downhill {#sec:whe-downhill}

Think of a ladder with the strongest acids at the top, the other way round than the ladder of the halogens. Each rung is a place for a proton: a base with the proton on it is the acid of that rung. A proton on a high rung is held badly. Give it an empty rung further down, and it goes there. In @fig:whe-downhill the rungs are drawn to scale. One unit of $\mathrm{p}K_\mathrm{a}$ is a step of 5.7 kJ/mol, as in @sec:whe-worth.

::: figure fig:whe-downhill {fig=o1-03-downhill-for-a-proton width=1}
Places for a proton, with the height to scale. On the left the acid that has it, on the right the base without it. The solid arrow goes down, from ethanoic acid to the hydrogencarbonate ion. The dashed arrow would have to go up, from phenol to the same ion.
:::

So the short rule is: **a proton goes from the acid with the lower number to the base of the acid with the higher number**. The weaker acid and the weaker base are what you find most of in the end. How much of them? This comes out of two constants that you know.

::: derivation der:whe-k-from-two-pka (The constant of a proton transfer) {lean="none: a quotient of two constants and one logarithm"}
Let the acid $\ce{HA}$ give its proton to the base $\ce{B-}$:
$$ \ce{HA + B- <=> A- + HB}. $$
The old acid is $\ce{HA}$ and the new one is $\ce{HB}$. The constant of this reaction is
$$ K = \frac{[\ce{A-}][\ce{HB}]}{[\ce{HA}][\ce{B-}]}. $$
Multiply above and below by $[\ce{H3O+}]$ and sort:
$$ K = \frac{[\ce{H3O+}][\ce{A-}]}{[\ce{HA}]} \times \frac{[\ce{HB}]}{[\ce{H3O+}][\ce{B-}]} = \frac{K_\mathrm{a}(\ce{HA})}{K_\mathrm{a}(\ce{HB})}. $$
With $K_\mathrm{a} = 10^{-\mathrm{p}K_\mathrm{a}}$ the quotient becomes a difference:
$$ K = 10^{\,\mathrm{p}K_\mathrm{a}(\text{new acid}) \,-\, \mathrm{p}K_\mathrm{a}(\text{old acid})}. $$ {#eq:whe-k}
:::

If the new acid has the higher number, $K$ is larger than one. A quick test for the sign: a good transfer *ends* at the high number. The base may be neutral, as ammonia is, and nothing in the derivation changes.

What does $K$ mean in a glass? Suppose that you start with equal amounts of the acid and of the base, that a part $x$ of the protons goes over, and that the liquid takes no part. Then $K = x^2/(1 - x)^2$, and @fig:whe-which-way shows $x$ for each difference.

::: figure fig:whe-which-way {fig=o1-03-proton-goes-which-way width=1 interactive=proton-goes-which-way}
How many of the protons go over, when an acid and a base start in equal amounts. Below the axis is the difference of the two numbers, new acid minus old acid. The points are the reactions of this section and ammonia with ethanoic acid. In the web edition you can choose the acid and the base.
:::

The curve is steep. With a difference of 0 half of the protons go over. With 2 units it is 91 percent, with 4 units 99 percent. So a chemist who picks a base looks for one whose acid stands a few units higher, and then calls the reaction complete.

## A test that needs only soda {#sec:whe-soda}

::: example ex:whe-phenol-and-soda (Which one bubbles?)
*Given.* The hydrogencarbonate ion $\ce{HCO3-}$, from baking soda, is a base. With a proton it becomes carbon dioxide and water, and this acid has the value 6.35. Ethanoic acid has 4.76 and phenol has 9.99.

*Guess first.* Will both of them make bubbles?

*Ethanoic acid.* $K = 10^{6.35 - 4.76} = 10^{1.59}$, which is about 40. The proton goes over.

*Phenol.* $K = 10^{6.35 - 9.99} = 10^{-3.64} = 2 \times 10^{-4}$. From equal amounts only one or two protons in a hundred go over. That is too little carbon dioxide to leave the water.

*Check.* One acid stands above the rung of soda and the other below it. The two answers must lie on different sides of 1, and they do.
:::

You know the first half of this from the kitchen, where vinegar and baking soda foam. Chemists use the pair as a test, and @fig:whe-soda has the numbers. An unknown substance that makes soda foam has a group COOH, or an acid that is at least as strong. A phenol does not foam. Phenol is no substance for the kitchen, for it burns the skin, and it goes through the skin into the body and harms it there [@pubchem2026]. So this test belongs in a laboratory.

::: figure fig:whe-soda {fig=o1-03-soda-test-by-numbers width=1}
Two acids and the same base. Above, ethanoic acid gives its proton to the hydrogencarbonate ion, and carbon dioxide leaves as a gas. Below, phenol keeps nearly all its protons.
:::

The gas does one thing more. It leaves, and so the reaction cannot go back. A balance that loses a product goes on, as P2, Chapter 5, has shown. For the same reason even a small $K$ is not the end of a story. If a later step takes the ion away as soon as it is made, a base that is "too weak" by some units can still do its work. You will meet this again and again in organic chemistry.

## Choose a base {#sec:whe-choose}

::: example ex:whe-pull-the-alkyne-proton (Which base can take a proton from ethyne?)
*Given.* Ethyne has 25. The ion that it leaves, $\ce{HC#C-}$, can make a new bond between two carbon atoms, and so chemists want it. At hand are hydroxide, whose acid is water with 14.00, and the amide ion $\ce{NH2-}$, whose acid is ammonia with 35.

*Hydroxide.* $K = 10^{14 - 25} = 10^{-11}$. Here the new acid is water, the liquid itself, and the number 14.00 leaves it out of the constant: $K = [\ce{HC#C-}]/([\ce{HC#CH}][\ce{OH-}])$. With 1 mol of each in a litre, one proton in a hundred thousand million goes over. That is as good as nothing.

*Amide.* $K = 10^{35 - 25} = 10^{10}$. In a liquid that takes no part, all but one in a hundred thousand go over.

*How sure is this?* The values 25 and 35 are not measured in water, and they can be wrong by a unit or more. The answer is safe all the same, for ten units are left.
:::

@fig:whe-base-chooser shows the same choice for six bases. You need no more than the number of ethyne and a line.

::: figure fig:whe-base-chooser {fig=o1-03-base-chooser width=1}
Which base takes the proton of ethyne? Each base stands with the value of its acid. The bases whose acids have a higher number than ethyne can do it. The powers of ten are the constants of @eq:whe-k.
:::

## The liquid sets the limits {#sec:whe-solvent}

Why did nobody ask for the amide ion *in water*? Because it would not live there. Water is an acid with the number 14.00. For amide and water the constant is $10^{35 - 14} = 10^{21}$, so each amide ion takes a proton from the nearest water molecule and leaves a hydroxide ion. Sodium amide burns the skin, and with water it gives off a gas that can catch fire [@pubchem2026]. Only trained people work with it, in a laboratory. It is the same at the other end. An acid far stronger than $\ce{H3O+}$, such as hydrogen chloride, gives its proton to water and is gone. What is left is $\ce{H3O+}$. @fig:whe-solvent shows both ends.

::: figure fig:whe-solvent {fig=o1-03-solvent-sets-the-limit width=1}
Water sets the limits. No acid that is much stronger than $\ce{H3O+}$ stays whole in water, and no base that is much stronger than $\ce{OH-}$ stays as it is.
:::

So in water the strongest acid that lasts is $\ce{H3O+}$, and the strongest base is $\ce{OH-}$. A base that is stronger needs a liquid with no proton to give at that price. Ethyne and amide, for example, can meet in liquid ammonia. There the limit is the amide ion itself. This is one of the reasons why organic chemists have so many bottles of solvents: the solvent decides which bases are possible.

::: pitfall pit:whe-two-waters (Two numbers for water)
Some books print 14.00 for water, and others print 15.7. The second number is common in books of organic chemistry. An article that prints both calls it wrong [@wikipediawaterproperties2026]. Both describe the same water. They count it in two ways.

- In a solution water is not one of the dissolved substances, and its amount hardly changes. So it is left out of the constant: $K_\mathrm{a} = [\ce{H3O+}][\ce{OH-}] = 10^{-14.00}$. Then $\ce{H3O+}$ has the number 0.
- You can also treat water as one more dissolved acid, with 55.3 mol in each litre, and divide by that: $10^{-14.00}/55.3 = 10^{-15.74}$. Then $\ce{H3O+}$ has −1.74.

All other acids keep their numbers, and both ways give the same mixture in the glass. This book uses 14.00 and 0. Do not take one number from each row: a mixture is wrong by a factor of 55.
:::

## What the two numbers do not say {#sec:whe-not-said}

The two numbers say how far, and they do not say how fast. A proton that sits between two oxygen atoms, or between oxygen and nitrogen, mostly goes down the ladder as fast as the molecules can meet. A proton on carbon can take its time. The numbers are for water at 25 °C, too. In another liquid each of them is different. The *order* of acids of one family mostly stays, for all of them shift together. Take care with a pair in which one acid has a charge and the other has none, such as $\ce{NH4+}$ and ethanoic acid. Water holds ions well, and a liquid that does not can turn such an order round.

::: check chk:whe-direction
1. Phenol, 9.99, meets ammonia. The ammonium ion has 9.25. To which side does the balance lean, and how large is $K$?
2. Propan-2-one has the value 19.3. Which bases of @fig:whe-base-chooser can take a proton from it?
3. A litre of water gets 0.1 mol of hydrogen chloride. Another litre gets 0.1 mol of nitric acid, whose value is −1.3. The first acid is stronger by five or six powers of ten. Which litre has the lower pH?
4. A friend finds 15.7 for water in his book and computes $K = 10^{-9.3}$ for hydroxide and ethyne. You have $10^{-11}$. Who is right?
5. A chemist needs a small amount of an ion, and her base gives $K = 10^{-4}$. Is the reaction lost?
:::
