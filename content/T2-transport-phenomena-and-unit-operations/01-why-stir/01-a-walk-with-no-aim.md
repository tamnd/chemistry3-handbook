---
title: A walk with no aim
---

A drop of water leaves a wet cloth as vapour. Follow one of its molecules through the air of the room.

## Fast, and going nowhere {#sec:stw-fast}

Water vapour at 25 °C has a mean speed of 592 m/s. That is faster than a passenger jet. After one second the molecule has a path of 592 m behind it.

But it did not fly straight. After about 0.13 µm it hit a molecule of the air and left in a new direction. It does so nearly five thousand million times in each second. We will get these numbers in @sec:stw-gas. The path is long and crooked, like a thread of half a kilometre in a tangle.

::: figure fig:stw-fast-and-going-nowhere {fig=t2-01-fast-and-going-nowhere width=1}
The path of one molecule of water vapour in air, for 400 flights, or about a tenth of a microsecond. Simulated with a fixed seed. The path is 50 µm long, and its end is a few micrometres from its start.
:::

How far is the end from the start after a full second? The answer of this section is: about 7 mm in the direction you care for. Of 592 m, 7 mm are left (@fig:stw-fast-and-going-nowhere). To see why, we need a coin and a long corridor.

## One coin, one step {#sec:stw-one-coin}

A walker stands in a corridor. Before each step he throws a coin. Heads is one step to the right, tails is one step to the left. All steps have the same length. The coin has no memory, and the walker has no aim.

::: definition def:stw-random-walk (Random walk) {lean="none: a definition"}
A **random walk** is a row of steps in which chance decides the direction of each step anew. In the simplest one all steps have the same length $\ell$, and left and right have the same chance.
:::

::: figure fig:stw-coin-walk {fig=t2-01-coin-walk width=1 interactive=stw-coin-walk}
Ten walkers with ten coins, 20 steps each, drawn side by side. Time runs upwards. Simulated with a fixed seed. On screen a slider adds step after step.
:::

Look at the ten walks in @fig:stw-coin-walk. Can you say where a walker will be after 20 steps? Nobody can. Some end on the left, some on the right, one or two near the start. But can you say something about all ten together? Yes, two things. The middle of the crowd stays where it was, because left and right are equal. And the crowd gets wider.

One step to the right does not make the next step to the left more likely. The coin does not know that it owes you a tail. Many people expect such a balance, and it is wrong for coins and for molecules.

## The crowd gets wider {#sec:stw-crowd}

How wide? Take a crowd of many walkers. They start at the same place, and each has his own coin. After 4 steps the crowd looks like a small heap. After 16 steps it is a wider heap, and after 64 steps a wider one still.

::: figure fig:stw-crowd-after-steps {fig=t2-01-crowd-after-steps width=1}
Where the walkers are after 4, 16 and 64 steps. Counted from all ways of the coins, not simulated. Four times the steps make the heap twice as wide, and half as high.
:::

@fig:stw-crowd-after-steps has a rule in it. From 4 to 16 steps the number of steps is four times as large, and the width doubles. From 16 to 64 it is the same again. So the width does not grow like the number of steps. It grows like its square root.

We need a number for the width. The mean of the places is no use, since it stays zero. So take the *square* of each place, which is never negative, and then the mean of all squares. The root of this mean is the **typical distance** of the walkers from the start. You know it from F3 as the standard deviation.

## Why a square root? {#sec:stw-squares}

::: theorem thm:stw-square-root (The root of the steps) {lean="none: the text proves it by adding squares, and a formal statement comes with the volume's Lean file"}
Walkers take $N$ steps of the length $\ell$, and left and right have the same chance at each step. Then the mean of the places is zero, and the mean of the squares of the places is
$$ \langle x^2\rangle = N\ell^2 . $$ {#eq:stw-mean-square}
So the typical distance from the start is $\sqrt{\langle x^2\rangle} = \sqrt N\,\ell$.
:::

The proof needs only a picture with squares. Say a walker is at the place $x$, and he takes one more step. With heads the new square is $(x+\ell)^2 = x^2 + 2x\ell + \ell^2$. With tails it is $(x-\ell)^2 = x^2 - 2x\ell + \ell^2$. Both have the same chance, so take their mean:
$$ \tfrac12(x+\ell)^2 + \tfrac12(x-\ell)^2 = x^2 + \ell^2 . $$

The term $2x\ell$ comes once with plus and once with minus, and it drops out (@fig:stw-squares-add-up). So each step adds $\ell^2$ to the mean square. It does not matter where the walker stands, or how he got there. After $N$ steps from zero the mean square is $N\ell^2$. This is all.

::: figure fig:stw-squares-add-up {fig=t2-01-squares-add-up width=1}
One step to the right makes the square grow by two strips and a corner. One step to the left takes the two strips away and adds a corner. In the mean only the corner stays.
:::

The strips are what a walker with an aim would collect. If each step went to the right, the place would be $N\ell$, and the strips would all add. Without an aim they cancel, and only the small corners are left. That is why a fast molecule gets nowhere.

::: figure fig:stw-width-against-root {fig=t2-01-width-against-root width=1}
The typical distance of a simulated crowd of 400 walkers against the square root of the number of steps. The line is the theorem.
:::

::: example ex:stw-ten-thousand-steps (Ten thousand steps)
A walker takes $N = \qty{10000}{}$ steps. How far does he get?
$$ \sqrt N = \sqrt{\qty{10000}{}} = \qty{100}{}. $$
The typical distance is 100 steps. About 68 % of the walkers are within 100 steps of the start, and about 95 % within 200. The walkers with an aim are 10,000 steps away.

*Look back.* To get twice as far, the crowd needs not twice but four times the steps. For ten times as far it needs a hundred times the steps.
:::

One more thing hides in @fig:stw-crowd-after-steps. The heaps have the shape of a bell. This is no accident: a sum of many small accidents gives a bell (@sec:sca-not-a-bell shows when it does not). For the walk you can count it yourself with four steps in @exr:stw-four-steps-and-the-bell.

::: figure fig:stw-check-which-crowd {fig=t2-01-check-which-crowd width=1}
For the check questions. Three crowds that started at zero. All have the same length of a step.
:::

::: check chk:a-walk-with-no-aim
1. The crowds of @fig:stw-check-which-crowd took 25, 100 and 400 steps. Which is which? What are their typical distances?
2. A walker is 30 steps to the right of the start. Is his next step more likely to go left?
3. One crowd takes 900 steps of 1 mm. Another takes 100 steps of 3 mm. Which one is wider?
:::
