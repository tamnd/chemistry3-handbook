---
title: Poisons of a Mould
---

In 1960 turkeys died in great numbers on farms in England, and nobody knew the illness. People called it *Turkey X disease*. The search ended in the feed, and there it ended at a mould [@wikipediaaflatoxin2026]. No factory had made a mistake with a substance from a bottle. The poison had grown.

## Five rings in a row {#sec:enm-five-rings}

::: figure fig:enm-aflatoxin {fig=e3-13-aflatoxin-molecule width=1}
Aflatoxin B1, $\ce{C17H12O6}$. Five rings hang together. The double bond on the right end is the place where the liver makes the molecule dangerous: afterwards it can bind to DNA.
:::

*Aflatoxins* are a family of such molecules, made by a few kinds of mould. They are found on maize, peanuts, rice, tree nuts and spices [@wikipediaaflatoxin2026]. They damage the genes of a cell, and they can cause cancer of the liver [@efsaaflatoxins2026]. So there is no flat piece in the curve on which one could build an acceptable daily intake (@sec:enm-no-flat-piece).

The trouble with this poison is that you cannot help yourself. You do not see it, and no test at home shows it. What you *can* see is mould, and a mouldy nut or a mouldy piece of bread belongs in the bin. But a clean look proves nothing. This is work for farms, mills and laboratories.

So the law sets highest amounts, and they are small.

| Food, European Union | Aflatoxin B1, µg/kg | Sum of B1, B2, G1 and G2, µg/kg |
| ---------------------------------- | --------- | --------- |
| cereals and foods from them | 2 | 4 |
| maize and rice that will still be sorted | 5 | 10 |
| peanuts for the shop | 2 | 4 |
| almonds and pistachios for the shop | 8 | 10 |
| foods for babies and small children | 0.10 | no value |

The numbers are from the text of April 2023 [@euregulation915]. Other countries have other ones, mostly between 4 and 20 µg/kg for the sum. Look at the second line. Maize that will be sorted may hold more, for sorting takes bad grains out. This is a hint at what is coming.

::: example ex:enm-aflatoxin (A small limit is not a small number)
**How many molecules does the limit allow?** *The sum may be 4 µg in a kilogram. Take all of it as aflatoxin B1, with a molar mass of 312 g/mol. How many molecules are in one gram of flour?*

*Solution.* One gram holds a thousandth of 4 µg, so $4 \times 10^{-9}$ g. This is
$$ \frac{\qty{4e-9}{g}}{\qty{312}{g/mol}} = \qty{1.28e-11}{mol}, \qquad \qty{1.28}{} \times 10^{-11} \times \qty{6.02}{} \times 10^{23} = \qty{7.7}{} \times 10^{12} \ \text{molecules}. $$

*Check.* Take the flour as starch. One gram has about $8 \times 10^{22}$ atoms. A molecule of the poison has 35 atoms, so all of them together have $2.7 \times 10^{14}$. The ratio is about 3.4 in a billion, near the 4 in a billion that 4 µg in a kilogram are. *What this means:* "not one molecule" cannot be the rule. Nobody could ever show that it is kept. A limit has to say *how much*, and a laboratory has to be able to see it.
:::

## One bad grain {#sec:enm-one-bad-grain}

Now to the part that makes this poison so awkward. Citric acid in a drink is everywhere the same. Take a drop from the top or from the bottom, and it is the same drop. A mould does not work in this way. It sits on this grain and not on that one.

::: figure fig:enm-bad-grain {fig=e3-13-one-bad-grain width=1}
Ten thousand grains, drawn as points. One of them holds all of the poison. Can you find it? And would you find it with one handful?
:::

If all the poison of a sack is in one grain of ten thousand, this grain holds ten thousand times as much as the mean. The number on the paper of the laboratory is a mean. The sack itself is something else: nearly everywhere nothing, and in one place a lot.

How does a real field look? In 2024 a group tested maize from farmers in the province of Nampula in Mozambique. In the district of Mecuburi 3 of 7 samples were above 15 µg/kg, and the highest one had more than 4,000 µg/kg. In the district of Malema, in the same province and the same year, not one of 10 samples had anything that the machine could see [@nampulamaize2026]. More than half of all samples were below the limit of the method. So the *median* said "nothing here", while some farms had a serious problem. Seven and ten samples are few, so the numbers show that the poison is uneven. They do not show how bad a district is.

::: figure fig:enm-ten-samples {fig=e3-13-ten-samples width=1}
Ten samples from one sack, invented. One grain in a hundred is bad, and the mean of the whole sack is 20 µg/kg. Each sample has 20 grains. The dashed line is the mean of the sack, and the dotted one is the limit of 4 µg/kg.
:::

::: example ex:enm-miss (The chance to find nothing)
**How often does a small sample say "clean"?** *One grain in a hundred is bad. You take 20 grains by chance. How likely is it that no bad one is among them? And with 200 grains?*

*Solution.* Each grain is good with the chance 0.99. For 20 good ones in a row the chance is $0.99^{20} = 0.82$. For 200 it is $0.99^{200} = 0.13$.

*Check.* In 20 grains one expects 0.2 bad ones, and in 200 grains two. The number that one expects, $m$, gives nearly the same answer by itself: $e^{-m}$ is 0.82 for $m = 0.2$ and 0.14 for $m = 2$. *What this means:* the small sample calls this sack clean four times out of five, although its mean is five times the limit. And in the one case when it finds something, it shows 100 µg/kg or more. So it is wrong each time, and it is *never* right.
:::

::: check chk:enm-one-handful
1. In @fig:enm-ten-samples, how many of the ten samples give a value close to the truth?
2. A trader sends you a paper: "Tested. No aflatoxin found." Which two questions do you ask before you buy the ship?
3. Which of the two helps more, a better machine or a larger sample?
:::

So the art is in the sampling, and the machine comes second. A sample for this poison is taken at many places of the lot, it is large, and *all* of it is ground and mixed before a spoon of it goes into the machine [@kibugu2021]. Grinding is the trick. It turns one bad grain into dust that is in each spoon. The law of the European Union has a text of its own only about how such samples are taken [@efsaaflatoxins2026]. You met the same thought in the field in @sec:trc-one-gram. In @lab:enm-one-bad-grain you can try it with paper and a pencil.
