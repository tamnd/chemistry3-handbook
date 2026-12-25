---
title: What the Packet Says
---

## Three masses and three factors {#sec:nut-three-factors}

Does every maker of biscuits have a bomb calorimeter in the cellar? No. The number on the packet is a sum, and you can do it yourself in half a minute. All you need stands on the same label: the grams of fat, of carbohydrate and of protein. Each of them has a factor.

$$ E = 37\,m_\text{fat} + 17\,m_\text{carbohydrate} + 17\,m_\text{protein} $$ {#eq:nut-label}

The masses are in grams, and $E$ comes out in kilojoules. These factors are in the rules for food labels of the European Union [@wikipediafoodenergy2026]. The same rules have more of them: 29 for alcohol, 13 for the acids of fruit, 10 for most sugar alcohols, which are sweeteners, and 8 for fibre. For most packets the first three do nearly the whole work.

The old unit is still there. A *kilocalorie* heats one kilogram of water by about one kelvin, and it is 4.184 kJ. On packets and in conversation people say "calorie" and mean the kilocalorie. So the factors 37 and 17 are the same as the round numbers 9 and 4 of older books.

::: example ex:nut-label (An invented biscuit)
The label of a biscuit says: fat 6.0 g, carbohydrate 20 g, protein 2.0 g. What energy must stand beside it?

$37 \times 6.0 + 17 \times 20 + 17 \times 2.0 = 222 + 340 + 34 = 596$ kJ, or $596/4.184 = 142$ kcal.

*Is it sensible?* The three masses together are 28 g. If all of it were carbohydrate, it would be 476 kJ, and if all were fat, 1036 kJ. Our number is between them and nearer to the first one, as it should be.
:::

::: figure fig:nut-read-a-label {fig=b2-01-read-a-label width=1}
A label of an invented biscuit. Three lines count, and the line with the sugar does not count again. It is a part of the line above it.
:::

One trap stands on each label. Below "carbohydrate" there is a line "of which sugars", and below "fat" a line "of which saturates" (@fig:nut-read-a-label). These are parts, and they are in the line above already. Whoever adds them counts them twice.

## Are the factors right? {#sec:nut-factors-right}

Now you can test the factors. Put them beside the heats from the bomb (@fig:nut-factors).

::: figure fig:nut-factors {fig=b2-01-three-factors width=1}
The three factors, and beside them what the bomb finds. For fat and for carbohydrate the two agree. For protein the factor is far below. Data: Wikipedia, "Food energy" and "Atwater system" [@wikipediafoodenergy2026; @wikipediaatwater2026], CC BY-SA 4.0. We took single values from the text and changed kilocalories into kilojoules.
:::

*Fat.* For the fat of cow milk 38.5 kJ/g is given, and for the palmitic acid of @ex:nut-per-gram we found 38.9. The factor is 37. It is a little lower, because a few percent of the fat in food is not taken up.

*Carbohydrate.* Starch gives 17.4 kJ/g, table sugar 16.5 and glucose 15.6. The factor is 17, one round number for a whole family. *Why does glucose give less than starch, if starch is only a chain of glucose?* Because a molecule of water has left at each joint of the chain. So a gram of starch has more of what can burn. When it is digested, the water comes back.

*Protein.* Here is a hole. In the bomb a gram gives 23 to 25 kJ. The factor is 17. A quarter of the heat is missing, or more! It cannot be lost, since the man in the box has shown us that his books are closed. So we have broken a condition of @law:nut-two-roads. Which one?

## What protein leaves behind {#sec:nut-protein-leaves}

Fat and sugar are made of carbon, hydrogen and oxygen. Protein has *nitrogen* as well. In the bomb most of this nitrogen ends as $\ce{N2}$. A human body cannot do this. It packs the nitrogen into a small molecule, urea, $\ce{CO(NH2)2}$, and gives it away dissolved in water. And urea is not the bottom of the hill. You can burn it, and it gives heat. The end is another end.

::: figure fig:nut-urea {fig=b2-01-protein-leaves-urea width=1}
Two molecules of alanine and six of oxygen become carbon dioxide, water and one molecule of urea. Count the atoms on both sides. The nitrogen has not been burned.
:::

::: example ex:nut-protein-leaves-something (One amino acid as a model for protein)
One mole of alanine gives 1621 kJ in the bomb [@nistalanine2026]. One mole of urea gives 635 kJ [@nisturea2026]. Two molecules of alanine leave one molecule of urea (@fig:nut-urea). How much does a gram of alanine give in the bomb, and how much in a body?

- In the bomb: $1621/89.09 = 18.2$ kJ/g.
- In the body, half a mole of urea goes out for each mole of alanine: $1621 - 635/2 = 1303.5$ kJ. For a gram this is $1303.5/89.09 = 14.6$ kJ/g.

So a fifth of the heat goes away with the urea.

*Is it sensible?* The mean of eight measurements for urea has an uncertainty of 8 kJ/mol. This changes the result by less than 0.1 kJ/g. So the gap of 3.6 kJ/g is real.
:::

What works for alanine works for protein. Atwater measured it. For each gram of nitrogen that leaves in this way, 33 kJ leave with it [@wikipediaatwater2026]. A protein has 16 percent of nitrogen, one gram in 6.25 g. So each gram of protein sends away $33/6.25 = 5.3$ kJ. From 23.0 kJ/g for the protein of milk, 17.7 are left. A part of the protein in food is not taken up at all, and the factor 17 is what one can expect.

The flame and the body have the same start here and not the same end. This is not a small print of the law. It *is* the law, and it has just found a molecule for us. In Chapter 11 you will see how the urea is made, and that even this costs something.

## What a label cannot say {#sec:nut-label-limits}

A label has limits, and they are of two kinds. The first one is rounding. "Fat 6 g" can be anything between 5.5 and 6.5 g. The factors are round, too, and they stand for whole families of substances. A good label and a good measurement may differ by some percent, and nobody has made a mistake.

The second one is what kind of number it is. It says how much heat belongs to the way from this food and oxygen to carbon dioxide, water and urea. It does not say if a food is good for anybody, and this book does not say it either. A wooden spoon would get a large number as well, because wood is mostly made of cousins of starch, and it burns well. A number of kilojoules is a number of physics.

::: check chk:nut-label
@fig:nut-check-label has the labels of three invented foods. One of the three energies is wrong.

1. Which one is it?
2. What should it be?
3. Which mistake could have led to the printed number?
:::

::: figure fig:nut-check-label {fig=b2-01-check-a-label width=0.95}
For @chk:nut-label. Three invented labels, each for 100 g.
:::
