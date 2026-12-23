---
title: Two partners that both matter
---

Twelve cups and ten saucers stand on a table, and somebody carries them away in pairs. After five pairs there are seven cups and five saucers. After nine there are three cups and one saucer. The two rows get shorter by the same number each time. So the *difference* stays two, from the first pair to the last.

This is the key to the case in which neither partner is in excess. Two things change, but they are tied together. You need only one of them.

## The logarithm of a quotient {#sec:fad-quotient}

Take $\ce{A + B -> P}$ with $r = k[\ce{A}][\ce{B}]$ again. Let $D = [\ce{B}]_0 - [\ce{A}]_0$ be what is left of B at the end. The books solve this with partial fractions, and there is a shorter way. Do not ask how A falls. Ask how the *quotient* of the two changes.

::: derivation der:fad-two-partners (Two partners with one difference) {lean="none: the derivative of two logarithms"}
In each second both partners lose the same, $r$. So
$$ \frac{\mathrm{d}\ln[\ce{B}]}{\mathrm{d}t} = -\frac{r}{[\ce{B}]} = -k[\ce{A}], \qquad \frac{\mathrm{d}\ln[\ce{A}]}{\mathrm{d}t} = -\frac{r}{[\ce{A}]} = -k[\ce{B}]. $$
The logarithm of A falls with the amount of B, and the other way round. Take the second line from the first:
$$ \frac{\mathrm{d}}{\mathrm{d}t}\ln\frac{[\ce{B}]}{[\ce{A}]} = k\left([\ce{B}] - [\ce{A}]\right) = kD. $$
On the right stands the difference, and the difference does not change. So the logarithm of the quotient grows at a constant speed.
:::

::: law law:fad-two-partners (Two partners, neither in excess) {evidence=convention lean="none: the derivation is two derivatives"}
For $\ce{A + B -> P}$ with $r = k[\ce{A}][\ce{B}]$ and different starts,
$$ \ln\frac{[\ce{B}]}{[\ce{A}]} = \ln\frac{[\ce{B}]_0}{[\ce{A}]_0} + k\left([\ce{B}]_0 - [\ce{A}]_0\right)t. $$ {#eq:fad-two-partners}
:::

::: figure fig:fad-two-that-both-matter {fig=p4-02-two-that-both-matter width=1}
Left, A and B fall side by side, and the distance between them does not change. Right, the logarithm of their quotient is a straight line. Computed for 0.020 and 0.030 mol/L with $k$ = 0.50 L/(mol s).
:::

To get A itself, use $[\ce{B}] = [\ce{A}] + D$ and solve:
$$ [\ce{A}] = \frac{D}{\dfrac{[\ce{B}]_0}{[\ce{A}]_0}\,e^{kDt} - 1}. $$ {#eq:fad-scarce}

::: example ex:fad-unequal (A little more B)
A starts at 0.0200 mol/L and B at 0.0240, with $k$ = 0.50 L/(mol s). When is half of A gone?

*Exactly.* At this moment A has 0.0100 and B has 0.0140 mol/L. The quotient was 1.20 and is now 1.40. So $\ln(1.40/1.20) = 0.154$, and $kD = 0.50 \times 0.0040 = 0.0020$ 1/s. The time is $0.154/0.0020 = 77$ s.

*As if B were in excess:* $\ln 2/(k[\ce{B}]_0) = 0.693/0.0120 = 58$ s. That is far too short.

*As if both were equal:* $1/(k[\ce{A}]_0) = 1/0.0100 = 100$ s. Too long.

Neither of the two simple cards gives the answer. The truth lies between them, and it always does.
:::

## The two ends of the law {#sec:fad-two-ends}

A good law should give back what you knew before. Does this one?

*Much more B.* Then $D$ is nearly $[\ce{B}]_0$, and B hardly moves. The line says $\ln([\ce{A}]_0/[\ce{A}]) = k[\ce{B}]_0 t$, and this is the order one of @sec:one-partner-in-excess.

*Equal amounts.* Then $D = 0$, the quotient is 1 for ever, and the law says $0 = 0$. We have met this before: the law of the powers went silent at order one in the same way. Come close to it, and it gives $1/[\ce{A}] = 1/[\ce{A}]_0 + kt$. It is the order two of P2.

So one mixture slides from order two to order one when you add B. For the first half-life of A you can say it in one line. With $m = [\ce{B}]_0/[\ce{A}]_0$,
$$ k[\ce{B}]_0\,t_{1/2} = \frac{\ln(2 - 1/m)}{1 - 1/m}. $$ {#eq:fad-scarce-half}

| $m$ | 1 | 1.2 | 1.5 | 2 | 3 | 5 | 10 | 100 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $k[\ce{B}]_0\,t_{1/2}$ | 1 | 0.925 | 0.863 | 0.811 | 0.766 | 0.735 | 0.713 | 0.695 |
| second half-life over the first | 2 | 1.63 | 1.41 | 1.26 | 1.15 | 1.08 | 1.04 | 1.00 |

The first row runs from 1 down to 0.693 and never leaves this narrow lane. So for a quick guess take 0.8 over $k[\ce{B}]_0$. You are never wrong by more than 20 percent.

::: figure fig:fad-scarce-partner {fig=p4-02-scarce-partner width=1}
The scarce partner A with 1, 1.5, 3 and 100 times as much B. The time is counted in $1/(k[\ce{B}]_0)$. All curves begin with the same slope. With equal amounts the tail is long, because B gets scarce too.
:::

Now look at the last row and think of @sec:fad-half-lives. With 1.5 times as much B, the half-lives are as 1 to 1.41. The rule of the two halves says: order 3/2! It is wrong. The rate law has order one in A and one in B, and nothing in it has a three halves. The test of the half-lives is made for *one* substance that fades. With two, it is only fair when the other one stands still or falls in step.

::: pitfall pit:fad-half-order-from-a-mixture (An order that is only a mixture)
A smooth curve gives a smooth order between one and two for each mixture that is neither equal nor in excess. Before you believe a broken order, write down how much of each partner you put in. If it was "about the same", do the run again with an excess, or with exactly equal amounts.
:::

::: figure fig:fad-log-of-a-ratio {fig=p4-02-log-of-a-ratio width=0.9}
One run with 1.5 times as much B, tested in three ways. The logarithm of A bends, and one over A bends the other way. The logarithm of B over A is straight. Computed.
:::

## When one turn takes two of them {#sec:fad-two-for-one}

If the equation is $\ce{A + 2B -> P}$, B falls twice as fast. The difference that stands still is then $[\ce{B}] - 2[\ce{A}]$. The way is the same with one factor more, and the slope of the logarithm is $k([\ce{B}]_0 - 2[\ce{A}]_0)$. You do not need a new formula. Write down what each partner loses in one turn, look for the combination that does not change, and go on.

::: check chk:two-partners-that-both-matter
1. A starts at 0.010 and B at 0.014 mol/L. When A is at 0.002, where is B?
2. What do you put on the vertical axis for a run with two partners, neither in excess? What is the slope?
3. @fig:fad-check-mixture shows one run with two partners. Which one was scarce? How much larger was the other one at the start?
4. Someone mixes "exactly equal" amounts and is wrong by 2 percent. Does this spoil a plot of $1/[\ce{A}]$ for the first two half-lives?
:::

::: figure fig:fad-check-mixture {fig=p4-02-check-mixture width=0.8}
For the check question 3. Two partners that react one for one.
:::

You now have a law for one partner, a trick for two, and a law for two. It is time to stand in front of an unknown reaction and to choose.
