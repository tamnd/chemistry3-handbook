---
title: Molar mass and formula
---

In 1928 Albert Szent-Györgyi, in Cambridge, had a few white crystals that nobody could name. He had taken them out of adrenal glands, 300 mg from each kilogram. Orange juice gave him the same crystals, about 100 mg from each litre [@szentgyorgyi1928]. What was it? A chemist who asks this asks for a formula: which atoms, and how many of each in one molecule.

He could not see a molecule. He could weigh. By the end of this section you will find the formula from his own numbers, with the arithmetic of the coins and nothing more.

## The price of a mole

For the spoon of salt you divided by 58.44 g, the mass of one mole. We need this number so often that it has a name.

::: definition def:mol-molar-mass (Molar mass) {lean="none: a definition, with nothing to prove"}
The **molar mass** $M$ of a substance is its mass for each mole of it,
$$ M = \frac{m}{n}. $$ {#eq:mol-molar-mass}
Chemists give it in \unit{g/mol}. For sodium chloride, $M = \qty{58.44}{g/mol}$.
:::

It works like a price. Apples cost 3 euros for each kilogram: with the price you go from kilograms to money, and from money back to kilograms. The molar mass is grams for each mole, so $m = n\,M$ and $n = m/M$. You need not learn three formulas. Write the units, and they show the way: grams divided by grams for each mole leave moles.

You can read a molar mass from a formula. Take glucose, the sugar in grapes and in your blood, $\ce{C6H12O6}$. Each small number counts the atoms before it in one molecule. Turn the molecule in @fig:mol-glucose and count them yourself.

::: figure fig:mol-glucose {fig=p1-02-glucose width=0.75 interactive=glucose-turn}
One molecule of glucose in the form of a ring. In water almost all glucose molecules are rings. Red is oxygen, grey is carbon, and the small white balls are hydrogen. The places of the atoms are calculated.
:::

Six carbons, twelve hydrogens, six oxygens. Add what they weigh, as in @fig:mol-molar-mass-from-formula, and read the sum in grams:

$$ M = 6 \times \qty{12.011}{} + 12 \times \qty{1.008}{} + 6 \times \qty{15.999}{} = \qty{180.156}{g/mol}. $$

::: figure fig:mol-molar-mass-from-formula {fig=p1-02-molar-mass-from-formula width=1}
The molar mass of glucose, taken apart. Above, one ball for each atom of the molecule. Below, the mass that each element brings to one mole. The twelve hydrogens are half of the atoms, and they are almost lost in the bar.
:::

::: pitfall pit:mol-brackets (Brackets and dots)
A small number after a bracket counts everything inside. One unit of $\ce{Ca(OH)2}$ has one calcium, *two* oxygens and *two* hydrogens, so $M = 40.078 + 2 \times 15.999 + 2 \times 1.008 = 74.09$ g/mol. The large number after a dot counts everything behind it. The blue crystals $\ce{CuSO4 * 5H2O}$ have five molecules of water for each $\ce{CuSO4}$. These waters are on the scale too: $159.60 + 5 \times 18.015 = 249.68$ g/mol.
:::

## A map for the whole chapter

Many people lose their way in questions with moles because they learn each question as a new recipe. There is only one map, in @fig:mol-map. It has towns and roads, and each road has one number on it. You multiply in one direction and divide in the other.

::: figure fig:mol-map {fig=p1-02-mole-map width=1}
The amount in moles is the town in the middle, and all roads go through it. To follow an arrow, do what is written beside it. The dashed road, to the volume of a gas, opens in the next section.
:::

Where are you, and where do you want to go? From a mass to the number of molecules there are two roads, one after the other. If you do not know how to start, go to moles first.

## How much hydrogen is in water?

Two of the three atoms in $\ce{H2O}$ are hydrogen. So water is 67 percent hydrogen. Is it?

Weigh it. One mole of water is 18.015 g, and the hydrogen in it is $2 \times 1.008 = 2.016$ g. That is $2.016/18.015 = 11.2$ percent. @fig:mol-two-shares has both answers side by side, and both are true.

::: figure fig:mol-two-shares {fig=p1-02-mass-share-and-atom-share width=1}
The share of hydrogen in water, counted by atoms on the left and by mass on the right. It is the same water.
:::

A percent without "of what" says nothing. When an analysis gives percent, it nearly always means the mass, because a mass is what the scale gives. For glucose the shares of the mass are 40.0 percent carbon, 6.7 percent hydrogen and 53.3 percent oxygen.

## How to weigh the atoms in a crystal

So a formula gives percentages. Szent-Györgyi needed the way back. First he needed the percentages themselves, and he sent his crystals to a laboratory in Tübingen that could get them from a crumb.

The method is to burn it. In pure oxygen all its carbon becomes $\ce{CO2}$ and all its hydrogen becomes water. The gas then goes through two small tubes, as @fig:mol-burn-and-weigh shows. The first is filled with a salt that holds water, the second with a mixture that holds $\ce{CO2}$. You weigh each tube before and after. Fritz Pregl had made this work with 2 to 4 mg of a substance, on a balance that feels a thousandth of a milligram [@pregl1923].

::: figure fig:mol-burn-and-weigh {fig=p1-02-burn-and-weigh width=1}
An analysis by burning, simplified. The numbers are those of 1928 [@szentgyorgyi1928]. The two tubes on the right become heavier, and by how much is the whole result.
:::

::: example ex:mol-burn (From two small tubes to three percentages)
The sample of the crystals weighed 4.600 mg. It gave 6.865 mg of $\ce{CO2}$ and 1.97 mg of water [@szentgyorgyi1928]. How much carbon, hydrogen and oxygen were in it?

One mole of $\ce{CO2}$ is 44.009 g, and 12.011 g of it is carbon. So the carbon was
$$ m(\ce{C}) = \qty{6.865}{mg} \times \frac{\qty{12.011}{}}{\qty{44.009}{}} = \qty{1.874}{mg}. $$
In the same way the hydrogen was
$$ m(\ce{H}) = \qty{1.97}{mg} \times \frac{\qty{2.016}{}}{\qty{18.015}{}} = \qty{0.220}{mg}. $$
The laboratory found no nitrogen, sulfur, chlorine or phosphorus. What is left must be oxygen: $4.600 - 1.874 - 0.220 = 2.506$ mg. As shares of 4.600 mg this makes 40.7 percent carbon, 4.8 percent hydrogen and 54.5 percent oxygen.
:::

Note what was never measured. Nobody weighed the oxygen. It is the rest, and it carries the mistakes of the other two.

## From percentages to a formula

The crystals from orange juice went through the same analysis: 40.9 percent carbon, 4.5 percent hydrogen, 54.6 percent oxygen. Does a molecule have more oxygen atoms than carbon atoms? The masses seem to say yes. But an oxygen atom is heavier than a carbon atom, so a comparison of masses misleads you. We have to count, and to count we go to moles.

::: example ex:mol-vitamin-c (The formula of the crystals)
Take 100 g of the crystals. Then the percentages are grams.
$$ n(\ce{C}) = \frac{\qty{40.9}{g}}{\qty{12.011}{g/mol}} = \qty{3.41}{mol} $$
$$ n(\ce{H}) = \frac{\qty{4.5}{g}}{\qty{1.008}{g/mol}} = \qty{4.46}{mol} $$
$$ n(\ce{O}) = \frac{\qty{54.6}{g}}{\qty{15.999}{g/mol}} = \qty{3.41}{mol} $$
Carbon and oxygen are equal. Divide all three by the smallest: $1 : 1.31 : 1.00$. A molecule has whole atoms, so look for a factor that makes whole numbers. With 2 the hydrogen is 2.62. With 3 it is 3.93, close to 4. The atoms are in the ratio $3 : 4 : 3$, and the simplest formula is $\ce{C3H4O3}$.
:::

@fig:mol-vitamin-c has the same three steps as bars.

::: figure fig:mol-vitamin-c {fig=p1-02-vitamin-c-analysis width=1}
From an analysis to a ratio. The large bar of oxygen shrinks to the size of carbon when you count atoms, and the small bar of hydrogen becomes the largest.
:::

::: definition def:mol-empirical-formula (Empirical formula) {lean="none: a definition, with nothing to prove"}
The **empirical formula** of a substance has the ratio of its atoms in the smallest whole numbers. For the crystals it is $\ce{C3H4O3}$.
:::

*Empirical* means "from experience": it is all that an analysis by itself can tell you.

## Is 3.93 a 4?

Do not let this pass too easily. Somebody who hopes for a 4 will find one. What do the *other* crystals say, those from the glands? Their 40.7, 4.8 and 54.5 percent give $1 : 1.405 : 1.005$. Times three, the hydrogen is 4.2. Times five, it is 7.0, and the formula is $\ce{C5H7O5}$. That fits better!

So one analysis says $\ce{C3H4O3}$, and the other one says $\ce{C5H7O5}$. The weak spot is the hydrogen. It is so light that a mistake of 0.4 percent of the sample is a twelfth of all the hydrogen there is. And larger mistakes happen in good laboratories. For a study of 2022, five pure substances went to 18 laboratories. Of 436 results, 47 were off by more than 0.4 percent of the sample [@kuveke2022]. @fig:mol-is-it-a-four has bars of this size on both analyses. Look at three carbon atoms and at five: each time both bars reach the whole number. The two formulas are both possible.

::: figure fig:mol-is-it-a-four {fig=p1-02-is-it-a-four width=1}
How many hydrogen atoms belong to one, two, three and more carbon atoms? The dots are the two analyses of 1928 [@szentgyorgyi1928]. The bars show what an error of 0.4 percent of the sample does. The dark lines are 4 and 7.
:::

A better balance would help. A different measurement helps more.

## From the ratio to the molecule

Look at @fig:mol-same-empirical-formula. Formaldehyde, a poisonous gas, has the formula $\ce{CH2O}$. Acetic acid, the sour part of vinegar, also called ethanoic acid, is $\ce{C2H4O2}$. Glucose is $\ce{C6H12O6}$. All three have one oxygen and two hydrogens for every carbon, so an analysis gives the same percentages for all of them. To tell them apart you need to know how heavy a molecule is.

::: figure fig:mol-same-empirical-formula {fig=p1-02-same-empirical-formula width=1}
Three substances with one empirical formula, $\ce{CH2O}$. Their molecules have one, two and six of these units. Grey is carbon, red is oxygen, small and white is hydrogen.
:::

There are ways to measure a molar mass without a formula, and later chapters have some of them. Szent-Györgyi used three. Each gave about 178 g/mol, and he put the error of the last one at 2 percent [@szentgyorgyi1928]. Now ask his two candidates.

- $\ce{C3H4O3}$ weighs 88.06 g/mol, and $178/88.06 = 2.02$. Two units fit.
- $\ce{C5H7O5}$ weighs 147.11 g/mol. One unit is far too light, and two are far too heavy.

The molecule has two units of $\ce{C3H4O3}$. It is $\ce{C6H8O6}$, with $M = \qty{176.12}{g/mol}$. This is the [molecular formula]{.idx}, which counts the atoms in one real molecule and not only their ratio.

Today the crystals are called ascorbic acid [@nobel1937]. You know them as vitamin C. The white powder in a tablet from the pharmacy has the formula that you found here.

::: check chk:molar-mass-and-formula
1. Find the molar masses of $\ce{CO2}$ and of ethanol, $\ce{C2H6O}$.
2. \qty{0.250}{mol} of a white solid weighs 10.0 g. What is its molar mass?
3. Which has the larger share of hydrogen by mass, water or methane, $\ce{CH4}$? Compute both.
4. An analysis of a white powder gives 40.0 percent carbon, 6.7 percent hydrogen and 53.3 percent oxygen. A friend says: "It is glucose." What do you answer?
5. A red powder has 69.9 percent iron and 30.1 percent oxygen by mass. Find its empirical formula.
6. Szent-Györgyi could also go straight to the molecule. Take 178 g of his crystals from orange juice, one mole by his own measurement. How many moles of carbon, hydrogen and oxygen are in them?
:::
