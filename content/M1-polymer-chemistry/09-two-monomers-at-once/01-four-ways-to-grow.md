---
title: Four Ways to Grow
---

A chain that grows has one place where things happen: its end. In Chapter 7 the end had no choice. There was one monomer, and the only question was *when*. Now there are two monomers, and at each step there is a question of *which*.

## Who stands at the end? {#sec:cop-who-stands}

::: figure fig:cop-four-steps {fig=m1-09-four-growth-steps width=1}
Two ends and two monomers make four growth steps. The ring with the dot is the electron without a partner. After each step it sits at the new unit.
:::

Think of a dance hall. The one who came in last stands at the door and says who comes in next. As soon as the next one is in, *he* stands at the door. Whoever was there before has nothing to say any more.

So it is with the chain. If the last unit is an A, we call it an end A, and if it is a B, an end B. An end A can take an A or a B. An end B can take a B or an A. These are four steps, and each has its own rate constant (@fig:cop-four-steps):

$$ \begin{aligned} \text{end A} + \text{A} &\rightarrow \text{end A} & & k_{11} \\ \text{end A} + \text{B} &\rightarrow \text{end B} & & k_{12} \\ \text{end B} + \text{B} &\rightarrow \text{end B} & & k_{22} \\ \text{end B} + \text{A} &\rightarrow \text{end A} & & k_{21} \end{aligned} $$

The first number tells who stands at the end, and the second one who comes in. A is monomer 1 and B is monomer 2. The names are only labels, but do not change them in the middle of a sum.

We have made one simple assumption: only the *last* unit counts. What stands behind it does not matter. This is the picture that everybody begins with, and for many pairs it is good enough. In @sec:cop-one-unit-back you meet a pair for which it is not.

::: definition def:cop-copolymer (Copolymer) {lean="none: a word for a material"}
A **copolymer** is a polymer whose chains are built from more than one kind of monomer. Both kinds of units sit in the same chain.
:::

The name of such a plastic has a small "co" in it, as in poly(styrene-*co*-methyl methacrylate). The "co" says that both are in the chain. It says nothing about the order [@wikipediacopolymer2026]. How much of each, and in which order? These are the two questions of the chapter.

## Two numbers instead of four {#sec:cop-two-numbers}

Four constants are many. But for the question *which one comes next* we do not need to know how fast an end is. We only need to know how it divides its favours. An end A that is slow with both and an end A that is quick with both build the same chain, if they choose in the same way.

::: definition def:cop-reactivity-ratio (Reactivity ratio) {lean="none: a name for a quotient of two measured constants"}
The **reactivity ratio** of an end tells how many times faster it takes its own monomer than the other one, when both are there in equal amounts:
$$ r_1 = \frac{k_{11}}{k_{12}} , \qquad r_2 = \frac{k_{22}}{k_{21}} . $$
:::

Own kind on top, other kind below. That holds for both. So $r_1 = 4$ means: at equal amounts the end A takes four A for each B. And $r_2 = 1/4$ means: at equal amounts the end B takes one B for each four A.

These two are the ratios of our model pair. Read them once more. Both sentences end with four A for one B. This is why the first chains of the opening have four A for one B. The puzzle of the *first* chains is solved, before we have written any equation.

::: figure fig:cop-what-a-ratio-means {fig=m1-09-what-a-ratio-means width=1}
What an end A does at equal amounts, for four values of its ratio. The parts are $r_1/(r_1 + 1)$.
:::

Three values are worth keeping in your head (@fig:cop-what-a-ratio-means).

- $r_1 = 0$. The end A *never* takes another A. It can only take B.
- $r_1 = 1$. The end A makes no difference between the two. It takes what comes.
- $r_1 = 10$. The end A takes its own kind in 91 of 100 cases. It rarely lets a B in.

Most real ratios lie between 0 and 1. The end is then a little more ready for the other kind than for its own.

## Turn the wheel {#sec:cop-turn-the-wheel}

The amounts count too. If there is hardly any A in the flask, even an end with $r_1 = 4$ will mostly take B, because it meets little else. How often an end takes something is the *constant times the amount*. Call $f_1$ the share of monomer 1 in the mixture, and $f_2 = 1 - f_1$ the share of monomer 2. Then for an end A

$$ \text{chance of A} = \frac{r_1 f_1}{r_1 f_1 + f_2} , $$ {#eq:cop-chance-a}

and for an end B

$$ \text{chance of A} = \frac{f_1}{f_1 + r_2 f_2} . $$ {#eq:cop-chance-b}

You can picture each of them as a wheel of fortune with two parts. The chain has two wheels, and the end tells which one is turned.

::: figure fig:cop-which-goes-next {fig=m1-09-which-goes-next width=1 interactive=which-goes-next}
A pair with $r_1 = r_2 = 0.1$ at equal amounts. If the end is A, B comes in 91 of 100 cases. If the end is B, A does. In the moving figure you add one unit after the other, for three model pairs.
:::

Play with @fig:cop-which-goes-next for a moment, or do it on paper with a die. For the pair 0.1 and 0.1 the two wheels are far from equal, and after nearly every step the other wheel is used. For our model pair 4 and 1/4 the two wheels are *the same*: 80 of 100 for A, whoever stands at the end. This is a special case, and we will see later what is special about it.

::: check chk:cop-which-end
::: figure fig:cop-check-which-end {fig=m1-09-check-which-end width=1}
The end of a chain, and what floats around it.
:::

In @fig:cop-check-which-end the end is A with $r_1 = 3$. Around it are two A and six B.

1. Which one is more likely to come next?
2. How likely is it?
3. Now a B has come in. Can you still say how likely the next A is?
:::

A chain makes this choice again and again, a thousand times in a second. For one step you can only give a chance. For a thousand steps chance turns into a number that you can trust. This number comes next.
