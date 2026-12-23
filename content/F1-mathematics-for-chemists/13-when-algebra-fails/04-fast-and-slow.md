---
title: Fast and slow
---

Take a substance that falls apart fast, with a rate constant of 100 per second. After a tenth of a second nearly nothing of it is left. You want to follow it in steps, as in @sec:step-through-time, and you do not need many digits. So you choose a step of 0.030 s. It looks short enough.

::: example ex:num-stiff (A decay that grows)
In one step the share $100 \times 0.030 = 3$ of what is there disappears. That is three times as much as there is. So a step multiplies by $1 - 3 = -2$. Start with 1 and do four steps before you read on.

$$ 1 \to -2 \to 4 \to -8 \to 16 $$

The substance should be gone. In your table there is sixteen times as much of it as at the start, and one step ago there was minus eight.
:::

You made no mistake in the arithmetic, and the rule is right too. @fig:num-blow-up shows the walk beside the true curve.

::: figure fig:num-blow-up {fig=f1-13-blow-up width=1}
A decay with $k = 100$ per second in steps of 0.030 s. The first step follows the steep slope of the start far below zero. There the slope points up, and the next step throws you over the top.
:::

## How long may a step be? {#sec:num-how-long}

::: derivation der:num-stable (The factor of one step) {lean="none: two lines of algebra and a statement about the powers of a number"}
For the rule $\mathrm{d}y/\mathrm{d}t = -ky$, a step of the method of Euler gives
$$ y_\text{new} = y - k\,\Delta t\,y = (1 - k\,\Delta t)\,y. $$ {#eq:num-forward-factor}
So $n$ steps multiply the start by $(1 - k\,\Delta t)^n$. This dies out only if the number in the bracket lies between $-1$ and 1. It is always smaller than 1. It is larger than $-1$ as long as
$$ k\,\Delta t < 2. $$ {#eq:num-stable}
If you also want no jumps over zero, the bracket may not be negative, and then $k\,\Delta t$ may be at most 1.
:::

For $k = 100$ per second the limit is 0.020 s. Below it there are errors, and they get smaller when you shorten the step. Above it there is no error that you could give a size to, because it grows with each step. @fig:num-three-steps shows one case below 1, one between 1 and 2, and one above 2.

::: figure fig:num-three-steps {fig=f1-13-three-steps width=1 interactive=step-too-long}
The same decay with three lengths of the step. With $k\,\Delta t = 0.5$ the walk comes down a little too low. With 1.5 it swings and comes to rest. With 3 it leaves the picture.
:::

That does not look like a great problem. A process that is over in a tenth of a second needs steps of a hundredth, so ten or twenty steps will do. Who would want to follow it for longer?

## The fast one is gone, and still it rules {#sec:num-still-rules}

You would, if something slow stands beside it. Let A turn slowly into R, and let R turn fast into P. The first rate constant is 0.10 per second and the second is 100 per second. Many reactions in flames and in the air have such an R. It is made slowly and is used up almost at once, so there is never much of it.

You can say what will happen. For a few hundredths of a second R collects. Then as much of it is lost as is made: $100\,\mathrm{R} = 0.10\,\mathrm{A}$. From then on R is a thousandth of A, and it follows A down over the next minute. The slow first step is the gate, as in @sec:fas-gate, and all the rest waits for it.

So you want to look at one minute, in steps of a second or so. But a step must be shorter than 0.020 s, or R explodes. The left part of @fig:num-stiff-pair shows it for a step of 0.025 s.

::: figure fig:num-stiff-pair {fig=f1-13-stiff-pair width=1}
The amount of R, in thousandths of the A at the start. Left: the first 0.2 s, with forward steps of 0.025 s. Right: 20 s, with the backward steps of the next section, each of them 1 s long. The black curves are the formula.
:::

After one second, or 40 of these steps, A stands at 0.905, which is right to three digits. For R the table says $-11{,}068$.

Could you not take short steps at the start and longer ones later, when R has come to rest? No. R does come to rest, but your step does not know it. Suppose R is off by a millionth. A step of 0.025 s multiplies this small error by $1 - 2.5 = -1.5$. After ten steps it is 58 times as large, and after a hundred steps it is larger by a factor of $4 \times 10^{17}$. The fast process has long been over, and it still dictates the length of the step. For one minute you need at least $60/0.020 = 3000$ steps, to follow a curve that you could draw with one movement of the hand.

Such a set of rates is called a **stiff equation**. Something in it is fast, something in it is slow, and you want to follow the slow one. The name is in a paper of 1952 by Curtiss and Hirschfelder [@curtiss1952], who worked in the department of chemistry in Madison, Wisconsin. Their example was a free radical that is made and destroyed so rapidly that the two rates almost cancel. The paper was sent to the journal by Farrington Daniels, the same Daniels who measured the nitrogen pentoxide of @sec:step-through-time 31 years earlier.

How far apart can the times lie? @fig:num-hare-and-tortoise shows the lifetimes in one set of reactions, the one that removes propene from the air.

::: figure fig:num-hare-and-tortoise {fig=f1-13-hare-and-tortoise width=1}
How long different substances last in the chemistry of propene in the air. The scale goes in equal factors. Data: [@rastigejev2007].
:::

An OH radical lasts for seconds, and carbon monoxide lasts for weeks. A week has 604,800 seconds. With steps that are short enough for OH you would need some hundred thousand of them for one week, and that for every place on the map. A model of the air has hundreds of substances and thousands of places. This is why chemists had to find a better step.

## Ask the end of the step {#sec:num-backward-step}

The forward step reads the slope at its start and trusts it for too long. The slope says "down, and fast", and the step runs through the floor. What if you take the slope at the *end* of the step? At the end there is less of the substance, so the slope is flatter. It can never lead below zero, because at zero there is no slope left. @fig:num-backward compares the two.

::: figure fig:num-backward {fig=f1-13-backward width=1}
One step with $k\,\Delta t = 1.5$, done in two ways. The backward step has the slope that belongs to the place where it lands.
:::

The difficulty is plain. You do not know the end yet, so how can you know the slope there? Call the end $y_\text{new}$ and write down what you want of it:
$$ y_\text{new} = y - k\,\Delta t\,y_\text{new}. $$ {#eq:num-backward}
The unknown stands on both sides. That is an equation, and this one you can solve. Bring both to the left side, and you have $(1 + k\,\Delta t)\,y_\text{new} = y$, so
$$ y_\text{new} = \frac{y}{1 + k\,\Delta t}. $$ {#eq:num-backward-factor}
This is the [backward step of Euler]{.idx}. The factor lies between 0 and 1 for each length of the step. With $k\,\Delta t = 3$ it is one quarter, and the walk that exploded now goes 1, 0.25, 0.0625, 0.0156. @fig:num-three-factors puts the two factors beside the true one, $\mathrm{e}^{-k\Delta t}$.

::: figure fig:num-three-factors {fig=f1-13-three-factors width=1}
By which factor one step multiplies. Up to about 0.3 all three are near each other. Then the forward step dives under the axis, and past 2 it is lost.
:::

::: example ex:num-backward (The pair, one second at a time)
Follow A and R with backward steps of 1 s. A loses at 0.10 per second, so a step divides it by 1.10. R gets what A has lost, and then it is divided by $1 + 100 = 101$.

*First step.* A becomes $1/1.10 = 0.9091$. The lost part is 0.0909. R becomes $(0 + 0.0909)/101 = 0.000\,900$.

*Second step.* A becomes 0.8264, and 0.0826 is lost. R becomes $(0.000\,900 + 0.0826)/101 = 0.000\,827$.

Do the third step. You should find 0.7513 and 0.000 752. The formula has 0.7408 and 0.000 742.
:::

Each of these steps is 50 times longer than the longest one that the forward walk can bear. One minute needs 60 of them and not 3000.

## What the calm costs {#sec:num-price}

Look once more at @fig:num-three-factors. At $k\,\Delta t = 3$ the backward step keeps 0.25, and the truth is 0.05. So the backward step is calm, and it is not exact. When the steps are short, it is wrong by about as much as a forward step, but to the other side, and half the step again gives half the error. For R in our pair this does no harm. R is wrong during the first moment, and then the steps bring it to the right place and hold it there. But if the first hundredth of a second is what you want to see, you need short steps with this method too.

::: remark rem:num-calm-is-not-right (Calm is not right)
An explosion has one good side: nobody believes it. A backward walk with steps that are too long gives a smooth curve that looks good and is wrong. You find out in the same way as before, with a second run at half the step.
:::

The second cost is the equation. For a rate that is proportional to $y$ it took one line. Now let two molecules meet, so that the rate is $k y^2$. Then the backward step asks for
$$ y_\text{new} + k\,\Delta t\,y_\text{new}^2 = y. $$ {#eq:num-backward-two}
That is a quadratic equation in each step. With twenty substances it is twenty equations at once, and no formula helps. But we have a tool for this. The tangent of @sec:follow-the-tangent finds the root, and it has a good start already, namely the $y$ of the step before. So a program for stiff equations has Newton inside, and it runs him at every step.

Each step is more work, then, and there are far fewer steps. When all the rates are alike, the forward methods win. When they are not, the others do. Programs often have both, and the user has to choose. If a computation with a forward method crawls although nothing seems to happen in the curves, the equations are probably stiff.

::: check chk:fast-and-slow
1. A substance decays with $k = 4$ per second. How long may a forward step be at most, if the walk must not explode? How long, if it must not swing either?
2. Start with 100 and $k = 4$ per second. Do three *backward* steps of 0.5 s. The formula gives $100\,\mathrm{e}^{-6} = 0.25$. What does this say about calm and right?
3. A turns into R with 0.10 per minute, and R turns into P with 50 per minute. You want to follow one hour with forward steps. How many do you need at least?
4. Somebody says: "A decay with $k = 100$ per second is stiff, because 100 is large." What is missing?
5. Two molecules meet, and $k\,\Delta t = 1$ in the units of $y$. Start at $y = 1$ and do one backward step. Compare with the formula of @sec:fas-second-order, which gives 0.5.
:::

You can now find a root, and you can follow a reaction that has no formula. In both cases you get a number with many digits, and the program that prints it does not blush when it is wrong. How do you find out?
