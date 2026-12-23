---
title: Many small steps
---

A spot of dye climbs a strip of paper with the water. It starts as a small dot. At the end it is wide and soft, dark in the middle and pale at the rim. All the molecules in it are of one kind, and all had the same time. Why did they not stay together?

The path of one molecule has the answer. It swims for a moment, then it sits on the paper for a moment, then it swims again (@sec:tlc-on-and-off). Chance decides when. So its way is a *sum of many small steps*, and each step is taken or not. That is a throw of coins.

If the coins are behind it, then the spot has the shape of @fig:cha-hundred-coins. And so has every other thing that is a sum of many small steps. We only have to find out what this shape is.

## The curve behind the coins {#sec:cha-curve}

The chances of 100 coins are ugly numbers. Take their logarithms, and look at @fig:cha-parabola.

::: figure fig:cha-parabola {fig=f1-11-parabola width=1}
One hundred coins, $j$ heads above fifty. (a) The chances and the curve of @eq:cha-bell. (b) The logarithm of each chance divided by the largest one, $P_0$, and a parabola.
:::

The hill has become a parabola. This is no accident.

::: derivation der:cha-gauss (The logarithm is a parabola)
1. Let $N$ coins show $k$ heads. By @eq:cha-ways the next chance is
$$ P(k+1) = P(k) \cdot \frac{N-k}{k+1}. $$
2. Write $k = N/2 + j$ and leave out the 1, which is small beside $N/2$. The factor is
$$ \frac{N/2 - j}{N/2 + j} = \frac{1 - 2j/N}{1 + 2j/N}. $$
3. Take the logarithm. By @eq:lgs-small-x, $\ln(1+x)$ is about $x$ for a small $x$. So one more head changes $\ln P$ by
$$ -\frac{2j}{N} - \frac{2j}{N} = -\frac{4j}{N}. $$
4. This is the slope of $\ln P$ at $j$. It is zero in the middle and grows in proportion to $j$. Only a parabola has such a slope:
$$ \ln P = \ln P_0 - \frac{2j^2}{N}. $$
5. The spread of the coins is $\sigma = \sqrt N/2$, so $2/N = 1/(2\sigma^2)$. The area under the curve must be 1. By @eq:are-gauss the area is $\sqrt{2\pi}\,P_0\,\sigma$, and this gives $P_0$. Together
$$ P \approx \frac{1}{\sigma\sqrt{2\pi}}\;\mathrm{e}^{-j^2/(2\sigma^2)}. $$ {#eq:cha-bell}
:::

::: lean der:cha-gauss
**A computer checked this.** Lean took $N = 2n$ coins, where $n$ can be any number, and did not leave out the 1. The chance of $n+j$ heads is a share of the chance of $n$ heads. For every $j$ below $n$ this share lies between $\mathrm{e}^{-j^2/(n-j)}$ and $\mathrm{e}^{-j^2/(n+j)}$. The bell has $\mathrm{e}^{-j^2/n}$, which lies between the two. So it is good near the middle and rough far away from it. Lean also checked the height. The chance in the middle, times $\sigma\sqrt{2\pi}$, comes to 1 when the number of coins grows. The proof is about coins with two equal sides.
:::

It is the bell curve, which F3 draws from its own coins and uses for the scatter of readings (@sec:sca-more-causes). Here you see where its formula comes from. It holds for lopsided coins too. If a place is chosen with the chance $p$, the same steps lead to the same curve around the mean $Np$, with $\sigma^2 = Np(1-p)$.

How good is it for 100 coins? The table has the chances in percent.

| Heads above 50 | Counted | Bell |
| --: | --: | --: |
| 0 | 7.96 | 7.98 |
| 5 | 4.85 | 4.84 |
| 10 | 1.08 | 1.08 |
| 20 | 0.0023 | 0.0027 |

::: example ex:cha-friend (The friend with 10,000 coins)
In @sec:big-numbers somebody threw 10,000 coins and had 5036 heads. How likely is exactly this number, and how likely is exactly 5000?

No pocket calculator gives $10{,}000!$. The bell does it in one line. With $\sigma = 50$ the top is $1/(50\sqrt{2\pi}) = 0.80\,\%$. At $j = 36$ the factor is $\mathrm{e}^{-36^2/(2 \cdot 50^2)} = 0.77$, and the chance is 0.62 %.

*Look back.* The result of the friend is nearly as likely as the best one. For 5500 heads the exponent is $-50$, and the factor is $2\times10^{-22}$.
:::

## A walk without a plan {#sec:cha-walk}

Let a molecule in a thin tube step to the right for heads and to the left for tails. Each head more brings it two places further to the right, since a step to the left is missing as well. So the spread of its place is $2 \times \sqrt N/2 = \sqrt N$ steps. @fig:cha-walk has ten such molecules.

This is the drunken walk of P1 again (@eq:gas-walk), now with its shape. The most likely end is the start, and yet only 8 % of the walkers are there. A step costs the same time each time, so the width of the crowd grows with the *root* of the time.

::: figure fig:cha-walk {fig=f1-11-walk width=1}
Simulated with the seed 5. (a) Ten walks of 100 steps, all from the place 0. The band reaches $\sqrt N$ to each side. (b) Where 2000 walks of 100 steps end, and the bell with $\sigma = 10$.
:::

::: example ex:cha-band (Waiting for a band)
A thin band of dye lies in a tube of still water. After one hour its $\sigma$ is 1 mm. When is it 2 mm, and when 10 mm?

Twice the width takes four times the time, so 4 hours (@fig:cha-band). Ten times the width takes a hundred times the time, 100 hours, or four days.

*Look back.* Steps are a fast way to go a short distance and a slow way to go a long one. A cell of 1 µm needs no pump to spread its molecules. A body of 1 m does.
:::

::: figure fig:cha-band {fig=f1-11-band width=1}
The band of the example after 1, 4 and 16 hours, calculated with @eq:cha-bell. The line in each hill reaches one $\sigma$ to each side. Four times the time gives twice the width and half the height.
:::

## Why a long way separates {#sec:cha-separates}

Back to the strip of paper. Two dyes start in one spot. The blue one swims for half of the time and the red one for 0.4 of it. These shares are their retention factors (@eq:tlc-retention-factor). Cut the time into $N$ short pieces, and say that a molecule swims or sits in each of them by chance.

::: model mod:cha-swim-or-sit (Swim or sit)
- In each piece of time a molecule swims with the chance $p$ and sits with the chance $1-p$.
- One piece does not depend on the piece before, and one molecule does not depend on the others.
- A molecule that swims goes one step with the liquid.
:::

The way of a molecule is then a count, with the mean $Np$ and the spread $\sqrt{Np(1-p)}$. @fig:cha-column shows seventy molecules of each dye.

::: figure fig:cha-column {fig=f1-11-column width=1}
Two dyes on a strip after 25, 100 and 400 pieces of time, simulated with the seed 2. A small mark under the strip shows the mean of each colour. The height in the strip has no meaning.
:::

Both clouds get wider all the time. How can they ever come apart? The distance between their centres grows as $N$, and their widths grow only as $\sqrt N$. From 100 to 400 pieces the distance goes from 10 steps to 40, and $\sigma$ from 5 to 10. *The way wins against the width.* It is the story of the big numbers once more, and @fig:cha-two-spots tells it as a chemist sees it, on the scale of the front.

::: figure fig:cha-two-spots {fig=f1-11-two-spots width=1 interactive=two-spots}
The same two dyes, by @eq:cha-bell, against the way divided by the way of the front. All hills are drawn with the same height. The places stay at 0.4 and 0.5, and the hills get slim.
:::

::: example ex:cha-plates (How many steps did it take?)
A spot of the blue dye has gone 40 mm, and its $\sigma$ is 1 mm. How many pieces of time does our model need for this?

By @der:cha-relative the relative spread is $\sqrt{(1-p)/(Np)}$. For $p = 0.5$ this is $1/\sqrt N$. It must be $1/40$, so $N = 1600$.

*Look back.* A chemist who works with columns computes the same thing, the mean over $\sigma$, squared, and calls it the [plate number]{.idx}. It is not a count of real stops. Every other cause of width, such as a large first drop, makes it smaller. So it tells how good a column is.
:::

And the stops? They do not all last equally long. Some are short, and a few are long. @fig:cha-many-waits adds up waits that are as lopsided as waits can be. After fifty of them the total has nearly lost all memory of this. That is the strong side of the bell. The step may have almost any shape, as long as there are many steps and none is far larger than the rest.

::: figure fig:cha-many-waits {fig=f1-11-many-waits width=1}
The total of 1, 3, 10 and 50 waits, calculated. A single wait is most often short, like the time to the next flash. The dashed line is the bell.
:::

## Where the bell ends {#sec:cha-bell-ends}

The derivation used two things: many places, and a $j$ that is small beside $N$. Without them the bell is wrong, as @fig:cha-bell-and-flashes shows.

::: figure fig:cha-bell-and-flashes {fig=f1-11-bell-and-flashes width=1}
The bell with the right mean and the right spread. (a) The flashes of 1910, with a mean of 3.87 [@rutherford1910]. (b) The exact chances for the ions of the cell, with a mean of 29.
:::

For the flashes it even gives a chance to less than none. It promises 76 empty intervals, and there were 57. The worst place is far out. Eleven or more flashes came 6 times. @eq:cha-poisson says 5.8 times, and the bell says 0.9. For the cell the bell is good near the middle, to 10 % between 22 and 39 ions. As a rule, trust it when the mean of a rare count is above about 25, and not many spreads away from the middle.

The model can fail in another way too. If a strip gets too much dye, the molecules take the places from each other. Then one depends on the others, and the spot drags a tail. A peak that leans is a message: either the steps are few, or they are not independent.

::: check chk:many-small-steps
1. You throw 400 coins. How likely are exactly 200 heads? And exactly 220?
2. A band of dye in a tube has $\sigma = 5$ mm after one day. When will it be 10 mm, and when 50 mm?
3. For the two dyes of this section, how many pieces of time must pass until the tops are 6 $\sigma$ apart? Take $\sigma$ of the blue one.
4. A counter has a mean of 2 clicks in a second. How likely is a second with no click, by @eq:cha-poisson and by the bell? How likely is one with 8 clicks?
5. A friend says: "The most likely place of a walker is the start, so most walkers are at the start." What is wrong?
:::

You now have the four tools of the chapter: count the ways, find the spread, divide it by the mean, and look at the shape. Twenty coins and a sheet of paper are enough to test all four.
