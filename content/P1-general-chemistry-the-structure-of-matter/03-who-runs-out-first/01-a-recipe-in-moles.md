---
title: A recipe in moles
---

A cheese sandwich takes two slices of bread and one slice of cheese. Nobody weighs them. The recipe counts pieces, and it works for one sandwich and for a school party.

A chemical equation is a recipe of the same kind. In @fig:lim-two-recipes the lower row says: two molecules of hydrogen and one molecule of oxygen make two molecules of water. The numbers in front of the formulas are the coefficients. They count molecules, and they say nothing about grams.

::: figure fig:lim-two-recipes {fig=p1-03-two-recipes width=1}
Two recipes that count pieces. White is hydrogen, and red with a white dot is oxygen. Count the atoms of the lower row on both sides: four of hydrogen and two of oxygen.
:::

A recipe can be made larger. Let the reaction run a dozen times, and each number becomes twelve times as large. Let it run $6.022\times10^{23}$ times, and each number becomes that many times as large. That many molecules are one mole, so the numbers of the equation are now moles.

| The reaction runs | $\ce{H2}$ | $\ce{O2}$ | $\ce{H2O}$ |
| --- | --- | --- | --- |
| once | 2 | 1 | 2 |
| a dozen times | 24 | 12 | 24 |
| a million times | 2 000 000 | 1 000 000 | 2 000 000 |
| $6.022\times10^{23}$ times | \qty{2}{mol} | \qty{1}{mol} | \qty{2}{mol} |

So you may read the equation in two ways, and both are true. Two *molecules* and one *molecule* make two *molecules*. Two *moles* and one *mole* make two *moles*.

And grams? Try it. One gram of hydrogen is $1/2.016 = 0.496$ mol. One gram of oxygen is $1/31.998 = 0.0313$ mol. The masses are equal, but there are 16 molecules of hydrogen for each molecule of oxygen, as @fig:lim-grams-are-not-the-recipe shows. The recipe asks for two. If you read the coefficients as grams, you are wrong by a large factor, and the factor is another one for each pair of substances.

::: figure fig:lim-grams-are-not-the-recipe {fig=p1-03-grams-are-not-the-recipe width=1}
Equal masses, and far from equal numbers. For each molecule in the box of oxygen there are 16 in the box of hydrogen. Each molecule that is drawn stands for $1.9\times10^{22}$.
:::

## From the equation to grams

A scale does not count. It weighs. So a recipe for the scale needs the molar masses, and they come from the formulas. Take ammonia, $\ce{NH3}$. Most of the fertilizer in the world begins with it, and it is made from nitrogen and hydrogen:

$$ \ce{N2 + 3H2 -> 2NH3} $$

One mole of nitrogen weighs 28.014 g. Three moles of hydrogen weigh $3 \times 2.016 = 6.048$ g. Two moles of ammonia weigh $2 \times 17.031 = 34.062$ g. This is the recipe for the scale: 28.014 g and 6.048 g give 34.062 g. You may halve it, or make it a thousand times larger. The proportion stays. @fig:lim-equation-to-grams has the three ways to read the equation, one below the other.

::: figure fig:lim-equation-to-grams {fig=p1-03-equation-to-grams width=1}
One equation in three rows. Four molecules become two, and four moles become two. The grams on both sides are equal. Blue with a white line is nitrogen.
:::

Now look at the middle row of @fig:lim-equation-to-grams. There are four moles on the left and two on the right. Has something been lost? No. Moles count molecules here, and molecules are taken apart and built again. Eight atoms are in the upper row on the left, and eight on the right. The atoms stay, so the mass stays. The number of molecules may change.

::: pitfall pit:lim-moles-stay (Do moles stay the same?)
Mass stays the same in a reaction. The number of atoms of each element stays the same. The number of molecules, and so the number of moles, need not. Two slices of bread and one slice of cheese are three things, and the sandwich is one.
:::

The recipe is used on a scale that is hard to picture. In 2024 the factories of the world put about 150 million tonnes of nitrogen into ammonia, as an estimate of the U.S. Geological Survey says [@usgsnitrogen2025]. For each 28.014 g of nitrogen the recipe asks for 6.048 g of hydrogen. So this nitrogen took about 32 million tonnes of hydrogen, and the ammonia weighed about 182 million tonnes. You found that with one equation, two molar masses and one line of a report.

## From one powder to the other

Here is the recipe of the glasses at the start of the chapter. Baking soda is $\ce{NaHCO3}$. Citric acid is $\ce{C6H8O7}$. In water they give carbon dioxide, water, and a salt that stays in the water:

$$ \ce{3NaHCO3 + C6H8O7 -> 3CO2 + 3H2O + Na3C6H5O7} $$ {#eq:lim-foam}

The recipe takes three units of soda for one molecule of acid. Why three? Each unit of soda takes one hydrogen ion from the acid, and a molecule of citric acid has three to give.

::: example ex:lim-acid-for-soda (How much acid does the soda of one glass need?)
A glass has 2.00 g of soda. We go in three steps.

First, the amount of soda. One mole of $\ce{NaHCO3}$ weighs 84.006 g, so
$$ n(\ce{NaHCO3}) = \frac{\qty{2.00}{g}}{\qty{84.006}{g/mol}} = \qty{0.02381}{mol}. $$

Second, the recipe. For three moles of soda it takes one mole of acid, so
$$ n(\ce{C6H8O7}) = \frac{\qty{2.00}{g}}{3 \times \qty{84.006}{g/mol}} = \qty{0.007936}{mol}. $$

Third, back to grams. One mole of citric acid weighs 192.123 g, so
$$ m(\ce{C6H8O7}) = \qty{0.007936}{mol} \times \qty{192.123}{g/mol} = \qty{1.525}{g}. $$

The gas comes from the same recipe. Three units of soda give three molecules of $\ce{CO2}$, so there is \qty{0.02381}{mol} of it, and it weighs $0.02381 \times 44.009 = 1.048$ g.
:::

@fig:lim-gram-to-gram has the way as a path. You can only cross from one substance to another in the middle, where the amounts are in moles. There is no bridge from grams to grams.

::: figure fig:lim-gram-to-gram {fig=p1-03-gram-to-gram width=1}
From 2.00 g of soda to the acid that it needs. The two outer steps change the unit. The middle step uses the coefficients, and it is the only one that goes from one substance to the other.
:::

Is the answer sensible? The recipe takes three units of soda for one of acid, and still we need almost as many grams of acid as of soda. A molecule of citric acid is heavy, more than twice as heavy as a unit of baking soda. That makes up for most of the three. A look like this takes ten seconds, and it finds many errors.

Now go back to @fig:lim-opening with the number 1.525 g. Which of the five glasses got less acid than the soda needs? Which got more? Keep your answer for the next section. @fig:lim-three-views-foam puts the recipe beside the foam and the particles.

::: figure fig:lim-three-views-foam {fig=p1-03-three-views-foam width=1}
The foam in three views. In the middle the ions that react are drawn: three hydrogencarbonate ions from the soda and three hydrogen ions, the single white balls, from one molecule of citric acid. The charges are not drawn. On the right are the masses for one glass.
:::

::: check chk:a-recipe-in-moles
1. Read $\ce{4Fe + 3O2 -> 2Fe2O3}$ aloud twice, once with molecules and atoms and once with moles.
2. How many moles of oxygen does \qty{0.20}{mol} of iron need by this recipe?
3. Methane burns by $\ce{CH4 + 2O2 -> CO2 + 2H2O}$. What mass of oxygen does 16.0 g of methane need?
4. A friend says: "In the equation of ammonia four moles become two. So half of the mass must be lost." What do you answer?
5. You have equal masses of nitrogen and hydrogen. Which has more molecules, and how many times as many? Which one is short for the recipe of ammonia?
:::
