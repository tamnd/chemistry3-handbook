---
title: The crowd gets narrow
---

Back to the two bets. Both are about "nearly half", and one of them is far better. You can compute them with nothing but Pascal's numbers.

::: example ex:thr-two-bets (Ten coins or a thousand)
Ten coins have $2^{10} = 1024$ ways, and 252 of them show five heads. So the first bet wins with the chance
$$ \frac{252}{1024} = \qty{0.246}{}. $$
For a thousand coins the ways from 450 to 550 heads have to be added. A program does this in less than a second, and the answer is 0.9986. You lose about once in 720 bets.

*Look back.* The two bets are not of the same kind. "Exactly half" is one number out of 11, and "450 to 550" is a whole range. Is the comparison fair? Ask for the same range of the share, from 45 % to 55 %. Then ten coins still win only with five heads, 0.246. Twenty coins win in 0.497 of all bets, a hundred in 0.729, a thousand in 0.9986.
:::

::: figure fig:thr-two-bets {fig=p6-01-two-bets width=1}
The chance of each number of heads, for 10 coins and for 1000. The part that wins the bet is dark with oblique lines. The lower axis is the share of heads in both pictures.
:::

In @fig:thr-two-bets both axes at the bottom show the *share* of heads. Drawn like this, the thousand coins are a needle. Your bicycle is not quite safe with a chance of 0.9986. With ten thousand coins the same bet loses less than once in $10^{20}$ times, and you may add the house.

## How wide {#sec:thr-how-wide}

One number tells you the width before you throw. You know it from F1, where it took half a page (@der:cha-spread).

::: law law:thr-width (The width of a fair throw) {lean="none: the exact statement is the derivation of the spread in F1, and here it is only read for a share"}
Throw $N$ fair things with two sides each. The number of marks has the standard deviation $\sigma$, and the *share* of marks has the standard deviation $\sigma/N$:
$$ \sigma = \tfrac12\sqrt N, \qquad \frac{\sigma}{N} = \frac{1}{2\sqrt N}. $$ {#eq:thr-width}
:::

Why a root? Each square adds its own small spread of ½. The squares do not know of each other, so their spreads do not add. Their *squares* add, as the two short sides of a right triangle do (@der:sca-sum). So $\sigma^2 = N\times\tfrac14$.

The two halves of @eq:thr-width go in opposite directions. More things make the number *less* sure: 5 marks up or down for a hundred squares, 16 for a thousand. And they make the share *more* sure: 5 % for a hundred, 1.6 % for a thousand. Mixing the two up is an old mistake, so say aloud which one you mean.

::: figure fig:thr-throw-more-squares {fig=p6-01-throw-more-squares width=1 interactive=throw-more-squares}
The chance of each share of marks for 10, 40, 200 and 1000 squares. All bars of one picture add up to 1. In the moving figure you choose the number of squares.
:::

Play with @fig:thr-throw-more-squares until the bars fit between 45 % and 55 %. How many squares do you need, so that two widths to each side fit in there? The rule tells you: $2/(2\sqrt N) = 0.05$, so $N = 400$. Then about 95 of 100 throws end inside.

## It is not about halves {#sec:thr-not-about-halves}

Dice have no half and half. Does the narrowing work for them too? One die shows a mean of 3.5, and its spread is 1.71. That is 49 % of the mean, so one die tells you almost nothing. Take the mean of many dice, and the spread of the mean falls with the root of their number (@law:sca-mean-of-many).

::: figure fig:thr-mean-of-many-dice {fig=p6-01-mean-of-many-dice width=1}
The chance of each mean value for 1, 2, 10 and 100 dice, counted in full. The spread is 49 %, 35 %, 15 % and 4.9 % of the mean.
:::

@fig:thr-mean-of-many-dice begins as a flat row and ends as a narrow hill. The die could have had any numbers on its sides. The hill would stand at another place, and it would get narrow in the same way. For $N$ parts that act alone, the relative spread is a constant divided by $\sqrt N$. Remember this. A molecule is a die with very many sides, and its energy is the number on top.

Now put in the $N$ of chemistry. One cubic centimetre of a gas at 25 °C and 1 bar has $2.4\times10^{19}$ molecules, and one divided by the root of this is $2\times10^{-10}$. No gauge has ten digits. The needle stands still because the crowd is large, and not because the molecules are calm.

::: figure fig:thr-needle-stands-still {fig=p6-01-needle-that-stands-still width=1}
How much the number of molecules in a small open cube of a gas goes up and down, at 25 °C and 1 bar. Computed as one divided by the root of the mean number.
:::

@fig:thr-needle-stands-still goes the other way, to small samples. A cube with an edge of 0.1 µm holds about 24 000 molecules, and their number changes by 0.6 % from look to look. A cube of 10 nm has only 24, and there "the density of the gas" is a word without a fixed value. The laws of P3 are laws for crowds. They do not say where a crowd begins, but this picture does.

## The price of a gap {#sec:thr-price}

How unlikely is a result that is off by a given amount? Let the share of marks be $\tfrac12 + \delta$. F1 found that the logarithm of the chance is a parabola (@der:cha-gauss). Read as a number of ways, the same result says something new.

::: law law:thr-price (The price of a gap) {lean="none: an approximation for a small gap, checked against the count"}
Let $W(\delta)$ be the number of ways with the share $\tfrac12 + \delta$ of marks. For a gap $\delta$ that is small beside ½ and a large $N$,
$$ \frac{W(\delta)}{W(0)} \approx \mathrm{e}^{-2N\delta^2}. $$ {#eq:thr-price}
:::

::: example ex:thr-sixty (Sixty dots of a hundred)
The gap is $\delta = \qty{0.10}{}$ and there are $N = \qty{100}{}$ squares. The rule gives
$$ \mathrm{e}^{-2N\delta^2} = \qty{0.135}{}. $$
The full count gives $W(60)/W(50) = 0.136$. So a throw with exactly 60 dots is about seven times as rare as a throw with exactly 50.

Do it again with a thousand squares and the same share, 60 %. Now the exponent is $-20$, and the factor is $2\times10^{-9}$.
:::

Look at where $N$ stands in @eq:thr-price. It is in the exponent. The gap is the same, 10 %, and each new square multiplies the price again. This is the difference between "rare" and "never", and there is no sharp border between them. There is only an $N$.

::: check chk:thr-how-wide
One of the three curves in @fig:thr-check-how-wide belongs to 400 squares. The others belong to 100 squares and to 1600 squares. Which is which? Use the rule before you decide by feeling.
:::

::: figure fig:thr-check-how-wide {fig=p6-01-check-how-wide width=1}
Three curves for the share of marks. Each is drawn as high as the others, so only the width counts.
:::

::: answer chk:thr-how-wide
For 400 squares the share has the width $1/(2\sqrt{400}) = 2.5\,\%$. This is the curve B, which falls to 0.61 of its height at 47.5 % and 52.5 %. The widest curve A has 5 %, for 100 squares. The narrowest, C, has 1.25 %, for 1600. Four times as many squares make the curve half as wide.
:::
