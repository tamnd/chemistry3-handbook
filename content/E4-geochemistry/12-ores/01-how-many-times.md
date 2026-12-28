---
title: How Many Times?
---

An ore looks like a treasure, and a treasure asks: how much? Here a better question is: *how many times more than elsewhere?* You need only one division for it. A second one tells you how much rock was searched, and this is the number that surprises most people.

## Take, wander, drop {#sec:vei-take-wander-drop}

Think of a wide field after harvest, with one grain of corn on each square metre. Nobody would bend down for that. Then the mice come. They pick up grains all over the field and carry them to one hole. Next spring there is a green tuft at this place, with a thousand stalks. Did the ground make more corn there? No. The field has as many grains as before. They have only moved.

An ore is such a mouse hole. @fig:vei-take has the three steps.

::: figure fig:vei-take {fig=e4-12-take-wander-drop width=1 interactive=take-wander-drop}
Take, wander, drop. A carrier passes through much rock with little metal, takes it up and lets it go in one place. Count the dots: there are 48 in each picture. On the web you go from step to step.
:::

Now look at the last picture and take away one of the steps. If nothing takes up the metal, it stays spread. If nothing carries it, it stays where it was let go. And if nothing makes it fall, it goes on, thinner and thinner, to the sea. *An ore needs all three.* Most of the hot water and most of the rain on Earth has carried metals and made no ore at all, because the third step was missing or came too slowly.

## One division {#sec:vei-one-division}

The share of a metal in an ore is called its *grade*. Miners give it in percent, and for gold in grams per tonne. One gram per tonne is one part per million, 1 ppm. Divide the grade by the share in the average crust:

$$ \text{times the crust} = \frac{w_\text{ore}}{w_\text{crust}} . $$ {#eq:vei-times}

It has no unit. Watch out for one thing. In Chapter 2 we divided by aluminium as well (@eq:gds-factor), for there we asked what a rock had kept from the beginning. Here we ask how much rock a carrier has searched, and the crust itself is the field. So one division is enough.

::: example ex:vei-a-ring (A ring)
*How much rock holds the gold of a ring of 4 g?*

The crust has 0.004 ppm of gold [@parker1967], and this is 0.004 g in a tonne:

$$ \frac{\qty{4}{g}}{\qty{0.004}{g/t}} = \qty{1000}{t} . $$

A lorry takes 25 t, so you need forty. The typical ore from the veins of the Sado type, named after an island in Japan, has 6.9 g in a tonne [@cox1986]:

$$ \frac{\qty{4}{g}}{\qty{6.9}{g/t}} = \qty{0.58}{t} . $$

*What does this mean?* The ore is $6.9/0.004 = 1700$ times richer than the crust.

*Test it.* 0.58 t of quartz with 2.65 g/cm³ are 0.22 m³, a cube with edges of 60 cm. Forty lorries against one garden table: 1000 t divided by 1700 is 0.58 t again.
:::

"Typical" needs a word. In 1986 geologists of the U.S. Geological Survey collected what was known about thousands of deposits, sorted them into types, and gave for each type the grade in the middle: half of the deposits are richer, half are poorer [@cox1986]. We use these middles.

## From 9 to 44,000 {#sec:vei-nine-ores}

::: example ex:vei-nine-ores (Nine ores)
*How many times the crust are nine types of ore?*

| Type of ore | Metal | Grade | In the crust | Times |
| :--- | :--- | ---: | ---: | ---: |
| banded iron | iron | 50.8 % | 5.63 % | 9 |
| veins around an old magma | copper | 0.44 % | 55 ppm | 80 |
| black ore of the sea floor | zinc | 2.8 % | 70 ppm | 400 |
| fine gold in limestone | gold | 2.6 g/t | 0.004 ppm | 650 |
| lead between grains of sand | lead | 2.15 % | 12.5 ppm | 1700 |
| veins of the Sado type | gold | 6.9 g/t | 0.004 ppm | 1700 |
| changed limestone at a granite | tungsten | 0.52 % | 1.5 ppm | 3500 |
| tin veins | tin | 1.27 % | 2 ppm | 6400 |
| hot springs | mercury | 0.35 % | 0.08 ppm | 44,000 |

: Typical grades from [@cox1986], for copper from [@john2010], and the crust from [@parker1967]. The iron grade is a mean, the others are middles. The factors have two digits.

*Tin, as a sample.* 1.27 percent are 12,700 ppm, and $12700/2 = 6350$.

*Test it.* The numbers for the crust are uncertain. For tin the authors in one and the same table give between 2 and 40 ppm [@parker1967]. With 40 the factor would be only 320. So never trust more than the first digit, and for tin not even that.
:::

::: figure fig:vei-times {fig=e4-12-times-the-crust width=1}
Nine ores of eight metals on a scale in powers of ten. Each step to the right is ten times more. Orange: the metal lies there with sulfur. Blue: it lies there with oxygen. Yellow: it lies there as a metal.
:::

Look at your prediction. *Mercury*, 44,000 times. If you wrote iron because an iron mine is so large, you thought of the amount. Iron is common. It needs to be collected only nine times, and then half of the rock is iron. Mercury is so rare that a rock with 44,000 times as much has only a third of a percent.

## The rock behind the ore {#sec:vei-rock-behind}

Now the second division. If a deposit holds the mass $m$ of a metal, and if the carrier took it from rock with the share $w_\text{rock}$, then it must have searched at least this much rock:

$$ m_\text{rock} = \frac{m}{w_\text{rock}\,\eta} . $$ {#eq:vei-rock-searched}

The Greek letter $\eta$, eta, is the part of the metal that the carrier took out, from 0 to 1. With $\eta = 1$ it took every atom. No carrier does this. So the result with 1 is the *smallest* amount of rock that will do.

::: example ex:vei-a-copper-mountain (A copper mountain)
*A deposit has 100 million tonnes of ore with 0.44 percent of copper. How much crust was searched for it?*

It holds $10^8 \times 0.0044 = \qty{440000}{t}$ of copper. The crust has 55 ppm, and with $\eta = 1$

$$ m_\text{rock} = \frac{\qty{440000}{t}}{55 \times 10^{-6}} = \qty{8.0e9}{t} . $$

One cubic metre of crust weighs about 2.7 t, so this is 3.0 km³, a cube with edges of 1.4 km.

*What does this mean?* The ore itself is a cube with edges of only 330 m. Around it, or below it, a whole mountain has lost its copper. You could not see it. Nobody misses 55 parts in a million.

*Test it.* The ore is 80 times richer, so there must be 80 times as much rock: $80 \times 10^8 = 8 \times 10^9$ t.
:::

Do the same for the other types and something nice comes out. The typical deposit of mercury holds 33 t of metal and the typical deposit of iron 84 million t. Yet the rock behind them is much the same: 0.4 billion tonnes for the mercury and 1.5 billion tonnes for the iron. For all nine types it lies between 0.4 and 12 billion tonnes. *The Earth has searched a cubic kilometre or so each time.* What differs is how much there was to find. In @exr:vei-tonnes-and-times you draw a graph of it.

## A word with money in it {#sec:vei-money}

Here is a riddle. Somebody threw a rock with 0.3 percent of copper on a heap a hundred years ago, as waste. Today the same heap is ore. Which atom has changed?

None. What has changed is the price of copper, or the size of the machines.

::: definition def:vei-ore-deposit (Ore deposit) {lean="none: a definition of words, with nothing to prove"}
An **ore deposit** is a body of rock in which nature has collected a metal or a mineral so far that people can win it with a gain, or could soon do so. *Ore* is the rock that they win. The word has two halves. One half is chemistry, the grade and the amount. The other half is economy: the price, the tools, the depth, the way to the harbour, and the question whether the people who live there agree.
:::

::: figure fig:vei-price {fig=e4-12-ore-is-also-a-price width=1}
Ore is also a price. One and the same rock, and a line that moves: the lowest grade that pays. When the line goes down, waste becomes ore. When it goes up, ore becomes waste. A drawing without numbers.
:::

For copper this is no mere thought. The middle grade of the known deposits of the most important type fell from 0.49 percent in 2002 to 0.44 percent in 2008. Better prices and better mining had turned poorer rock into ore [@john2010]. The deposits did not get poorer. The list got longer at its lower end.

So a table of ores is a table of what *people* found worth writing down. A place where nature has collected a metal ten times when it needs eighty is not in the list. Keep this in mind when you compare the factors: part of each number is chemistry, and part of it is the price of the metal.

::: check chk:vei-how-many-times
@fig:vei-check-times has four rocks with numbers that we invented, and the crust beside them.

1. Compute the factor for each rock. Order them.
2. For which of them would you ask for the price first, before you call it an ore?
3. Rock C holds 10,000 t of its metal. How much crust was searched if half of the metal was taken out?

::: figure fig:vei-check-times {fig=e4-12-check-how-many-times width=1}
Four rocks for the check.
:::
:::

You now have the size of the job: some billion tonnes of rock, searched for a trace. *Who has the time and the hands for it?* The first carrier is a melt, and it does not even need to move far.
