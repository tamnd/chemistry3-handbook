---
title: The logarithm of a huge number
---

For a thousand squares $W$ has 300 digits. For one cubic centimetre of gas the digits of $W$ would fill more books than there are. We cannot write $W$, and nobody needs to. We write its logarithm.

A logarithm makes a large number short. Here it does something more. Take two samples that do not know of each other, one with 6 ways and one with 10. Each way of the first can go with each way of the second, so together they have $6\times10 = 60$ ways. Ways multiply. But the logarithms of ways add: $1.79 + 2.30 = 4.09$, and this is $\ln 60$.

::: figure fig:thr-multiply-and-add {fig=p6-01-multiply-and-add width=1}
Two samples that do not know of each other. Each of the 6 ways of the first goes with each of the 10 ways of the second. The ways multiply, and the logarithms add.
:::

You know quantities that add. Two bottles have together twice the volume, twice the mass and twice the entropy of one bottle. So $W$ itself cannot be the entropy, and $\ln W$ can. The equation $S = k\ln W$ of P2 (@eq:why-boltzmann) stands on @fig:thr-multiply-and-add. The $k$ only turns a pure number into J/K.

## Factorials without a machine {#sec:thr-factorials}

@eq:thr-ways is full of factorials. For large numbers F1 found a short form for their logarithm, from the area under the curve of $\ln x$ (@der:cha-stirling). We only write it down here.

::: law law:thr-stirling (Stirling's formula) {lean="none: recalled from F1, where the exact bounds stand"}
For a large $N$
$$ \ln N! \approx N\ln N - N. $$ {#eq:thr-stirling}
With one term more, $\tfrac12\ln(2\pi N)$, it is good even for small numbers.
:::

::: example ex:thr-ln-factorial (The logarithm of 100!)
With $N = \qty{100}{}$,
$$ N\ln N - N = \qty{360.52}{}. $$
The exact value is 363.74, so the short formula is 0.9 % too low. The third term is
$$ \tfrac12\ln(2\pi N) = \qty{3.22}{}, $$
and with it the sum is 363.74.

*Look back.* The missing 3.22 sits in the logarithm, so $100!$ itself comes out wrong by a factor of 25. This does not disturb us. We never need $100!$. We need $\ln W$ for $10^{22}$ things. There the third term is about 26, and the first one is about $5\times10^{23}$.
:::

## Only the shares count {#sec:thr-only-shares}

Now put Stirling into the number of ways. Let the share of things in state $i$ be $p_i = n_i/N$. The shares add up to 1.

::: derivation der:thr-shares (Ways from shares) {lean="none: the limit for a large N, checked here with numbers"}
1. Take the logarithm of @eq:thr-ways:
$$ \ln W = \ln N! - \ln n_1! - \ln n_2! - \cdots $$
2. Put @eq:thr-stirling into each term. The parts $-N$ and $+n_1 + n_2 + \cdots$ cancel, since all the things together are $N$:
$$ \ln W \approx N\ln N - n_1\ln n_1 - n_2\ln n_2 - \cdots $$
3. Write $N\ln N$ as $n_1\ln N + n_2\ln N + \cdots$ and put it together with the other terms:
$$ \ln W \approx -n_1\ln\frac{n_1}{N} - n_2\ln\frac{n_2}{N} - \cdots $$
4. With $n_i = Np_i$ this is
$$ \ln W \approx -N\sum_i p_i\ln p_i. $$ {#eq:thr-shares}
:::

The sum has a minus sign, but the result is never negative. A share is at most 1, so its logarithm is zero or below. When everything is in one state, that share is 1, all others are 0, and $\ln W = 0$. That is right: there is one way.

::: figure fig:thr-shares-to-ways {fig=p6-01-shares-to-ways width=1}
Things with the shares 40, 30, 20 and 10 %. The formula from the shares against the full count, for four sizes of the crowd.
:::

::: example ex:thr-four-shares (Forty, thirty, twenty, ten)
For the shares 0.4, 0.3, 0.2 and 0.1 the sum over the shares is
$$ -(0.4\ln0.4 + 0.3\ln0.3 + 0.2\ln0.2 + 0.1\ln0.1) = \qty{1.280}{}. $$
So $\ln W$ is about 1.280 for each thing. For ten things that gives 12.80. The true value is $\ln 12\,600 = 9.44$, which is bad. For a hundred things it is 128.0 against 121.3. For a million it is 1 279 854 against 1 279 834, and nobody could tell the two apart with an instrument.
:::

@fig:thr-shares-to-ways shows the four sizes together. Two things are worth your attention. The formula gets better with the size of the crowd, and what stays of $W$ in the end is *one number for each thing*, which depends on the shares alone. Two litres of a gas have twice the $\ln W$ of one litre, because the shares are the same. In P3 you called such a quantity extensive, and you had to believe it. Now you can count it.

::: figure fig:thr-peak-in-logarithm {fig=p6-01-peak-in-logarithm width=1}
The logarithm of the number of ways for $N$ squares, divided by $N$, against the share of marks. The curves for 10, 100 and 1000 squares move up to one limit, the dashed line.
:::

In @fig:thr-peak-in-logarithm the needle of @fig:thr-two-bets has become a round hill. All three crowds have nearly the same hill. But this is the logarithm for *one* square. For the whole crowd you multiply the height by $N$, and then you take the exponential. A small difference in height on this picture becomes a factor of $10^{20}$ on the table.

## Move one thing {#sec:thr-move-one}

How does $W$ change when a single thing goes from one state to another? You will need the answer on the first page of Chapter 2, so let us get it now. It takes no Stirling at all.

Let one state hold $n_1$ things and another one $n_2$. A thing leaves the first and goes to the second. Before the move the denominator of @eq:thr-ways has $n_1!\,n_2!$. After it, it has $(n_1-1)!\,(n_2+1)!$. Divide the two, and nearly everything cancels:
$$ \frac{W_\text{after}}{W_\text{before}} = \frac{n_1}{n_2 + 1}. $$ {#eq:thr-one-move}

::: figure fig:thr-one-move {fig=p6-01-one-move width=1}
One thing moves from the state with 40 to the state with 10. The number of ways grows by the factor 40/11. With 25 things in each state, a move makes it smaller.
:::

::: example ex:thr-one-move (From forty to ten)
A hundred things have the numbers 40, 30, 20 and 10. One thing moves from the first state to the last one. The factor is $40/11 = \qty{3.64}{}$. One single move, and there are more than three times as many ways. The next move gives $39/12 = \qty{3.25}{}$. When both states have 25, the next move gives $25/26 = \qty{0.96}{}$, and the climb is over.
:::

So as long as one state is fuller than the other, a move to the emptier one leads to more ways (@fig:thr-one-move). Nobody has to know this. The things move at random, and there are more roads down from a full state than down from an empty one.

## The largest term is enough {#sec:thr-largest-term}

The ways of all distributions together are $2^N$ for $N$ squares. The even split has only a part of them, and the part gets smaller: 25 % for 10 squares, 8 % for 100, 2.5 % for 1000. So it seems wrong to work with the even split alone.

In the logarithm it is right. Compare two numbers, both exact. The even split has at most all the ways, $2^N$. And it has at least one part in $N+1$ of them, because there are $N+1$ splits and none of them has more. Take the logarithm of both:
$$ N\ln2 - \ln(N+1) \;\le\; \ln W_\text{max} \;\le\; N\ln2. $$ {#eq:thr-largest}

::: example ex:thr-one-term-is-enough (How much is lost?)
With 10 squares $\ln W_\text{max} = \ln252 = \qty{5.53}{}$, and $10\ln2 = \qty{6.93}{}$. The largest term holds 80 % of the logarithm. For 100 squares it is 96.3 %, for 1000 it is 99.5 %, and for 10 000 it is 99.93 %.

For $10^{22}$ molecules the loss is at most $\ln(10^{22}) = \qty{50.7}{}$, and $\ln W$ is $7\times10^{21}$. The loss would show in the twentieth digit.
:::

::: figure fig:thr-largest-term {fig=p6-01-largest-term-takes-all width=1}
How much of $N\ln2$ the largest term holds alone. Points: the count. Shaded: where @eq:thr-largest allows it to be.
:::

This is the reason for the most common shortcut of the volume. We look for the one distribution with the most ways, and we take its $\ln W$ for the whole sample. @fig:thr-largest-term shows how fast the shortcut gets good.

::: pitfall pit:thr-share-or-log (Nearly all of what?)
Two sentences look alike, and only one is true. "The largest distribution has nearly all the *ways*": false, it has 2.5 % for 1000 squares, and the part goes to zero. "The largest distribution has nearly all of the *logarithm*": true. The ways lie in a narrow band around the middle. Each distribution in the band has about the same shares, and all of them together do not change the logarithm.
:::

::: check chk:thr-add-or-multiply
Two closed boxes stand side by side in @fig:thr-check-add. One has $\mathrm{e}^{20}$ ways, the other has $\mathrm{e}^{30}$ ways. How many ways has the pair, and what is its entropy in units of $k$? What happens to both numbers when you put a third box with only one way beside them?
:::

::: figure fig:thr-check-add {fig=p6-01-check-add-or-multiply width=1}
Two closed boxes, and a third one with a single way. What multiplies here, and what adds?
:::

::: answer chk:thr-add-or-multiply
The pair has $\mathrm{e}^{20}\times\mathrm{e}^{30} = \mathrm{e}^{50}$ ways, so its entropy is $50\,k$. The third box multiplies the ways by 1 and adds $\ln 1 = 0$ to the entropy. Nothing changes. A sample with one single way has no entropy, and that is the third law in the language of counting (@law:why-third-law).
:::
