---
title: The Gap under Aluminium
---

## An empty chair with four neighbours {#sec:crd-four-neighbours}

It is 1871 now. Two years have passed since the sheet, and indium has moved to its new chair. In this year Mendeleev does something that we have found in no older paper. He describes a metal that nobody has seen, with its weight, its density, its salts and the way in which it will be found.

You will do the same, and you will do it before you read what he wrote.

::: figure fig:crd-three-views {fig=f6-09-three-views-gap width=1}
One gap in three views. On the left you see what lies in your hand: nothing. In the middle are the four neighbours. On the right is the sum that turns four neighbours into a number.
:::

Put your finger on the empty place under aluminium. Who sits around it? Above is aluminium, 27.4. Below is indium, 113.4, since you mended it. On the left is zinc, 65.2. On the right there is a second empty place, the one under silicon, and only then comes arsenic, 75. This is all you have. @fig:crd-neighbours shows it.

::: figure fig:crd-neighbours {fig=f6-09-four-neighbours width=0.9}
The gap under aluminium and the cards around it. The next place in the row is empty too, and so arsenic is two steps away and zinc only one.
:::

What would you say about a person whom you never met, if you knew the parents and the two neighbours? Not much, and much of it would be wrong. Elements are easier. In the lines and in the rows of the table the properties change step by step, and a missing step is somewhere between the steps beside it.

::: definition def:crd-forecast-by-neighbours (Forecast by neighbours) {lean="none: a rule of thumb for data, not a statement of mathematics"}
A **forecast by neighbours** gives an unknown property of an element as a number between the values of its neighbours in the column and in the row of the table. Each way gives one number. The middle of the two numbers is the forecast, and the distance between them is the least that you must allow as its band.
:::

The band is the honest part. When two ways through the same table give 5 and 7, you know something about your ignorance, and you should say it aloud.

## The weight {#sec:crd-weight-of-the-gap}

::: example ex:crd-weight-of-the-gap (How heavy is nobody?)
*Along the row.* From zinc to arsenic there are three steps, because two places are empty. The first empty place is one step from zinc:

$$ \qty{65.2}{} + \frac{75 - \qty{65.2}{}}{3} = \qty{68.5}{}. $$

*Down the column.* The place is halfway between aluminium and indium:

$$ \frac{\qty{27.4}{} + \qty{113.4}{}}{2} = \qty{70.4}{}. $$

The middle of the two is 69.4. So we write down 69, with a band from 68.5 to 70.4.
:::

In 1869 Mendeleev had put 68 on his sheet, and later he wrote "about 69" [@mendeleev1897, page 89]. The weight is the easy part, because weights grow evenly. But nobody finds a metal by its weight. To know whether you have the right thing in your hand, you want something that you can measure on a small grain. How dense is it?

## The density {#sec:crd-density-of-the-gap}

The density itself is a bad thing to take a mean of. It mixes two things: how heavy an atom is and how much room it takes. The weight we have already. So we ask for the room, the atomic volume of @fig:crd-meyer-curve, and divide afterwards.

::: figure fig:crd-volume-gap {fig=f6-09-volume-of-the-gap width=1 interactive=forecast-slider}
The atomic volumes of the four neighbours, computed from weights of 1869 and densities of the time. The blue line goes through the column, the black one through the row. The two lines do not meet at the gap, and the distance between them is the band.
:::

::: example ex:crd-density-of-the-gap (A number for a metal that nobody has)
We divide each weight by the density [@mendeleev1897]. The four volumes are

| | Weight | Density in g/cm³ | Volume in cm³ |
| --- | --- | --- | --- |
| aluminium | 27.4 | 2.6 | 10.5 |
| indium | 113.4 | 7.4 | 15.3 |
| zinc | 65.2 | 7.1 | 9.2 |
| arsenic | 75 | 5.65 | 13.3 |

*Down the column.* The volume is halfway between 10.5 and 15.3, so it is 12.9 cm³. The density is $69/12.9 = 5.3$ g/cm³.

*Along the row.* The volume is a third of the way from 9.2 to 13.3, so it is 10.5 cm³. The density is $69/10.5 = 6.5$ g/cm³.

*Both together.* The middle of the two volumes is 11.7 cm³, and $69/11.7 = 5.9$ g/cm³.

So we write: 5.9 g/cm³, with a band from 5.3 to 6.5.
:::

Write the number and the band on a piece of paper *now*, with today's date. A forecast that you write down afterwards is worth nothing.

What did he say? "If its volume = 11·5 and its atomic weight be about 69, then its density will be nearly 5·9" [@mendeleev1897, page 90]. It is the same number.

Do not cheer too early. Read how he got the 11.5. In the same paragraph he takes 18 for the volume of arsenic, and a volume "near to 12" for the gap. But the table in his own book gives 13.3 for arsenic. In that table 18 is the volume of antimony, one place below. With 18, a third of the way is 12.1, and with 13.3 it is 10.5. And he writes 11.5, which is neither of them. He does not explain it. With 12 he would have said 5.75. So the second digit of his famous number is not a law of nature. It is partly a choice, and he chose well.

## What the wrong card would have cost {#sec:crd-wrong-card}

Why did we mend indium first? Try it without.

::: example ex:crd-with-the-wrong-indium (The same sums with a bad card)
With 75.6 for indium the weight down the column is

$$ \frac{\qty{27.4}{} + \qty{75.6}{}}{2} = \qty{51.5}{}. $$

But the gap comes after zinc, and zinc has 65.2. So the column and the row do not only differ, they shout at each other. The volume of indium is now $75.6/7.4 = 10.2$ cm³. The column gives 10.4 cm³ and the row 10.5 cm³. With the weight of the row, 68.5, the density is $68.5/10.5 = 6.5$ g/cm³.
:::

See what happened. The two volumes agree better than before! A person who looks only at the band would say: good, my forecast is safe, 6.5 it is. And it would be wrong. A narrow band is no proof of truth. It can also mean that two mistakes happen to lie close together. The loud warning was in the weight, 51.5, and one must be willing to hear it.

This is why the doubt about indium and the forecast for the gap belong together. You cannot foretell a neighbour from a neighbour who is in the wrong house.

## How will it be found? {#sec:crd-how-found}

A number for the density helps you when you have the metal. But where do you look? Mendeleev added a sentence that is easy to miss. Zinc is easier to turn into a vapour than magnesium, which sits above it. So the metal beside zinc should be easier to turn into a vapour than aluminium. And what turns easily into a vapour shows its colours well in a flame. So he expected that it would be found with the spectroscope [@mendeleev1897, page 90].

He named it, too. He took the Sanskrit word *eka*, one, and called it *ekaaluminium*: one place after aluminium. The gaps under boron and silicon became *ekaboron* and *ekasilicon*.

Then he had to wait. A forecast has no use for its author's opinion any more. It lies in a drawer of the library, and everybody can take it out and hold a metal against it.

::: check chk:crd-other-gap
@fig:crd-check-other-gap shows the gap under silicon with its neighbours. What weight do you expect along the row, and what weight down the column? Is the band wide or narrow?
:::

::: figure fig:crd-check-other-gap {fig=f6-09-check-other-gap width=0.9}
For @chk:crd-other-gap. The gap at 70 and the cards around it, with the weights of 1869.
:::
