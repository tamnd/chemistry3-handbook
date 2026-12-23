---
title: A chain that branches
---

Up to now each step of a turn had one carrier on the left and one on the right. So the starts bring carriers, the ends take them away, and the number settles. What if a step gives *two* for one, as in @fig:whl-branch?

::: figure fig:whl-branch {fig=p4-10-one-becomes-two width=0.8}
An invented step: a carrier X meets a molecule A and two carriers fly away. The number goes up by one.
:::

::: definition def:whl-branching (Chain branching) {lean="none: a definition, with nothing to prove"}
In a step of **chain branching** more carriers come out than go in.
:::

From one you get two, from two you get four, then eight. After twenty rounds there are a million. @fig:whl-tree puts this beside a common chain. The law of a family tree is not the law of a line.

::: figure fig:whl-tree {fig=p4-10-tree-against-line width=1}
Four rounds. Left, a chain that only turns: one carrier stays one. Right, a chain that branches in each round: 1, 2, 4, 8, 16.
:::

But each carrier can also find its end. So it is a race. Do more carriers come from branches, or do more go in ends? Count both for one carrier and one unit of time, and take the difference. Call it $\varphi$ (say *fee*). It is the number of branches minus the number of ends.

## The race {#sec:whl-race}

::: law law:whl-growth (Growth of the carriers) {lean="none: a model with constant numbers"}
Let the starts give $\sigma$ (say *sigma*) carriers in each unit of time, and let each carrier add $\varphi$ to the number in this time. Then
$$ \frac{\mathrm{d}n}{\mathrm{d}t} = \sigma + \varphi n, \qquad n = \frac{\sigma}{\varphi}\left(e^{\varphi t} - 1\right). $$ {#eq:whl-growth}
:::

Here $\sigma$ counts carriers and not starts: a start that gives two carriers counts as two.

One letter decides all, and it is $\varphi$. If $\varphi$ is negative, the exponential fades, and $n$ settles at $\sigma/|\varphi|$. This is the old steady state. If $\varphi$ is positive, there is no level at all. And the change from the first case to the second does not need much.

::: example ex:whl-growth (Five differences)
One carrier is born in each unit of time. How many are there after 10, 20 and 50 units?

| $\varphi$ | $n$ at 10 | $n$ at 20 | $n$ at 50 |
| --- | --- | --- | --- |
| −1 | 1.0 | 1.0 | 1.0 |
| −0.1 | 6.3 | 8.6 | 9.9 |
| 0 | 10 | 20 | 50 |
| 0.1 | 17 | 64 | 1474 |
| 1 | 22,025 | 490 million | 5 × 10²¹ |

*Look at the second and the fourth line.* At time 10 they are 6 and 17, and you might take them for the same kind of thing. At time 50 one is at rest at 10, and the other has gone past a thousand and will never rest. Between them is a small change of $\varphi$ through zero.
:::

In @fig:whl-runaway the same five lines run side by side.

::: figure fig:whl-runaway {fig=p4-10-steady-or-runaway width=1}
The number of carriers for the five values of $\varphi$. The axis goes up in factors of ten, so a straight climb is an exponential. Two lines bend to a level, and two do not.
:::

In a real gas nothing grows without end. The substance is used up, and before that it gets hot, and heat makes every step faster. A chain that branches and wins is an *explosion*. All of it can be over before anybody has seen a beginning.

Take a moment with @fig:whl-dial. Turn the two numbers and look for the place where the level jumps away.

::: figure fig:whl-dial {fig=p4-10-difference-dial width=1 interactive=difference-dial}
Branches and ends for each carrier. Three settings: ends win by far, ends win by a little, branches win by a little. In the reader you set both numbers.
:::

You will notice something. A little below zero the level gets higher and higher: at $\varphi$ = −0.1 it is 10, at −0.01 it is 100, at −0.001 it is 1000. A quiet reaction and a runaway do not look alike from far away. But close to the border, the quiet one gives hardly a warning.

## A border on a map {#sec:whl-border}

Now make $\varphi$ depend on the pressure. This is a model with invented gases A and B, but its three parts are real ideas. @fig:whl-walls shows two of them.

- *Branches* need a meeting with A. Twice the pressure, twice as many: $\beta p$.
- *Ends at the wall.* In a thin gas a carrier flies to the wall without a meeting. In a dense gas it is pushed about and takes long to get there: $\omega/p$.
- *Ends with a partner.* In a dense gas a carrier can stick to a molecule, if a third one takes the energy away. This needs three at one place: $\tau p^2$.

Together
$$ \varphi = \beta p - \frac{\omega}{p} - \tau p^2. $$ {#eq:whl-two-walls}

::: figure fig:whl-walls {fig=p4-10-walls-and-partners width=1}
Two ways to end. Left, a thin gas: the carrier finds the wall. Right, a dense gas: it finds two partners at once. Between the two it finds mostly A, and branches.
:::

What does this mean for the pressure? If it is low, the wall wins. If it is high, the partners win. *In the middle the branches can win.* So there are two borders and not one, and @fig:whl-map shows them. Go from left to right at one value of $\beta$: quiet, runaway, quiet again. More gas makes it calm. If somebody told you this without the model, would you believe it?

::: figure fig:whl-map {fig=p4-10-two-walls width=0.8}
The map of the invented gases A and B, from @eq:whl-two-walls with $\omega$ = 4 and $\tau$ = 1. Both axes have no unit. Above the line the chain runs away.
:::

Nobody did at first.

## The story of the limits {#sec:whl-story}

Phosphorus glows in the dark in air. In the eighteenth century people noticed that it does not glow in pure oxygen, and that it stops when the oxygen gets too little [@nobelchemistry1956]. In 1926 Yulii Khariton and Zinaida Valta in Leningrad looked at this again, and found a sharp border. Below it, nothing. Above it, the glow.

Max Bodenstein, now the first man of the subject, said that this *must be wrong* [@nobelchemistry1956]. At that time nobody could see how a rate jumps from nothing to a flame. It was the same Bodenstein whose table of 1907 opened this chapter.

Nikolai Semenov, the head of the laboratory in Leningrad, did not give up. He did the work again and found the border again, and a second one at high pressure. The reason came from an idea of Christiansen and Hendrik Kramers from 1923, which they had not followed: a step can give two carriers for one. The border is the place where $\varphi$ goes through zero. In Oxford, Cyril Hinshelwood found a second border too, with hydrogen and oxygen, and he saw its reason: the end with a third partner [@semenov1956, page 492]. In 1956 Semenov and Hinshelwood had the Nobel Prize together. @fig:whl-limits puts the years in a line.

::: figure fig:whl-limits {fig=p4-10-story-of-the-limits width=1}
From a glow to a border. Sources: the speech at the Nobel ceremony [@nobelchemistry1956] and the lecture of Semenov [@semenov1956].
:::

Semenov said in his lecture that the same thought holds for a chain with atomic nuclei [@semenov1956, page 492]. There the carriers are neutrons, and the same letter $\varphi$ stands between a power station and a bomb. S13 has that story.

We give no number of a limit here, and no pressure and no mixture. You do not need them to understand the border, and a number from a book would not keep you safe. A real gas has another wall and another history. **Never try to find a limit yourself.**

::: check chk:a-chain-that-branches
1. A chain has 5 branches and 5.2 ends for each carrier in a second, and 40 carriers are born in a second. Where does the number settle?
2. In @fig:whl-runaway, how do you see from the axis that a line is an exponential?
3. A vessel is made wider, and the gas and its pressure stay the same. Which term of @eq:whl-two-walls changes, and in which direction does the border move?
4. Go up at $p$ = 2 in @fig:whl-map. At which $\beta$ do you cross the border?
:::
