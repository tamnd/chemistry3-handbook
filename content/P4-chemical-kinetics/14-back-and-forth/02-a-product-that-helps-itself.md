---
title: A product that helps itself
---

A swing needs something that rises fast. Where does the speed come from? Most reactions that you know are fastest at the start, when there is most to react, and then they fade. In this section you meet one that starts slowly and gets faster and faster, until its fuel runs out.

## One makes two {#sec:osc-one-makes-two}

::: definition def:osc-autocatalysis (Autocatalysis) {lean="none: a definition, with nothing to prove"}
In **autocatalysis** a product of a reaction makes the same reaction faster. The simplest case is one step:
$$ \ce{A + B -> 2B}, \qquad r = k\,a\,b. $$ {#eq:osc-one-makes-two}
:::

Here $a$ and $b$ are the concentrations of A and B, and $r$ is the rate. A catalyst makes a reaction faster and is not used up (@def:cat-catalyst). B does this too. But it also comes out of the reaction, so there is more catalyst after each step.

::: figure fig:osc-one-makes-two {fig=p4-14-one-makes-two width=0.8}
One B goes in and two come out. Both can go in again.
:::

You have seen this before in another coat. In a chain that branches, one carrier makes two (@def:whl-branching). There the carriers were atoms that live for a tiny part of a second, and in the end the matter is gas and heat. Here B is a substance that stays. The arithmetic of the start is the same, and the end differs: the growth stops when A is used up.

Real cases are seldom one step. The usual form is a loop of two or three steps, and only the sum of them reads "B makes B". The definition asks only for the effect.

## A curve like a long S {#sec:osc-s-curve}

Let the vessel hold $a_0$ of A and a trace $b_0$ of B at the start. In each step one A goes and one B comes, so the sum $a + b = a_0 + b_0$ stays the same. We call it $c_0$. What does the curve of B look like?

At the start there is much fuel and little helper. The rate is small, because $b$ is small. As B grows, the rate grows. Later there is much helper and little fuel, and the rate falls again. Slow, steep, slow: a long S.

::: derivation der:osc-s-curve (The formula of the S) {lean="none: one integral with partial fractions"}
Put $a = c_0 - b$ into @eq:osc-one-makes-two:
$$ \frac{\mathrm{d}b}{\mathrm{d}t} = k\,b\,(c_0 - b). $$
Bring all $b$ to one side and split the fraction:
$$ \frac{1}{b\,(c_0-b)} = \frac{1}{c_0}\left(\frac1b + \frac1{c_0-b}\right). $$
Both parts have a logarithm as their integral, so
$$ \ln\frac{b}{c_0-b} - \ln\frac{b_0}{a_0} = k\,c_0\,t. $$
The left side has $b/a$, the helper for each unit of fuel. It grows by an exponential, without any bend:
$$ \frac{b}{a} = \frac{b_0}{a_0}\,\mathrm{e}^{k c_0 t}. $$ {#eq:osc-s-curve}
:::

That is worth a second look. The S-curve is an exponential in disguise. Plot $\ln(b/a)$ against the time, and a straight line stands there with the slope $k c_0$. This is the plot to make when you think that a product helps itself.

::: figure fig:osc-s-curve {fig=p4-14-s-curve width=1}
The part of A that has reacted, when a thousandth of B is there at the start. For comparison a decay of the first order, which is steepest at once. The time is in units of $1/(k a_0)$.
:::

## The steepest moment {#sec:osc-steepest}

When is the rate largest? The rate is $k$ times $a$ times $b$, and the sum of $a$ and $b$ is fixed. A product of two numbers with a fixed sum is largest when the two are equal: 5 times 5 is more than 4 times 6 and more than 1 times 9.

::: law law:osc-steepest (The steepest moment) {lean="none: a derivation of three lines stands beside it"}
The step $\ce{A + B -> 2B}$ is fastest when there is as much A as B. The rate is then $k c_0^2/4$. This happens at the time
$$ t_\mathrm{s} = \frac{\ln(a_0/b_0)}{k\,(a_0+b_0)}. $$ {#eq:osc-steepest}
:::

The time comes from @eq:osc-s-curve. At the steepest moment $b/a = 1$, so $\mathrm{e}^{kc_0t} = a_0/b_0$. Take the logarithm, and it stands there.

::: figure fig:osc-steepest {fig=p4-14-steepest-moment width=0.8}
The rate against the part that has reacted. The curve is a hill with its top in the middle. The dashed line is a reaction of the first order with the same highest rate: it can only go down.
:::

::: example ex:osc-s-curve (How long until something happens?)
A vessel has a thousandth as much B as A at the start. When is the rate largest, and how long does the steep part last?

*Units.* We take $1/(k a_0)$ as the unit of time, so $k a_0 = 1$ and $b_0/a_0 = 0.001$.

*The steepest moment.* @eq:osc-steepest gives $\ln(1000)/1.001 = 6.908/1.001 = 6.90$.

*The steep part.* Say that it runs from the moment when 10 percent of A has reacted to the moment when 90 percent has. At 10 percent $b/a$ = 0.101/0.900 = 0.112, and at 90 percent it is 0.901/0.100 = 9.01. The factor between them is 80, and its logarithm is 4.39. So the steep part lasts 4.39/1.001 = 4.38 units.

*Second way.* Count the factors at the start. While A is plentiful, B grows by the factor e in each unit. To get from 0.001 to about 1/2 it needs a factor of 500, and $\ln 500 = 6.2$. The fuel is not plentiful to the end, so it takes a little longer. That fits 6.9.
:::

What would you have to do to make it start earlier? Try it in @fig:osc-seed before you read on.

::: figure fig:osc-seed {fig=p4-14-seed-the-start width=1 interactive=seed-the-start}
Choose how much B is there at the start. The steep part keeps its shape and moves: for each factor of ten less B the wait gets longer by 2.3 units.
:::

::: pitfall pit:osc-nothing-happens (Nothing happens, so nothing is there)
An S-curve that starts from a trace looks dead for a long time. In @fig:osc-s-curve only 5 percent has reacted at the time 4, and at the time 7 it is more than half. Whoever looks once, says "no reaction" and adds more fuel, has done something foolish. In a laboratory a mixture with a hidden wait is a known danger, and Chapter 15 has a harmless one.
:::

## What else helps itself {#sec:osc-what-helps-itself}

::: figure fig:osc-fire {fig=p4-14-fire-gossip-and-clock width=1}
Three things that make more of themselves, and one that does not. The dots are three moments one after the other.
:::

A fire, a rumour and a yeast cell share the rule "the more there is, the faster it grows". All of them end for the same reason, too. The wood is burnt, everybody knows the rumour, the sugar is eaten. A candle is no such thing. It burns at an even pace, because the wick hands out the wax.

Does an S-curve prove that a product helps itself? No. A row of two plain steps, $\ce{A -> I -> P}$, has a slow start as well, because P must wait for I. Such rows are the subject of Chapter 4. How can you tell them apart? Do the experiment that asks the question: put a little product in at the start. If the product helps, the steep part comes much earlier. If it does not, nothing changes but the starting value.

::: check chk:a-product-that-helps-itself
1. @fig:osc-check-s-curve shows two flasks, each without and with a pinch of product at the start. In which flask does the product help itself?
2. A vessel has $b_0/a_0$ = 0.01, and its steepest moment is at 4.6 units. You want it at 9.2. How much B may there be?
3. A reaction of this kind starts with no B at all, not one molecule. What does the formula say, and what do you think happens in a real flask?
:::

::: figure fig:osc-check-s-curve {fig=p4-14-check-s-curve width=1}
For question 1. The product against the time in two flasks. In each flask one run has a pinch of product at the start. Invented curves.
:::
