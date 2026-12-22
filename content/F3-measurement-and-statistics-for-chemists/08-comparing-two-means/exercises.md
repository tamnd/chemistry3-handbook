---
title: Problems
---

The stars count the steps, as in the other chapters. For $P$ use the table of @sec:two-groups, or a spreadsheet if you have one. Before you compute, look at the dots or at the numbers and say what you expect. All numbers without a source are made up.

## First steps

::: exercise exr:two-titres {level=1 kind=computation}
Two people titrate the same vinegar, four times each. The first gets a mean of 24.36 mL with $s = 0.05$ mL, and the second 24.47 mL with $s = 0.06$ mL. Find the gap, its uncertainty, $t$ and $\nu$. What does the table say about $P$, and what is the range with 95 percent?
:::

::: exercise exr:two-read-ranges {level=1 kind=context views=true}
Four pairs of wells were compared for nitrate. In @fig:two-problem-read-ranges a gap in the grey zone does not matter to anybody. Which range belongs to which sentence?

- *First.* There is a gap, and it matters.
- *Second.* There is a gap, and it is too small to matter.
- *Third.* For all practical purposes the two wells are equal.
- *Fourth.* We cannot say anything yet.

In which of the four is $P$ below 0.05?
:::

::: figure fig:two-problem-read-ranges {fig=f3-08-problem-read-ranges width=0.8}
For @exr:two-read-ranges. Four gaps with their ranges for 95 percent.
:::

::: exercise exr:two-crowds {level=1 kind=context views=true}
@fig:two-problem-crowds has four pairs of groups. One has $t = 0.5$ and one has $t = 8.1$. The other two have the same $t$. Which are they, and how can two pictures that look so different give the same $t$?
:::

::: figure fig:two-problem-crowds {fig=f3-08-problem-crowds width=1}
For @exr:two-crowds. Four times two groups of five readings. The short lines are the means.
:::

::: exercise exr:two-pair-or-not {level=1 kind=context}
Pairs or groups? Give the largest number of degrees of freedom for each plan.

1. Twelve apples are cut in two. One half of each is dipped in lemon juice, and after an hour somebody measures how brown the halves are.
2. Six tablets of one brand and eight of another dissolve in water, and a clock runs.
3. Seven batches of steel go to two laboratories. Each laboratory analyses all seven.
4. Ten flasks react with a catalyst and ten without. A colleague sorts both lists by size and subtracts them line by line.
:::

::: exercise exr:two-five-readings {level=1 kind=computation}
Two samples from a river above a farm have 3 and 5 mg/L of nitrate. Three samples from below it have 4, 7 and 8 mg/L (@fig:two-problem-five-readings). Find the gap for each way to deal the five numbers into a group of two and a group of three. What is $P$? Could any result of such a small study have a $P$ below 0.05?
:::

::: figure fig:two-problem-five-readings {fig=f3-08-problem-five-readings width=0.8}
For @exr:two-five-readings. Two samples from above the farm and three from below.
:::

## Two ideas at once

::: exercise exr:two-gas-from-gas {level=2 kind=data}
Rayleigh's compounds did not all give the same mass. The first four numbers in the upper row of the table at the start of the chapter are nitrogen from nitric oxide. The last two are from ammonium nitrite. Compare the two sources. Is one gas heavier than the other? What should Rayleigh do to find out?
:::

::: exercise exr:two-two-verdicts {level=2 kind=data}
Test each drug of @sec:pairs against zero, with its own ten numbers. You will find that one has a small $P$ and the other has not. A friend says: "So the drugs are different." The result is true. Is the reason good?
:::

::: exercise exr:two-iron-methods {level=2 kind=computation}
Five samples of river water were each split, and the iron was measured by two methods, in mg/L (@fig:two-problem-iron-methods).

| Sample | 1 | 2 | 3 | 4 | 5 |
| ------------------ | ------ | ------ | ------ | ------ | ------ |
| Old method | 2.1 | 3.8 | 5.2 | 6.9 | 8.4 |
| New method | 2.4 | 4.0 | 5.6 | 7.1 | 8.8 |

Test the gap as pairs. Then forget the samples and test it as two groups. Explain why the two $t$ are so different, with the words of @der:two-pairs.
:::

::: figure fig:two-problem-iron-methods {fig=f3-08-problem-iron-methods width=0.8}
For @exr:two-iron-methods. The iron in five samples by two methods.
:::

::: exercise exr:two-little-argon {level=2 kind=estimation}
Suppose that somebody lets 1 percent of argon into the nitrogen that Rayleigh made from compounds. By how many milligrams does the globe get heavier? And with 0.01 percent? His better series scatters by 0.14 mg. How many fillings of each kind would show the smaller share?
:::

::: exercise exr:two-highly-significant {level=2 kind=context}
"The pH of the river is higher below the town than above it. The gap of 0.02 is highly significant ($P < 0.001$, 3000 readings at each place)." What did the test show? Which number is missing, and which two questions do you ask before you blame the town?
:::

::: exercise exr:two-tea-bags {level=2 kind=estimation}
A machine fills tea bags with 2.00 g each, and single bags scatter by 0.08 g. The factory has to notice it when the machine gives 2 percent too little. How many bags must it weigh? And how many bags of each machine, if a gap of this size between two machines has to show? Why is the second number so much larger?
:::

::: exercise exr:two-four-metals {level=2 kind=computation}
A new kind of bottle is tested against glass. After a month the water in both is analysed for four metals, and each metal gets its own test with the limit 0.05. The bottles are in truth the same. How likely is at least one false alarm? What is it if five kinds of bottles are compared with each other for one metal, each kind with each other kind? Take the tests as separate, and give a safe limit for the four metals.
:::

::: exercise exr:two-price-of-a-pair {level=2 kind=derivation}
Suppose that the partners in a pair share nothing: $s_p = 0$. Show that $N$ pairs and two groups of $N$ then give the same $u$. What do the pairs cost in that case? Compute how much longer the range gets for $N = 5$ and for $N = 20$, with $t_{95} = 2.78$ and 2.31 for the first and 2.09 and 2.02 for the second. What do you do when you are not sure if the partners share something?
:::

## An evening's work

::: exercise exr:two-milk-thirds {level=3 kind=data}
Go back to the milk in @ex:two-milk. The 45 differences (first method minus Gerber), sorted by the fat in the milk, are here in three parts of 15, in g per 100 mL [@possolo2015, Exhibit 45].

| Part | mean fat | mean difference | $s$ of the differences |
| ------------------ | ------------ | ------------------ | ------------------------ |
| the leanest 15 | 1.48 | $+0.029$ | 0.058 |
| the middle 15 | 2.66 | $+0.011$ | 0.096 |
| the richest 15 | 4.27 | $-0.041$ | 0.092 |

Test each part against zero. Then test the first part against the last. What do you make of the four values of $P$? A colleague says: "You looked at the picture first and chose the test afterwards." Does this matter, and what is the clean way out?
:::

::: exercise exr:two-two-studies {level=3 kind=context}
Two groups of chemists test the same additive. The first reports that it raises the yield by $2.0 \pm 0.9$ percent. The second finds $1.6 \pm 1.0$ percent and writes: "We could not confirm the effect" (@fig:two-problem-two-studies). A newspaper says that the studies contradict each other. Do they? Test it, and find what both say together. (The numbers after $\pm$ are standard uncertainties from many readings, so you may use the bell.)
:::

::: figure fig:two-problem-two-studies {fig=f3-08-problem-two-studies width=0.8}
For @exr:two-two-studies. The two gains with their ranges for 95 percent.
:::

::: exercise exr:two-smallest-p {level=3 kind=derivation}
You compare two groups of $N$ readings by dealing the labels. Show that the smallest $P$ that can ever come out is $2 \cdot N!\,N!/(2N)!$. From which $N$ on can it be below 0.05? And for pairs, where only the signs can change? What do you say to a friend who has three readings in each group and does not trust Student's curve?
:::

::: exercise exr:two-push-of-the-air {level=3 kind=estimation}
Rayleigh weighed his globe in the air of the room, and the air pushes a body up by the mass of air in its place. Find the volume of the globe from the 2.30 g of nitrogen at 0 °C and 1 atm. (One mole takes 22.4 L there.) How large is the push, and how many times the gap of 10.6 mg is it? By how much does it change when the barometer goes from 1013 to 1003 hPa? Why did the gap not drown in it? Think of a second globe.
:::

::: exercise exr:two-hundred-dollars {level=3 kind=context}
The label of a coffee without caffeine promises that at most 0.1 percent of the dry mass is caffeine. You want to test it, and you have 100 dollars. A packet costs 5 dollars and an analysis 4. Packets differ by $s = 0.010$ percent, and an analysis scatters by 0.010 percent too. Compare three plans: one, two or three analyses of each packet, and as many packets as the money allows. Which plan gives the shortest range? One plan has 14 analyses. Why may you not say $N = 14$?
:::
