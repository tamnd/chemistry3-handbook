---
title: The chance of x
---

Now we replace the digits by an equation. It has two parts and no sum.

## Links, and one end {#sec:flr-links-and-one-end}

What must happen for a chain of five units? The first unit must have a link to the second one. The second one needs a link to the third, and so on. That makes four links. Then the fifth unit must have none.

::: figure fig:flr-each-link-one-throw {fig=m1-05-each-link-one-throw width=1}
A chain of five units. Four times the answer is yes, with the chance $p$ each time. Once it is no, with the chance $1 - p$.
:::

The five answers do not know of each other. So we multiply their chances, as for coins in a row (@der:tru-signs).

::: derivation der:flr-chance-of-x (The share of the chains with x units) {lean="none: a product of independent chances"}
*Start.* Take any chain and stand on its first unit. The chance of a link to a next unit is $p$, each time.

*Links.* A chain with $x$ units has $x - 1$ links. The chance that all of them are there is $p^{x-1}$.

*End.* The unit with the number $x$ must have no link to a next one. The chance is $1 - p$.

*Together.* The share of the chains with $x$ units is
$$ N_x = p^{\,x-1}(1-p). $$ {#eq:flr-number}

*Test.* With $x = 1$ we get $1 - p$. This is right: the first unit is also the last one.
:::

Try it with the digits. For $p = 0.9$ the share of the chains with 8 units is $0.9^7\times0.1 = 0.048$. Of our 96 chains this would be 4.6. We found 5.

::: example ex:flr-half (Half of the ends)
At $p = 0.5$ the shares are 0.5, 0.25, 0.125 and 0.0625 for 1, 2, 3 and 4 units.

*Test.* Together the four shares are 0.9375. The rest, one chain in 16, is longer than four units. That is $0.5^4$: such a chain must have at least four links.
:::

The last line of the example is worth keeping. A chain is longer than $x$ units when its first $x$ links are there. So the share of all chains that are longer than $x$ is
$$ N_{>x} = p^{\,x}. $$ {#eq:flr-longer}

## Every length, and one the most {#sec:flr-every-length}

@fig:flr-number-share-three-conversions shows @eq:flr-number for three conversions. What did you write down in the prediction?

::: figure fig:flr-number-share-three-conversions {fig=m1-05-number-share-three-conversions width=1}
The share of the chains with $x$ units, for 90, 98 and 99.5 percent. The dots on the left are at one unit. Computed.
:::

All three curves are highest at the left end, at $x = 1$. Each step to the right multiplies the share by $p$, and $p$ is smaller than 1. So the shares fall and never rise. *The most likely chain is a single unit, at each conversion.*

This is answer C, and it feels wrong. Is the batch at 98 percent then full of monomer? No. The single units are the most frequent *length*, but only 2 of 100 chains have it. The other 98 chains share the lengths from 2 to some hundred, and each of these lengths is a little less frequent.

::: example ex:flr-monomer-at-98 (How much monomer is left?)
At $p = 0.98$ the share of the chains with one unit is $1 - p = 0.02$. So 2 molecules of 100 are monomer.

*By mass.* 100 chains have 5000 units, because the mean is 50. Two of these units are single. That is $2/5000 = 0.0004$, or 0.04 percent of the mass.

*Compare.* @eq:stg-free-monomer said $(1-p)^2$, and this is the same number.
:::

## A line for each conversion {#sec:flr-line-on-a-log-axis}

A curve is hard to judge by eye. Is this a curve of @eq:flr-number or another one that falls? Take the logarithm of both sides:
$$ \log N_x = \log(1-p) + (x-1)\log p. $$ {#eq:flr-log-line}

This is a straight line in $x$. The slope is $\log p$, a small negative number.

::: figure fig:flr-straight-on-a-log-axis {fig=m1-05-straight-on-a-log-axis width=1}
The same shares on a scale of factors of ten. Each conversion gives a straight line. The longer the chains, the flatter the line. Computed.
:::

There is a quick way to read such a line. Ask how far you must go to the right until the share is ten times smaller. The answer is $-1/\log_{10}p$ units. For $p = 0.9$ this is 22 units, for 0.98 it is 114 and for 0.995 it is 459. In each case it is about 2.3 times the mean length.

A chain polymer of Chapter 7 often gives such a line, too. There $p$ has another meaning. It is the chance that a growing end adds one more unit before something stops it. The question at each unit is the same: go on, or stop?

| Units $x$ | A | B | C |
| --- | --- | --- | --- |
| 1 | 0.100 | 0.100 | 0.020 |
| 2 | 0.090 | 0.050 | 0.020 |
| 3 | 0.081 | 0.033 | 0.020 |
| 4 | 0.073 | 0.025 | 0.020 |

Table: Shares of the chains in three crowds, for the check below.

::: check chk:flr-the-chance-of-x
1. Which of the crowds A, B and C in the table follows @eq:flr-number? What is its $p$?
2. At which conversion have one half of the molecules exactly one unit?
3. Which share of the chains is longer than 100 units at $p = 0.99$? Do not add anything.
4. The share of the chains with 30 units is one tenth of the share with 7 units. What is $p$?
:::
