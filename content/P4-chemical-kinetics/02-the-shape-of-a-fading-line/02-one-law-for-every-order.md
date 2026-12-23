---
title: One law for every order
---

P2 has a card with three lines on it: $c$ falls on a line for order zero, $\ln c$ for order one, and $1/c$ grows on a line for order two. Three orders, three formulas, three half-lives to learn. Now a run of order one half comes along, and then one of order three halves. Do you want two more lines on the card? And two more after those?

Look at the three once more. $c$, $\ln c$, $1/c$. Two of them are powers of $c$: the first power, and the power minus one. The third one looks like a stranger. Let us ask one question for all of them. *Which power of $c$ falls or grows on a straight line?*

::: definition def:fad-integrated-rate-law (Integrated rate law) {lean="none: a definition, with nothing to prove"}
A rate law says how fast a substance goes at each concentration. Its **integrated rate law** says how much of the substance is there at each time. The first one is about a slope, the second one about the curve.
:::

A film of a reaction shows you the curve. So the integrated law is the one that you can lay on your points.

## The power that makes a line {#sec:fad-the-power}

::: derivation der:fad-any-order (The power that grows at a constant speed) {lean="none: the chain rule in one line"}
Let one substance fade with the order $n$, so $\mathrm{d}c/\mathrm{d}t = -kc^n$. Take some power of it, $c^p$. By the chain rule its speed is
$$ \frac{\mathrm{d}(c^p)}{\mathrm{d}t} = p\,c^{p-1}\,\frac{\mathrm{d}c}{\mathrm{d}t} = -p\,k\,c^{p-1+n}. $$
This is constant in only one case: when the power on the right is zero, so $p = 1 - n$. Then every $c$ drops out,
$$ \frac{\mathrm{d}(c^{1-n})}{\mathrm{d}t} = (n - 1)\,k, $$
and a thing with a constant speed runs on a straight line.
:::

::: law law:fad-any-order (One law for every order) {evidence=lab:fad-emptying-bottle lean="none: the derivation is one line of calculus"}
A substance that goes away with $r = kc^n$ follows, for each order $n$ except one,
$$ c^{1-n} = c_0^{1-n} + (n - 1)\,kt. $$ {#eq:fad-any-order}
For $n = 1$ the law is $\ln c = \ln c_0 - kt$.
:::

Test it on what you know. For $n = 0$ it says $c = c_0 - kt$. For $n = 2$ it says $1/c = 1/c_0 + kt$. And the two new ones come for free. For $n = \tfrac{1}{2}$ the *root* of $c$ falls on a line, $\sqrt{c} = \sqrt{c_0} - \tfrac{1}{2}kt$. For $n = \tfrac{3}{2}$ one over the root grows on one.

::: figure fig:fad-each-its-own-line {fig=p4-02-each-its-own-line width=1}
The four curves of the opening, each in its own view. The view is always the power $1 - n$, and for order one it is the logarithm. Computed.
:::

And the stranger? Put $n = 1$ into the law. The power is zero, each side is 1, and the law says $1 = 1$. That is true and of no use. But come close to one. Take $n = 1.01$ with $c_0 = k = t = 1$. The law gives $c = 1.01^{-100} = 0.3697$. The logarithm gives $e^{-1} = 0.3679$. With $n = 1.001$ you get 0.3681. So order one is no stranger. It stands in its place between its neighbours, and the curve of the logarithm is what all the powers turn into on the way.

One warning about $k$. In this chapter it always belongs to an equation with *one* A on the left. If you write 2 A, the counter turns half as fast, and your $k$ is a half of ours (@sec:rat-two-equations).

::: figure fig:fad-order-dial {fig=p4-02-order-dial width=1 interactive=order-dial}
One start, one half-life, and a dial for the order. Turn it from 0 to 3. The first half of the curve hardly moves. The second half goes from "all gone" to "it never ends".
:::

## Some curves end {#sec:fad-some-curves-end}

Turn the dial below one and something happens at the foot of the curve: it *reaches* zero. When $n$ is less than one, the power $1 - n$ is positive, and a line that falls comes down to zero at some time. From @eq:fad-any-order this time is
$$ t_\mathrm{end} = \frac{c_0^{1-n}}{(1 - n)\,k}. $$ {#eq:fad-end}
For order zero this is two half-lives, and for order one half it is 3.4 of them. For order one and for all orders above it there is no end.

::: figure fig:fad-some-curves-end {fig=p4-02-some-curves-end width=0.9}
How long until a tenth is left, and until a hundredth, counted in half-lives, for six orders. Order two needs 99 half-lives for a hundredth. For order three it would be 3333, far outside the picture.
:::

Does any substance really end? No. @sec:fad-two-zeros told you why: a law of order one half holds only as long as nothing else gets in its way, and near zero something always does. But a bottle of water can end. We come to it in a moment.

## Two halves tell the order {#sec:fad-half-lives}

P2 told you to look at the half-lives. They get shorter for order zero, stay for order one, and double for order two. Can a pair of half-lives give you more than this? Put $c = c_0/2$ into the law.

::: law law:fad-half-lives (The half-life and the start) {evidence=lab:fad-three-points lean="none: put one half into the law"}
For each order except one,
$$ t_{1/2} = \frac{2^{n-1} - 1}{(n - 1)\,k\,c_0^{\,n-1}}. $$ {#eq:fad-half-life}
So the second half-life is $2^{n-1}$ times the first, for every order, and with that
$$ n = 1 + \log_2\frac{t_\mathrm{second}}{t_\mathrm{first}}. $$ {#eq:fad-order-from-halves}
:::

The constant falls out of the ratio, and so does the start. You do not even need the unit of your signal.

| Order $n$ | What runs on a line | $k\,c_0^{n-1}\,t_{1/2}$ | Second half-life over the first | Until all is gone |
| --- | --- | --- | --- | --- |
| 0 | $c$ | 0.500 | 0.5 | 2.0 half-lives |
| ½ | $\sqrt{c}$ | 0.586 | 0.71 | 3.4 half-lives |
| 1 | $\ln c$ | 0.693 | 1 | never |
| 3/2 | $1/\sqrt{c}$ | 0.828 | 1.41 | never |
| 2 | $1/c$ | 1.000 | 2 | never |
| 3 | $1/c^2$ | 1.500 | 4 | never |

::: figure fig:fad-half-lives-as-steps {fig=p4-02-half-lives-as-steps width=1}
Four stairs. Each step down takes a half of what is left, and its length is the time that it needs. The steps get shorter, stay equal or get longer, always by the same factor.
:::

::: example ex:fad-order-from-half-lives (An order that is no whole number)
A signal falls from 80 to 40 units in 12.0 minutes, and from 40 to 20 in the next 17.2. What is the order?

The ratio is $17.2/12.0 = 1.43$. Its logarithm to the base two is $\ln 1.43/\ln 2 = 0.52$, so $n = 1.52$. That is close to 3/2.

*How sure is this?* Say that you can read each of the two times to 3 percent. Then the ratio is good to $\sqrt{2} \times 3 = 4.2$ percent, and the order to $0.042/\ln 2 = 0.06$. So it is $1.52 \pm 0.06$. Order one is far outside, and so is order two.
:::

Keep the little rule of this example. *Each percent in the half-lives costs 0.02 in the order.* With times that are good to 10 percent you know the order to 0.2. This is enough to tell one from two, and not enough to tell one from three halves with a quiet mind.

::: figure fig:fad-ratio-against-order {fig=p4-02-ratio-against-order width=0.9}
From the ratio of two half-lives to the order. The band is what an error of 3 percent in each half-life does. The three dots are orders that people often find.
:::

The gas of 1921 can stand for a test. In run 26 of Chapter 1 the first three half-lives of what is left are 7.5, 7.6 and 7.8 minutes. The two ratios give the orders 1.02 and 1.04. Order one, as the authors said.

::: pitfall pit:fad-second-half-of-what (The second half-life begins at a half)
The second half-life is the time from 50 to 25 percent, and not the time from the start to 25. Somebody who divides 29.2 by 12.0 in our example gets an order of 2.3. And the signal must go to zero when the substance is gone. If a dirty cell leaves 5 units at the end, take them away first (@sec:rat-end).
:::

## The unit knows the order {#sec:fad-unit-of-k}

A rate has the unit mol/(L s), whatever its law. So $k = r/c^n$ must carry the rest, and the rest is $(\mathrm{mol/L})^{1-n}/\mathrm{s}$. For order one no mole is left in it, only 1/s. For order two it is L/(mol s). When you find a constant in a table with $\mathrm{L^{1/2}\,mol^{-1/2}\,s^{-1}}$, you know the order without a look at the law: $1 - n = -\tfrac{1}{2}$, so $n = \tfrac{3}{2}$.

::: figure fig:fad-unit-of-k {fig=p4-02-unit-of-k width=0.9}
The unit of $k$ for five orders. Each half step in the order takes a root of a concentration out of the unit.
:::

This also means that you may not compare two constants of different orders. "0.5 per second is larger than 0.2 L/(mol s)" says nothing, just as "5 metres are more than 3 hours" says nothing. Compare the half-lives at the same start, or the rates at the same concentration.

## A bottle of order one half {#sec:fad-bottle}

Now the water. Did you write down your guess?

Why does the water run fast at first and then slower? The water above pushes the water at the hole. Think of a small bit of water that goes from the surface, at the height $h$ above the hole, to the hole itself. It ends with the same energy as a drop that fell through $h$: $\tfrac{1}{2}mv^2 = mgh$. So it leaves with $v = \sqrt{2gh}$. The speed goes with the *root* of the height.

::: derivation der:fad-bottle (The height in a bottle with a hole) {lean="none: a balance of volumes and one power of the height"}
The hole has the area $a$. The jet gets narrower just outside it, so only a part $f$ of the area counts, for a sharp hole about 0.6. In a short time $\mathrm{d}t$ the volume $f\,a\sqrt{2gh}\,\mathrm{d}t$ leaves. In the bottle, with the area $A$, the surface falls by $\mathrm{d}h$, and the two volumes are the same:
$$ \frac{\mathrm{d}h}{\mathrm{d}t} = -\frac{f\,a}{A}\sqrt{2g}\;h^{1/2} = -k\,h^{1/2}. $$ {#eq:fad-bottle}
This is @eq:fad-any-order with $n = \tfrac{1}{2}$, so $\sqrt{h} = \sqrt{h_0} - \tfrac{1}{2}kt$.
:::

The root falls on a line and reaches zero at the time $T$. After half of this time the root is a half of what it was. And the height itself? It is a *quarter*. This is the answer to the prediction. If you said a half, you thought of order zero.

::: figure fig:fad-three-views-tank-and-gas {fig=p4-02-three-views-tank-and-gas width=1}
Above, the bottle at five equal steps of time: the drops of the level get smaller, and the last bit goes slowly. Below, the height and its root. After half of the time a quarter of the height is left. Computed for an ideal bottle.
:::

Is this chemistry? No molecule breaks up here, and nobody would look for half a molecule in the bottle. That is the point. An order says how a speed depends on an amount. It does not say *why*. The bottle gets its one half from falling water. A gas whose molecules split in two on a metal can get the same one half from something quite different, and in Chapter 10 a chain of steps will give us three halves. From the curve alone you could not tell the bottle from the gas.

::: check chk:one-law-for-every-order
1. For order three, which power of $c$ runs on a line, and does it go up or down?
2. A substance halves in 40 s and then in 28 s. What is the order? What will the third half-life be?
3. A constant has the unit $\mathrm{L^2\,mol^{-2}\,s^{-1}}$. What is the order?
4. @fig:fad-check-two-half-lives shows three runs with their first two half-lives. Put them in the order of $n$, and give each $n$.
5. A bottle needs 10 minutes to run empty from a full start. How long does it need when you fill it only to a quarter of the height?
:::

::: figure fig:fad-check-two-half-lives {fig=p4-02-check-two-half-lives width=1}
For the check question 4. Three runs, each with the marks at a half and at a quarter.
:::

All this was about *one* substance that fades. But most reactions need two partners, and then two things fall at the same time. How do you keep one of them still?
