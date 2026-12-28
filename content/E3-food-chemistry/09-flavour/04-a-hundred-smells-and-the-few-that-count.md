---
title: A Hundred Smells and the Few That Count
---

A laboratory in Beijing took ground coffee apart. The machine found 132 volatile substances in four coffees, and it said how much there was of each [@chen2025coffee]. The substance with the largest amount in the first coffee was furfuryl alcohol, 59 µg in each gram. Then the panel got a coffee in which this substance was left out, and nobody could tell it from the full one. How can the biggest one not matter?

## The least that people notice {#sec:nos-threshold}

Every odorant has an amount below which people do not notice it. This amount is measured with people. They get a row of samples, from thin to strong, and next to each sample there are others with nothing in it. The amount at which half of the people find the right one is the threshold.

::: definition def:nos-odour-threshold (Odour threshold) {lean="none: a definition of a measured quantity"}
The **odour threshold** $c_\mathrm{T}$ of a substance is the lowest concentration, in a named medium, at which half of a panel can tell a sample with the substance from one without it.
:::

The *named medium* matters. A threshold in water is not a threshold in air or in oil. @fig:nos-scale has six thresholds in water, and one line for sugar on the tongue. From the top to the bottom there are eight powers of ten and more.

::: figure fig:nos-scale {fig=e3-09-scale-of-thresholds width=1}
How little is enough: published thresholds in water, on a scale of powers of ten. The one for sucrose is a threshold of taste. The others are of smell. From the sources [@chen2025coffee; @wikipediageosmin2026; @wikipediataste2026].
:::

::: example ex:nos-threshold (Still ten billion molecules)
*A substance with a molar mass of 150 g/mol has a threshold of 3 ng/kg in water. How many molecules are in one millilitre at the threshold?*

One millilitre is about 1 g, so it holds $\qty{3e-12}{g}$. This is $3\times10^{-12}/150 = \qty{2.0e-14}{mol}$. Times $6.022\times10^{23}$ this gives

$$ \qty{1.2}{} \times 10^{10} \text{ molecules.} $$

*Check.* Twelve billion is a lot, although 3 ng in a kilogram is three parts in a million million. A tiny mass is still many molecules. And only a small part of them ever leaves the water and gets to the patch in the nose.
:::

Now a warning. Two thresholds of one substance can differ by far more than you would accept for a boiling point. One list stands in a coffee paper and another one in a paper on peanut oil. Both are for water, and both papers name the same handbook. For 2,3,5-trimethylpyrazine, a smell of roasted nuts, one says 0.022 mg/kg and the other one 1.5 mg/L [@chen2025coffee; @sun2024peanut]. This is a factor of 68. A review on tea looked at the published thresholds of 560 substances. For 203 of them the highest was more than ten times the lowest, and for linalool the two were apart by a factor of 260,000 [@xie2026tea].

Why? Because this number is not a property of the molecule only. It depends on the people, their age, their training and their genes. It depends on the question: "Do you notice something?" gives a lower number than "What is it?". It depends on the medium and on how the sample was offered. This is why a group in Munich measured the thresholds of 84 food odorants again with one method [@czerny2008]. When you compare thresholds, take them from one list, and even then trust only a big difference.

## An order for the odorants {#sec:nos-order}

A substance matters for the smell when there is much more of it than people need to notice it. This is a ratio, and it has a name.

::: definition def:nos-odour-activity-value (Odour activity value) {lean="none: a definition"}
The **odour activity value** of a substance in a food is its concentration divided by its odour threshold in the same medium,

$$ \text{odour activity value} = \frac{c}{c_\mathrm{T}} . $$ {#eq:nos-oav}
:::

A value below 1 means that people should not notice this substance if it were the only one. A value above 1 means that they should. With it we can put the volatile substances of a food in an order. Remember what it is: a rule for ordering. It is no measure of strength.

::: example ex:nos-order (Four substances of one coffee)
*In one gram of a ground coffee there are 59 µg of furfuryl alcohol, 50 µg of γ-butyrolactone, 4.3 µg of furfural and 1.8 µg of furaneol. Their thresholds in water are 1.9, 16, 0.28 and 0.010 mg/kg [@chen2025coffee]. Put the four in the order of their odour activity values.*

One µg in a gram is the same as 1 mg in a kilogram, so we can divide at once.

| Substance | Amount in mg/kg | Threshold in mg/kg | Odour activity value |
| ------------ | ------------ | ------------ | ------------ |
| furaneol | 1.8 | 0.010 | 180 |
| furfuryl alcohol | 59 | 1.9 | 31 |
| furfural | 4.3 | 0.28 | 15 |
| γ-butyrolactone | 50 | 16 | 3.1 |

The least abundant of the four leads the list. Furaneol smells of caramel, and people notice it at a two-hundredth of what they need of furfuryl alcohol.

*Check.* Look at the units before you believe the numbers. The amounts are for dry *powder*, and the thresholds are for *water*. The two do not belong to the same medium, and @eq:nos-oav asks for it. In the cup the powder meets many times its weight of water, and not everything goes over. Of the substances that like water 75 to 100 % go into the cup, of those that do not only 10 to 25 % [@semmelroch1996]. So all four values are too high for the drink. The big step between first and last stays. The small step between 31 and 15 may not.
:::

::: figure fig:nos-amount {fig=e3-09-amount-is-not-smell width=1}
Six substances of the same coffee twice. Left, the amounts. Right, the odour activity values. The order is nearly turned round. Amounts and thresholds from one paper [@chen2025coffee], the values computed by us from the unrounded amounts, powder against water as there. So furaneol has 176 here and 180 in the example.
:::

## Thirty that carry the smell {#sec:nos-key-odorants}

Now the bet from the start of the chapter. In 1999 Czerny, Mayer and Grosch mixed 27 odorants in oil and water, in the amounts that they had measured in a roasted coffee. The mixture came close to the real one [@czerny1999]. Not 5, and not all. About thirty.

::: figure fig:nos-key {fig=e3-09-key-odorants width=1}
From all volatile substances of foods to the ones that carry a smell, in three steps. The numbers are from a review of 2014 and from the coffee paper of 1999 [@dunkel2014; @czerny1999].
:::

This is no special trick of coffee. A review of many foods counts about 10,000 volatile substances, and about 230 of them are the ones that matter. A single food needs between 3 and 40 [@dunkel2014]. So the smells of the kitchen are written with an alphabet of 230 letters, and each food uses a few of them. It is not the letters that make a strawberry a strawberry, it is the mixture.

How does one know that a substance matters? The honest way is to leave it out. The mixture is made twice, once with all substances and once with one of them missing. A person gets three cups, two equal and one different, and has to find the odd one. This is the *triangle test*, and you will count the answers of one in the lab of this chapter.

In the coffee from Beijing this test gave two surprises. Furfuryl alcohol has an odour activity value of 31, and nobody missed it. Hydroxyacetone has only 1.7, and people did miss it [@chen2025coffee]. So the order by @eq:nos-oav is a good first guess, and then the people decide. Two reasons are easy to name. In a mixture odorants cover each other or help each other, and the ratio knows nothing of the others. And the strength of a smell does not grow in step with the amount.

The second reason has a number. For the smell of heptane the strength grows with the amount to the power 0.6 [@wikipediastevens2026]. Ten times as much smells $10^{0.6} = 4$ times as strong, not ten times. The power is different for each substance. So an odour activity value of 100 is not "twice as strong" as one of 50.

## Same atoms, other smell {#sec:nos-mirror}

There is one pair of molecules in which everything is equal that we have used so far. The two have the same formula, the same vapour pressure and the same $K_\mathrm{aw}$. One is found in spearmint and smells of it. The other one is found in caraway and smells of that. They are the two hands of carvone (@fig:nos-twins), and the difference has been checked with care, also by turning one into the other [@friedman1971].

::: figure fig:nos-twins {fig=e3-09-mirror-twins-smell width=1 interactive=mirror-twins-smell}
The two carvones with a mirror between them. Left the hand of spearmint, right the hand of caraway. On the screen each of them can be turned in front of a model of a pocket with four marks. One hand reaches all four, the other one never does.
:::

How can the nose know? Because its receptors are proteins, and a protein is a hand too. The left hand does not fit into the right glove, and one of the two carvones does not fit well into a pocket that takes the other one. One human receptor for carvone has been studied with a computed model of its pocket and with receptors that were changed at single places. It answers to one hand much better than to the other [@geithe2017].

This shows something about smell that no graph of vapour pressures can show. A smell is not a property of the molecule. It is a meeting of the molecule and a receptor. It is also no law that two hands always smell different. In one test twenty people got ten such pairs. As a group they could tell only three pairs apart, and carvone was one of them [@laska1999]. And sometimes only the threshold differs. Geosmin, the smell of wet soil and of beetroot, has one hand that people notice from 9.5 ng/L on, and for the other one they need 78 ng/L [@wikipediageosmin2026].

::: figure fig:nos-check-four {fig=e3-09-check-order-four width=1}
Four invented substances with their amounts and thresholds, for the check questions.
:::

::: check chk:nos-order
1. Compute the odour activity values of the four invented substances in @fig:nos-check-four and put them in order.
2. One of the four has a value of 0.5. May it be left out of the mixture without a test?
3. A maker doubles the amount of the leading substance. Does its smell get twice as strong?
4. The two carvones have the same vapour pressure. Which other property of them must be different in the nose?
:::

**If it were not there.** Without thresholds that differ so much, the substance with the largest amount would always win. Trimethylpyrazine is in the coffee and also in the peanut oil of this section. Foods that share their big substances would smell far more alike.
