---
title: Weighing rays and organs
---

Two pieces of living tissue have got the same energy in each kilogram. In one the energy came with X-rays, in the other with alpha particles. Many experiments with cells say: the second piece is worse off [@wikipediaequivalentdose2026]. The gray cannot tell them apart. So people made a second unit.

## Close together or far apart {#sec:dse-close-or-far}

An electron loses its energy bit by bit. The breaks along its way are far apart. An alpha particle loses all its energy on a path that is shorter than the outer layer of the skin is thick. Its breaks lie close together, and where many breaks are near each other, a repair goes wrong more often.

::: figure fig:dse-same-gray {fig=p10-06-same-gray-other-sievert width=1}
Two nuclei of cells with the same number of breaks. Left: three electrons, and the breaks lie far apart. Right: one alpha particle with all the breaks on a line. Drawn from an invented pattern.
:::

For this reason each kind of ray gets a *weight*, $w_\mathrm{R}$. The weight times the absorbed dose is the *equivalent dose* $H$ of a tissue:
$$ H = w_\mathrm{R}\,D $$ {#eq:dse-equivalent}
A weight has no unit. Still, the result gets another name, the sievert (Sv), so that nobody mixes up the two numbers.

::: figure fig:dse-weights-rays {fig=p10-06-weights-for-rays width=1}
The weights of some rays, as an international commission set them in 2007 [@wikipediaequivalentdose2026].
:::

X-rays, gamma rays and electrons have the weight 1, and alpha particles have 20. The law of the United States has the same two numbers [@cfrrayweights2026]. For neutrons the weight depends on their energy.

Look at how round these numbers are. Nobody has ever measured "20". Experiments with different cells and different kinds of damage gave different ratios, and a commission of experts chose one number that is good enough for planning. *A weight is a decision, and it rests on experiments.*

One warning belongs beside the 20. An alpha particle does not get through the outer layer of the skin (@sec:dec-inside). Where it does not arrive, it leaves no dose, and 20 times nothing is nothing.

## Shares that add up to one {#sec:dse-shares}

A picture of the chest gives a dose to the chest and nearly none to the feet. Radon in the air gives its dose to the lungs. How do you compare such a dose with one that reaches the whole body?

The idea is again a weight. Imagine that the whole body gets the same dose, and that all the later harm is one cake. Which slice belongs to the lungs, which to the skin? The slices are the weights $w_\mathrm{T}$ of the organs, and together they are one.

::: figure fig:dse-weights-organs {fig=p10-06-weights-for-organs width=1}
The shares of the organs in the set of 2007. They add up to 1.00 [@wikipediaeffectivedose2026].
:::

::: definition def:dse-effective-dose (Effective dose) {concept=effective-dose lean="none: a definition, with nothing to prove"}
The **effective dose** $E$ is the sum of the equivalent doses of all organs, each one times the weight of its organ:
$$ E = \sum_\mathrm{T} w_\mathrm{T}\,H_\mathrm{T} $$ {#eq:dse-effective}
Its unit is the sievert. It is the dose which the *whole* body would need to have the same later harm, in the mean of many people.
:::

When a newspaper or a report says millisievert, it nearly always means this number.

::: example ex:dse-two-organs (Two organs and a whole body)
*Given.* An invented examination with X-rays gives 10 mGy to the lungs and 5 mGy to the stomach. All other organs get nothing. *What is the effective dose?*

*First weight.* For X-rays it is 1. The equivalent doses are 10 mSv and 5 mSv.

*Second weight.* Lungs and stomach have 0.12 each:
$$ E = \qty{0.12}{}\times\qty{10}{mSv} + \qty{0.12}{}\times\qty{5}{mSv} = \qty{1.8}{mSv} $$

*Look back.* The result is smaller than both doses, and it has to be: the rest of the body got nothing. If all organs had 5 mSv, the shares would add up to one and the effective dose would be 5 mSv.
:::

## A number for planning {#sec:dse-for-planning}

Now follow the stone of the first page through all three questions.

::: figure fig:dse-one-source {fig=p10-06-one-source-three-numbers interactive=dse-one-source-three-numbers width=1}
One source, three questions. How often does it decay? How much energy stays in each kilogram of a person who sits there for a whole year? What weight does it have? The source is invented: each decay gives 1 MeV as gamma rays, and 5.5 percent of it stays in 70 kg.
:::

From step to step more must be known. The becquerel needs a counter. The gray needs also the place, the time and the mass. The sievert needs also a table of weights, and the table was made for a *mean* person: women and men, young and old in one. In 1977 the table had 0.25 for the glands that make egg cells and sperm, and 0.03 for the thyroid [@cfrorganweights2026]. In 2007 the same two had 0.08 and 0.04. No body changed in these thirty years. The knowledge changed, and so did the judgement. The law of the United States still uses the older set.

So the sievert is a number for planning. It is good for the question "which of two ways of working gives the workers less?" It is not made for the question "what will happen to me?" Children, for example, are more sensitive than the mean [@epafacts2026], and the table does not say so.

> **Old units.** In older books and in the United States you still meet three other names. One *curie* is $\qty{3.7e10}{Bq}$, about the activity of one gram of radium. One *rad* is 0.01 Gy, and one *rem* is 0.01 Sv [@epaunits2026]. So 100 millirem are 1 mSv. This book uses them nowhere else.

::: figure fig:dse-check-compare {fig=p10-06-check-gray-to-sievert width=1}
Six pairs of numbers. In which pairs may you say which one is larger?
:::

::: check chk:weighing-rays-and-organs
1. Decide for each pair of @fig:dse-check-compare. Which piece is missing where the answer is no?
2. A tissue gets 2 mGy from alpha particles. What is its equivalent dose?
3. The lungs get 5 mSv in one case, and the skin gets 5 mSv in another. In which case is the effective dose larger, and by what factor?
4. Your friend asks: "Which instrument shows the effective dose of my body?" What do you answer?
:::
