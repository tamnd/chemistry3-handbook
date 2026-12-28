---
title: Fifty looks
---

Jean Perrin looked into his microscope. In a small window he saw 3 grains of resin. A moment later there were 2, then 0, then 3. He wrote down fifty such numbers and did not call one of them wrong.

## The same place, fifty times {#sec:ups-same-place}

Here are the fifty counts for a low layer of the water and fifty for a layer 30 µm higher [@perrin1910]. P1 uses them in a lab (@lab:ato-perrin).

| Grains in the window | 0 | 1 | 2 | 3 | 4 | 5 |
| ---------------------- | --: | --: | --: | --: | --: | --: |
| lower layer, looks | 6 | 11 | 12 | 14 | 6 | 1 |
| upper layer, looks | 22 | 16 | 7 | 4 | 1 | 0 |

The microscope was in order, and the eye was good. The number of grains in the window was a different one each time. A quantity that goes up and down by itself, in a sample at rest, has a **fluctuation**. In this book we also say *wobble*.

::: figure fig:ups-fifty {fig=p6-12-fifty-looks-as-bars width=1}
Perrin's counts in the lower and in the upper layer [@perrin1910]. Bars: the fifty looks. Rings: what pure chance gives for the same mean.
:::

How large must such a wobble be? You can answer without a microscope. The drop has a huge number $N$ of grains. Each is in the window with a small chance $p$, and it does not care where the others are. That is a throw of $N$ unfair coins. F1 has its spread (@eq:cha-spread), $\sigma^2 = Np(1-p)$. The mean is $Np$, and $1 - p$ is as good as one. So the square of the spread *is* the mean.

::: law law:ups-count (The wobble of a count) {lean="none: the spread of a count in F1, for a small chance"}
Things come and go, each with a small chance and none in the way of another. The count $n$ has the mean $\langle n\rangle$ and the variance
$$ \sigma^2 = \langle n\rangle. $$ {#eq:ups-count}
A count of about $n$ goes up and down by about $\sqrt n$.
:::

The pointed brackets mean "the mean of". This one number, the mean, says how large the wobble has to be. Nobody has to measure it first. So you can use it as a test.

::: example ex:ups-fifty-looks (Is it pure chance?)
In the lower layer the mean of the fifty looks is 2.12 and the variance 1.63. In the upper layer they are 0.92 and 1.07. The quotients of variance and mean are
$$ \frac{\qty{1.63}{}}{\qty{2.12}{}} = \qty{0.77}{}, \qquad \frac{\qty{1.07}{}}{\qty{0.92}{}} = \qty{1.17}{}. $$
Pure chance asks for 1. Is one of the two layers strange? A variance from $m$ looks wobbles too, by about $\sqrt{2/m}$ of itself (@sec:ups-how-sure). For fifty looks this is
$$ \sqrt{2/50} = \qty{0.20}{}. $$
So 0.77 is 1.2 spreads too low, and 1.17 is less than one spread too high. Both layers may be pure chance.

*Look back.* And do the layers differ from each other? The means stray by $\sqrt{2.12/50} = 0.21$ and $\sqrt{0.92/50} = 0.14$. Together this is 0.25, and the gap is 1.20, nearly five times as much. Fifty looks are plenty for the mean. They are few for the wobble.
:::

In @fig:ups-look-again you can take the looks one after the other. The mean settles soon, and the variance takes its time.

::: figure fig:ups-look-again {fig=p6-12-look-again width=1 interactive=look-again}
Perrin's looks in the order of his page. The pictures show the first 5, the first 20 and all 50 looks at the lower layer, with the mean and the variance so far. In the moving figure you choose the layer and the number of looks.
:::

## How sure is a wobble? {#sec:ups-how-sure}

We let a program take fifty looks at a drop with the mean 2.12, by pure chance, and then again, 1000 times in all. Each time it computed the quotient of variance and mean. @fig:ups-how-sure has the 1000 results. They lie around 1 with a spread of 0.20. Perrin's 0.77 or less comes once in seven times, and nobody would raise an eyebrow.

::: figure fig:ups-how-sure {fig=p6-12-how-sure-with-fifty width=1}
The variance divided by the mean, for 1000 false samples of fifty looks. Each was drawn by a program from pure chance with the mean 2.12. The two marks are Perrin's layers.
:::

The rule $\sqrt{2/m}$ is the one that you know for the scatter of readings (@der:sca-s-of-s). To know a wobble within 10 % you need 200 looks. For 1 % you need 20,000. Chapter 1 had a table with 2608 looks, the flashes of Rutherford and Geiger. There the quotient was 0.954, and it could stray by only 0.028 (@ex:thr-flashes).

::: figure fig:ups-mean-variance {fig=p6-12-mean-and-variance width=1}
The variance against the mean, for Perrin's two layers and for the four parts of the table of flashes [@perrin1910; @rutherford1910]. On the line both are equal. The bars show how far pure chance lets each point stray.
:::

## Too calm, or too wild {#sec:ups-too-calm}

What if a count wobbles less than its root? Then something keeps order. Think of a window that is nearly full. A new grain finds no room, and only one that leaves makes a place. The formula says it too. When $p$ is not small, $\sigma^2 = Np(1-p)$ falls below the mean. In a full window $p = 1$, and nothing wobbles at all.

What if it wobbles more? Then the grains come in groups. If they stick together in clumps of three, the number of *clumps* wobbles by its root, and each clump that comes brings three grains.

::: figure fig:ups-crowded {fig=p6-12-crowded-grains-wobble-less width=1}
Three windows with the same mean number of grains, each at three moments. Left: grains that keep their distance. Middle: grains that ignore each other. Right: grains in clumps of three. The positions are invented.
:::

| Quotient | What it tells you |
| ----------- | ------------------------------------------------ |
| below 1 | the things keep each other away, or there is little room |
| near 1 | they come and go without a care |
| above 1 | they come in groups, or something else changes between the looks |

Here is a first gift of the wobble. A camera sees a small bright window with glowing molecules. It cannot tell them apart, and nobody told us how bright one of them is.

::: example ex:ups-count-by-wobble (Counting without seeing one)
The brightness of the window is 480 units in the mean, and its spread is 60 units. The numbers are invented. Let one molecule give $c$ units. Then the mean is $c\langle n\rangle$ and the spread is $c\sqrt{\langle n\rangle}$. Divide the first by the second, and $c$ is gone:
$$ \sqrt{\langle n\rangle} = \frac{480}{60} = 8, \qquad \langle n\rangle = 64. $$
So one molecule gives $c = 480/64 = 7.5$ units.

*Look back.* The mean cannot do this. A mean of 480 could be 64 weak molecules or 6 strong ones. The 6 strong ones would wobble by 40 %, and the 64 weak ones by 12.5 %. The wobble knows the size of the grains.
:::

::: figure fig:ups-check-equal {fig=p6-12-check-equal-or-not width=1}
Three counts, each with the mean 4 and with 400 looks. The numbers are invented. The rings show pure chance.
:::

::: check chk:ups-equal-or-not
In @fig:ups-check-equal the variances are 1.9, 4.1 and 8.8. *(a)* By how much may a variance stray with 400 looks? *(b)* Which of the three is not pure chance? *(c)* Invent one story for each of the strange ones.
:::
