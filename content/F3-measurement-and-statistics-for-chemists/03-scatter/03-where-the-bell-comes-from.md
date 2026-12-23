---
title: Where the bell comes from
---

Follow a single weighing. Somebody puts a coin on a sensitive scale. A draught presses on the pan. The table shakes a little. A finger has left some grease on the coin, or a cloth has taken some off. The air is warmer than a minute ago. At last the display rounds, up or down. No single one of these causes is large, and none of them knows of the others.

Real causes are hard to list. So let us build a reading from causes that we can count out. Ten small causes act on it. Each pushes it by half a step, up or down, and both are equally likely. Then each cause is a toss of a coin: heads is up, tails is down. @fig:sca-coins-as-causes follows three such readings.

::: figure fig:sca-coins-as-causes {fig=f3-03-coins-as-causes width=1}
A reading as the sum of ten small pushes. Each line starts at the true value and goes up or down by half a step, ten times. Three of the possible ways are drawn. On the right stands how many of all the ways end at each height.
:::

Where does the reading end? To land five steps too high, all ten pushes must go up. There is one way to do that. To land at the true value, five go up and five go down, in any order, and there are many orders. How many? You can find it without writing them all down. After two pushes there is one way to the top, one to the bottom, and two to the middle. Each new push brings you to a place from one of its two neighbours, so the ways to these two add. After three pushes the numbers are 1, 3, 3 and 1, after four 1, 4, 6, 4 and 1. Go on like this to ten, and you have @fig:sca-ten-coins.

::: figure fig:sca-ten-coins {fig=f3-03-ten-coins width=0.9}
All 1024 ways in which ten coins can fall, sorted by the number of heads. The dark bars lie within one standard deviation of the mean, 1.58 heads. They hold 672 ways. The counts are exact.
:::

::: example ex:sca-ten-coins (Ten coins)
How wide is this heap, and how much of it lies within one standard deviation?

The true mean is 5 heads. The ways with 4 or 6 heads are 1 away from it, those with 3 or 7 are 2 away, and so on. The sum of all the squared distances is
$$ 2 \times 210 \times 1^2 + 2 \times 120 \times 2^2 + 2 \times 45 \times 3^2 + 2 \times 10 \times 4^2 + 2 \times 1 \times 5^2 = 2560. $$
Here we know the true mean and every way that there is. No reading was spent on finding the mean, so we divide by all 1024:
$$ s = \sqrt{\frac{2560}{1024}} = \qty{1.58}{}. $$
Within one $s$ of the mean lie 4, 5 and 6 heads. That is $210 + 252 + 210 = 672$ of 1024 ways, or 65.6 percent. Within two lie 2 to 8 heads: 1002 ways, or 97.9 percent.
:::

For the rod it was 74 and 97 percent. A chemist's results and ten coins do not have much in common, except that many small things add up in both.

## More and more causes {#sec:sca-more-causes}

Why ten? Nobody knows how many causes push a real reading. @fig:sca-bars-to-bell shows what changes with 2, 10 and 50 of them. The heap gets wider in steps, but the picture is drawn in units of its own $s$, so all three hills have the same width on the page. The stairs become finer. The outline comes closer and closer to one smooth curve.

::: figure fig:sca-bars-to-bell {fig=f3-03-bars-to-bell width=1 interactive=bars-to-bell}
The heap of coins turns into the bell. All ways for 2, 10 and 50 coins, as shares, with the bell curve on top. Across is the distance from the mean in units of the standard deviation. The bars are exact.
:::

It does not have to be coins. Take dice, or pushes of different sizes, or causes that push up rarely but strongly. As long as there are many of them and none rules over the rest, the sum comes close to the same curve. This is a theorem of mathematics, the [central limit theorem]{.idx}, and we use it without its proof.

::: model mod:sca-bell (The bell curve) {lean="none: a model of the scatter of real readings"}
Assume three things about a reading:

- Many causes push it, and their pushes add.
- No push is much larger than all the others.
- The pushes do not depend on each other.

Then a large crowd of readings has nearly the shape of the **normal distribution**, which is also called the bell curve. About 68 percent of the readings lie within one standard deviation of the mean, 95 percent within two, and 99.7 percent within three.
:::

@fig:sca-areas-of-the-bell shows the three shares as areas.

::: figure fig:sca-areas-of-the-bell {fig=f3-03-areas-of-the-bell width=1}
How much of the bell lies within one, two and three standard deviations of the mean. The dark area is the share of the readings.
:::

Three numbers are enough for most work, and you can keep them as odds. One reading in three lies more than one $s$ away from the mean. One in twenty lies more than two away. One in 370 lies more than three away.

The curve has a formula, and you will meet it in other books. For readings with the mean $\bar{x}$ and the standard deviation $s$ its height at $x$ is
$$ \frac{1}{s\sqrt{2\pi}}\; e^{-(x - \bar{x})^2/(2s^2)}. $$ {#eq:sca-bell}
The factor in front makes the whole area 1. This book draws the curve and uses the three shares. It never asks you to put numbers into @eq:sca-bell.

## Is the rod a bell? {#sec:sca-rod-and-bell}

@fig:sca-magnesium-and-the-bell puts the curve with the mean and the $s$ of the rod over its 100 results. Nothing was adjusted by eye. The curve fits the hill fairly well. The bell promises 68, 95 and 99.7 results within one, two and three $s$, and the chemist got 74, 97 and 99. With only 100 results, differences of this size are common by chance.

::: figure fig:sca-magnesium-and-the-bell {fig=f3-03-magnesium-and-the-bell width=0.9}
The 100 results and the bell curve with the same mean, 0.0678 percent, and the same standard deviation, 0.0030 percent. The curve has the same area as the bars. Data: [@youden1984, Table 6].
:::

One result does not fit. The lone 0.082 lies 4.7 standard deviations above the mean. On a bell, one reading in 370,000 lies this far out or farther. The chemist made 100. @fig:sca-how-rare-far-out shows how fast the share falls with the distance. So it is hard to believe that this result came from the same small causes as the others. More likely some larger cause acted here, and then the second assumption of the model is broken. The bell cannot say which cause it was.

::: figure fig:sca-how-rare-far-out {fig=f3-03-how-rare-far-out width=0.85}
The share of the readings of a bell that lie farther from the mean than a given distance, to both sides together. Each step up the axis is a factor of 100. Where the curve meets the dashed line, 100 readings have about one that lies as far out or farther. The red dot is the lone 0.082 of the rod. Data: [@youden1984, Table 6].
:::

## Not every heap is a bell {#sec:sca-not-a-bell}

People often draw the bell first and look at the readings later. Do it the other way round, for each assumption can fail. @fig:sca-not-every-heap-is-a-bell has three cases.

::: figure fig:sca-not-every-heap-is-a-bell {fig=f3-03-not-every-heap-is-a-bell width=1}
Three heaps that are not bells, all calculated. (a) The last digit of a display that never comes to rest. (b) The wait for the next click of a counter, in units of the mean wait. (c) Bottles from two machines, set to 500 mL and to 506 mL, each with a standard deviation of 1.2 mL. Up is the share of the readings.
:::

- In (a) there is only one cause: the moment when you look. Each digit from 0 to 9 comes equally often. There is no hill at all.
- In (b) a counter stands beside a weak radioactive source, and you wait for the next click. One single event ends the wait, so nothing adds up. Short waits are the most frequent ones, and now and then you wait long. The mean is not even near the top of the heap.
- In (c) there are many small causes in each machine, but one cause is larger than all of them together: which machine filled the bottle. The heap has two hills. Its mean, 503 mL, is a volume that few bottles have.

A histogram shows such things at one look, and $\bar{x}$ and $s$ do not show them. That is why you draw first and compute second.

Even a good bell is only a model. The curve never comes down to zero, so it gives a tiny share to a coin with a negative mass. Near the middle it is a good guide. Far out in the tails, where there are few readings, do not trust it.

::: check chk:where-the-bell-comes-from
1. Four coins are tossed. Use the numbers of ways after four pushes. What share of the ways gives exactly two heads?
2. You take 200 readings, and they follow the bell. How many of them do you expect farther than one $s$ from the mean?
3. A machine fills bottles with 500 mL on the average, and $s = 2$ mL. The fills follow the bell. What share of the bottles has less than 496 mL?
4. Somebody weighs all the people in a primary school, children and teachers, and draws a histogram. Which assumption of the bell fails?
:::

So far each reading has stood for itself. The label of the rod will have a mean on it. Does a mean scatter too, and by how much?
