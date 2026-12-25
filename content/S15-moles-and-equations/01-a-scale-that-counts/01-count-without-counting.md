---
title: Count without counting
---

Here is your guess again. Before we find the number, mark it on the line in @fig:gra-guess-line. Each step to the right makes the number ten times as large. Many guesses are wrong by one step or two, and this is no shame. Nobody has a feeling for such numbers.

::: figure fig:gra-guess-line {fig=s15-01-guess-line width=1}
A line for your guess. From one mark to the next the number is ten times as large.
:::

## Weigh a few, weigh all, divide {#sec:gra-three-steps}

One hundred grains have a mass of 2.0 g. The bag has 1000 g. How many heaps of 2.0 g are in the bag? There are $1000 / 2.0 = 500$ heaps, and each heap has 100 grains. So the bag has about 50,000 grains.

You have counted 50,000 things, and only 100 of them passed through your fingers. @fig:gra-three-steps shows the way in three steps.

::: figure fig:gra-three-steps {fig=s15-01-three-steps width=1}
Count a few, weigh them, weigh all. The last box is a division.
:::

There is a second way to say the same thing. First find the mass of one grain:
$$ \frac{\qty{2.0}{}\ \text{g}}{100} = \qty{0.020}{}\ \text{g}. $$
Then ask how often this mass fits into the bag: $1000 / 0.020 = 50{,}000$. Take the way that you like better. We use the second one from now on, because it fits into one short line.

::: law law:gra-count-by-weight (Count by weight) {evidence=lab:gra-two-thousand-coins lean="none: a division; that the things are alike is a matter of experience"}
The number of things is the mass of all of them, divided by the mass of one:
$$ N = \frac{m}{m_1}. $$ {#eq:gra-count-by-weight}
Here $N$ is the number of things, $m$ is the mass of all, and $m_1$ is the mass of one.
:::

In this volume $N$ always counts things: grains, coins, later molecules. (The volume *Atoms and the Periodic Table* used the same letter for the number of neutrons in one atom. That job is over.)

::: example ex:gra-bag-of-coins (A bag of coins)
A closed bag holds equal coins. The bag with the coins has 1519 g. An empty bag of the same kind has 15 g. One coin has 7.52 g. How many coins are in the bag?

*Guess.* A coin has a bit less than 8 g, and $1600 / 8 = 200$. So there are about 200.

*Solve.* First take away the bag: $1519 - 15 = 1504$ g. These are only coins. Then divide:
$$ N = \frac{1504\ \text{g}}{\qty{7.52}{}\ \text{g}} = 200. $$

*Look back.* The grams cancel, and a number without a unit is left. That is right for a count. If you forget to take away the bag, you get 202, and two coins too many.
:::

::: figure fig:gra-coins-in-a-bag {fig=s15-01-coins-in-a-bag width=0.95}
The bag of the example. Nobody opens it, and we still know what is inside.
:::

## Look at the step of your scale {#sec:gra-scale-step}

Why did we weigh 100 grains, and not one? Lay one grain on the scale of the opening picture, and see what happens.

::: example ex:gra-one-grain-on-a-scale (One grain on a scale: find the mistake)
A reader has a kitchen scale that shows whole grams only. She lays one grain of rice on it, and it shows 0 g. She writes: "One grain has no mass. So I need $1000 / 0$ grains for a bag, and the calculator says *error*. The rule is wrong."

*Where is the mistake?* The scale does not say that the grain has no mass. It says that the mass is less than about half a gram. The scale cannot see it, as you cannot see a grain of dust from a tower.

*Repair it.* Weigh so many grains that the step of the scale does not matter. With 1000 grains this scale shows 20 g. One grain then has $20 / 1000 = 0.020$ g. You never lay one grain on a scale to find the mass of one grain.
:::

With more grains on the scale the number gets better and better. @fig:gra-weigh-a-handful shows it for the scale of the opening picture, which has steps of 0.1 g.

::: figure fig:gra-weigh-a-handful {fig=s15-01-weigh-a-handful width=1 interactive=weigh-a-handful}
One, ten and one hundred grains on the same scale, and what each weighing says about the bag. On the web you put more grains on the scale, and the band gets narrow.
:::

With 100 grains the scale shows 2.0 g. The true mass can be anything from 1.95 g to 2.05 g, because the scale rounds. For the bag this means from 48,800 to 51,300 grains. So "about 50,000" is an honest answer, and "50,000 exactly" is not.

There is another reason to be careful. One kind of rice is not like another. In one study 1000 grains of eight kinds from a market in Kyrgyzstan had from 19.7 g to 27.2 g [@nadvornikova2018]. With the heaviest kind a bag of 1 kg has only 36,800 grains. So count and weigh the rice that is in *your* bag.

## One step further: when the things are not all alike {#sec:gra-spread}

No two grains of rice are alike. @fig:gra-not-all-the-same shows sixty of them. The lightest has 14 mg, and the heaviest has 26 mg. One milligram, 1 mg, is a thousandth of a gram.

::: figure fig:gra-not-all-the-same {fig=s15-01-not-all-the-same width=0.95}
The masses of sixty single grains, one dot for each. We made the numbers up with a computer, with a spread like the one that was measured for the sizes of grains [@nadvornikova2018]. The line is the mean, 20 mg.
:::

Suppose you weigh one grain on a fine scale, and by chance it has 16 mg. You then find 62,500 grains for the bag. That is far off. With many grains the light ones and the heavy ones nearly cancel. @fig:gra-spread-gets-small shows how fast this goes.

::: figure fig:gra-spread-gets-small {fig=s15-01-spread-gets-small width=1}
The mean mass of one grain, found from 1 grain, from 10 grains and from 100 grains. Each dot is one try, and each column has forty tries. The computer drew the grains.
:::

There is a rule in the picture. With 100 times as many grains the spread of the mean is about 10 times as small. The rule holds when each grain is picked blindly. If you pick only the nice long ones, a million grains will not help you.

::: check chk:count-without-counting
1. @fig:gra-check-nails shows a box of nails. How many nails are in it?
2. A bag has equal marbles with 480 g, without the bag. Four marbles have 24 g. How many marbles are in the bag?
3. Name two things that must be true before you may count by weight.
4. A letter scale shows 0 g for a feather. Can you find the mass of the feather with this scale? You have a whole pillow of them.
:::

::: figure fig:gra-check-nails {fig=s15-01-check-nails width=0.85}
For question 1. The empty box is on the scale first, then ten nails, and then the full box.
:::
