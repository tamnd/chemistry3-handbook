---
title: What to do about it
---

The catalyst dies. That much is certain. A plant has five answers, and each has its price: *warmer, more, in turn, in a circle, or a cleaner feed*. Which one is right depends mostly on one number, the life of the grain.

## Warmer {#sec:fgt-warmer}

The product must stay the same, for somebody is waiting for it. The activity falls. Then the rate constant must grow by as much. For that there is a handle on every plant: the temperature.

::: example ex:fgt-warmer-to-hold (How many degrees?)
*The question.* A bed works at 600 K, and the barrier is 80 kJ/mol. How much warmer must it get when the activity has fallen to 0.9, to 0.7 and to 0.5? The product shall stay as it was.

*The condition.* $a\,k(T)$ has to be what $k(600\,\mathrm{K})$ was. So $k(T)/k(600\,\mathrm{K}) = 1/a$.

*The degrees.* With the law of Arrhenius, $\frac{1}{T} = \frac{1}{600} - \frac{R}{E_\mathrm{a}}\ln\frac{1}{a}$. This gives

- for $a = 0.9$: 604 K, so 4 degrees;
- for $a = 0.7$: 614 K, so 14 degrees;
- for $a = 0.5$: 627 K, so 27 degrees.

*Look back.* Use the yardstick of @eq:bds-yardstick. $RT^2/E_\mathrm{a}$ is 37 K for a factor of $e$, so for a factor of 2 it is $37\times0.69 = 26$ K. That is close to 27. *Each halving costs about 26 degrees*, and the numbers of the first weeks look harmless.
:::

This is the usual answer in plants with long lives. The operators raise the temperature by a degree every few days. In the book the conversion looks perfectly even. The temperature tells the truth.

It has an end. At some temperature the steel, the side reactions or the grains themselves say no. In our model that is 650 K. There $k$ is 3.4 times as large as at 600 K, so the plant can hold its product down to $a = 0.29$. With a half-life of 100 days this is reached on day 178.

But is it still a half-life of 100 days? Warmth speeds up the death as well. Sintering has a high barrier. Say it is 160 kJ/mol, twice that of the reaction. At 627 K the reaction goes twice as fast, and the death four times.

::: figure fig:fgt-warmer-and-warmer {fig=t6-13-warmer-and-warmer width=1}
The temperature that holds the product, day by day, up to a limit of 650 K. If the warmth did not speed up the death, the limit would come on day 178. If the death has twice the barrier of the reaction, it comes on day 66. A model.
:::

So the plant heats because the catalyst is dying, and the catalyst is dying because the plant heats (@fig:fgt-warmer-and-warmer). In our model the limit then comes on day 66, not on day 178. *Before you turn the handle, ask which of the two has the higher barrier.*

## More {#sec:fgt-more}

You can put in more from the start. We saw the reserve at work in @ex:fgt-a-hundred-days. What does it cost to have 90 percent for 300 days, with a half-life of 100 days?

On the last day $a = 1/8$, and 90 percent needs $a\,k\tau = 2.30$. So on the first day you need $k\tau = 18.4$, eight times what a fresh bed would need. *Each further half-life doubles the filling.* That is a poor bargain beyond one or two half-lives.

Better is to change the filling once on the way. Then each half has to last for 150 days, and it needs $2^{1.5} = 2.8$ times the fresh amount. Two fillings make 5.7 instead of 8. With three fillings it is 6.0, so more changes save nothing here. And each change stops the plant.

## In turn {#sec:fgt-in-turn}

If the grain can be cured, take two beds. One works while the other is cleaned. Then they swap.

::: figure fig:fgt-two-beds-in-turn {fig=t6-13-two-beds-in-turn width=1}
Two beds that take turns. Above, the first half of the round: the left bed works, and the right one is cleaned. Below, the conversion of each bed over three rounds. A model with invented numbers, not to scale.
:::

For this the cleaning must not take longer than the work. If it takes twice as long, you need three beds. Between two uses the bed is flushed with a gas that does nothing, because the feed burns and the cleaning gas has oxygen in it. *The two must never meet.*

The cleaning is not free of loss. Burning is hot, and a little of the metal sinters each time. So the second life starts a bit lower than the first, and the tenth lower still.

With a poison front there is a clever way to use two beds *in a row*. The gas goes through the old bed first and through the fresh one afterwards. The old one can be used up to the last grain, for the fresh one catches what gets through. Then you throw out the old bed, the second one moves to the first place, and a fresh one comes last. *Nothing half used is thrown away.*

## In a circle {#sec:fgt-in-a-circle}

When a grain lives for seconds or days, nobody can swap beds. Then the grains themselves must travel: out of the vessel, through the fire and back. You saw it in @sec:bds-circle.

What does the reaction see in such a vessel? Grains of all ages, mixed. In each day a certain share is taken out and replaced by fresh ones. That is a stirred tank for grains, and the ages are spread as in @der:rtd-tank-curve. If each grain fades with $e^{-k_\mathrm{d}t}$, and a grain stays for $\tau_\mathrm{g}$ on average, the mean activity is
$$ \bar a = \frac{1}{1 + k_\mathrm{d}\tau_\mathrm{g}} . $$ {#eq:fgt-circle}

Look at it for a moment. It is the formula of the tank, with the activity in place of the concentration. Fresh activity flows in, and it "reacts away" with $k_\mathrm{d}$.

*An example.* The half-life is 100 days, and each day 1 percent of the grains is replaced. Then $\tau_\mathrm{g} = 100$ d, and $k_\mathrm{d}\tau_\mathrm{g} = 0.69$. So $\bar a = 0.59$. With 2 percent a day it is 0.74. The point is not the size of this number. *It is the same number every day.* The circle turns a vessel that forgets into one that is steady.

## A cleaner feed {#sec:fgt-cleaner-feed}

Against a poison, the best place to act is before the vessel. A cheap filling in front of the bed catches the poison, and it is changed when it is full. This is a *guard bed*. It need not do any chemistry. It only has to be more attractive to the poison than the metal is.

What it is worth can be told in one sum. In our bed with the front, 50 g of poison a day gave 400 days. If a guard bed holds back nine tenths, 5 g a day come through, and the bed lasts for 4,000 days as far as the poison is concerned. By then something else has killed it.

## Which one? {#sec:fgt-which-one}

::: figure fig:fgt-ways-by-life {fig=t6-13-ways-by-life width=1}
The life of a grain decides what a plant does. The lives are ranges from a review, on an axis where each step is a factor of ten.
:::

@fig:fgt-ways-by-life sets real lives beside the answers [@argyle2015]. Ammonia is made on grains that work for 10 to 15 years. There one makes the bed a little larger and gets a little warmer from year to year. The reactors of a refinery that need a cleaning every few weeks or months have several beds, or grains that slowly wander. And at cracking, with a minute, only the circle is left.

::: note {for=teachers}
**When you measure in the laboratory.** A catalyst can die while you measure it. Then you take five temperatures from cold to hot, and the hot ones come out too low. The Arrhenius line bends, and you may read it as a pore limit (@sec:pel-false-order). There is a cheap guard: at the end of the day, *go back to the first point.* If the rate is what it was in the morning, the day is good. If not, you have measured two things at once.
:::

::: check chk:what-to-do-about-it
1. A plant holds its conversion at 95 percent for eight months, and the temperature went from 600 to 645 K. A manager says that the catalyst is as good as new. What do you answer?
2. The half-life is 50 days, and 4 percent of the grains are replaced each day. What is the mean activity?
3. A catalyst dies from sintering. A colleague wants to buy a second bed, so that the two can be cleaned in turn. What is wrong with that plan?
:::
