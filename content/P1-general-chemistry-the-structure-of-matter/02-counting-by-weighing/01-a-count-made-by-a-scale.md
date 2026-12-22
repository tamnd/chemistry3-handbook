---
title: A count made by a scale
---

What did you do with the bag? Most people find the mass of one coin first. Twenty coins weigh 150.6 g, so one coin weighs $150.6/20 = 7.53$ g. Then they ask how often 7.53 g goes into 1879.9 g.

::: example ex:mol-bag (How many coins are in the bag?)
Twenty coins weigh $m_1 = \qty{150.6}{g}$, and the bag weighs $m = \qty{1879.9}{g}$. The number of coins in the bag is
$$ N = \frac{m}{m_1/20} = \qty{249.7}{}. $$
There are no parts of coins in a bag. The nearest whole number is 250.
:::

It is 250. These are real coins. In Belgium, two assistants weighed 2000 new coins of one euro, one at a time, to a thousandth of a gram [@shkedy2006]. The coins came from the national bank in packages of 250, and our bag is the first package. The 20 coins in your pocket are the first 20 of the second package. The table has the mass of the first coins of the bag, added up. By chance its first 20 also weigh 150.6 g.

| Coins | 1 | 2 | 5 | 10 | 20 | 50 | 100 | 200 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Mass, g | 7.5 | 15.0 | 37.6 | 75.2 | 150.6 | 375.9 | 752.2 | 1504.1 |

Twice the coins, twice the mass. In @fig:mol-coins-on-a-line the points lie on a straight line through zero. The line works in both directions. From a number you read a mass, and from a mass you read a number.

::: figure fig:mol-coins-on-a-line {fig=p1-02-coins-on-a-line width=0.8}
The mass $m$ of the first $N$ coins of the bag, measured [@shkedy2006]. The line has the slope 7.53 g for each coin, from the 20 coins in your pocket. Follow the dashed line from the mass of the bag to the number.
:::

## When the count is wrong by one

The official mass of the coin is 7.5 g. Why weigh 20 coins, when the bank has printed the number? Try it: $1879.9/7.5 = 250.7$, and the nearest whole number is 251. The official number gives a wrong count.

The reason is small, and it grows. The 2000 coins have a mean mass of 7.521 g, about 0.3 percent more than the official one. For ten coins this makes 0.2 g, and nobody notices. For 250 coins it makes 5 g. That is more than half a coin, so the count jumps to the next number. If you add the coins of the bag one by one, the count from 7.5 g first goes wrong at 182 coins. In @fig:mol-count-goes-wrong the error leaves the band of half a coin there. The mean of your own 20 coins stays inside it for the whole bag.

::: figure fig:mol-count-goes-wrong {fig=p1-02-count-goes-wrong width=0.8}
The computed number of coins less the true number, for the first $N$ coins of the bag. In the pale band, half a coin up and down, the nearest whole number is the right one. Calculated from the measured masses [@shkedy2006].
:::

There is a second thing. The coins are not equal. The mass differs from coin to coin by a few hundredths of a gram, as @fig:mol-coin-spread shows.

::: figure fig:mol-coin-spread {fig=p1-02-coin-spread width=0.8}
How many of the 2000 coins have which mass, in steps of 0.02 g [@shkedy2006]. $N$ is the number of coins in a step. Two coins, of 7.201 g and 7.752 g, lie outside the picture. The mean is 0.021 g above the official mass.
:::

Does this spoil the count? Less than you might fear. In a large heap some coins are a little heavy and others a little light, and most of the differences cancel. What does not cancel is an error in the *mean* mass. So a count by weighing asks for two things:

- the things are of one kind, so that a mean mass means something;
- you know this mean mass well enough for the number that you want to count.

The second point has a rule of thumb. To count $N$ coins without a mistake, the mean must be right to about half of one part in $N$. For 250 coins, half a part in 250 is 0.2 percent. The official mass misses by 0.3 percent.

## Two heaps with the same number

Here is a stranger question. Can you make two heaps with the *same* number of coins and never learn the number?

Take coins of one euro and coins of two euro. Officially one weighs 7.5 g and the other 8.5 g. One against one, the masses have the ratio $8.5/7.5 = 1.133$. Six against six, they are 51.0 g and 45.0 g, and the ratio is 1.133 again. In @fig:mol-two-kinds-of-coins it stays the same with 24 against 24. The number of coins cancels.

::: figure fig:mol-two-kinds-of-coins {fig=p1-02-two-kinds-of-coins width=1}
The same number of coins on both scales of a column. The masses grow, and their ratio stays 1.133. Calculated from the official masses, 7.5 g and 8.5 g.
:::

Now read the picture from the scales to the coins. Somebody gives you two heaps, one of each kind, and the second is 1.133 times as heavy as the first. Then both heaps have the same number of coins. You know this without a count, and without the mass of a single coin. The ratio of two masses is enough.

## From coins to atoms

This is what a chemist needs. No kitchen scale and no bank scale can feel a single atom. But the *ratio* of the masses of two atoms has been known for a long time. A carbon atom is 11.92 times as heavy as a hydrogen atom. In the table of atomic masses the numbers are 12.011 u and 1.008 u. The unit u is made for single atoms, and you need not know yet how many grams it is.

Take 1.008 g of hydrogen and 12.011 g of carbon. The two masses have the ratio 11.92, so the two heaps have the same number of atoms. How many? We do not know yet. But we know that it is the same number, as in @fig:mol-same-number-of-atoms.

::: figure fig:mol-same-number-of-atoms {fig=p1-02-same-number-of-atoms width=1}
Equal numbers of hydrogen and carbon atoms. In each column carbon has 11.92 times the mass of hydrogen. The masses are in u, the unit for single atoms. The sizes of the circles are not to scale, and hydrogen gas is made of pairs of atoms, which the picture leaves out.
:::

Go on in the same way. Take 15.999 g of oxygen or 55.845 g of iron: the number of the table, read in grams. Each of these heaps has the same number of atoms as the 12.011 g of carbon. So the table of atomic masses is a list of heaps with one count. This count has a name, and the next section gives it.

::: pitfall pit:mol-equal-masses (Equal masses are not equal numbers)
Ten grams of hydrogen and ten grams of carbon look like a fair pair. They are not. The hydrogen has almost 12 times as many atoms, because each of them is almost 12 times lighter. A kilogram of coins of one euro also has more coins than a kilogram of coins of two euro. A reaction joins atoms by number, so a chemist has to turn masses into numbers first.
:::

Are atoms better coins than coins? In one way, yes: two atoms of the same kind, with the same particles inside, have the same mass, and none of them is worn or dirty. In another way they are like the coins of Belgium. Most elements are a mixture of a few kinds of atoms with different masses, and the table gives the mean. A crumb that you can see has so many atoms that the mean is all you need. Chapter 4 of this volume weighs the kinds one by one.

::: check chk:a-count-made-by-a-scale
1. Fifty equal screws weigh 210 g. A closed box of them weighs 1.47 kg without the box. How many screws are in it?
2. You know the mean mass of a coin to 1 percent. Up to about how many coins can you count without a mistake?
3. One heap has 4.032 g of hydrogen and another has 48.044 g of carbon. Which one has more atoms?
4. A friend says: "Ten grams of iron and ten grams of carbon have the same number of atoms, because the mass is the same." What do you answer? Which heap has more atoms?
:::
