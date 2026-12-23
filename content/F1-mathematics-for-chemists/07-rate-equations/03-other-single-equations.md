---
title: Three more equations
---

Guess 2 of @ex:req-put-back was $N = N_0/(1 + kt)$, and it failed. It began at the right height, it fell, and it got flatter with time. It was a decent curve in the wrong place. Which rule does it obey?

Take its slope and see. By the chain rule it is $-k\,N_0/(1 + kt)^2$. The square of the curve itself is $N_0^2/(1 + kt)^2$. So the slope is
$$ -\frac{k}{N_0}\,N^2. $$
There is a square in it. At half the height, this curve falls at a *quarter* of the speed. Does any reaction do this?

## Two that must meet {#sec:req-second}

A nucleus drops when its time has come. But in many reactions two molecules must meet. Now take away half of the molecules. Half as many go looking for a partner, and each of them finds one half as often. Half of a half is a quarter. That is the square, and it is the rate law of @sec:fas-second-order. For A that goes away in this manner
$$ \frac{\mathrm{d}c}{\mathrm{d}t} = -k_\mathrm{II}\,c^2. $$ {#eq:req-second-rate}

We write $k_\mathrm{II}$ for the constant, because in the next sections $k_1$ and $k_2$ will be the constants of a first and a second step. The volume P2 calls it $k_2$.

Read it first. The curve falls, because a square is never negative. It rests at $c = 0$. And the unit of $k_\mathrm{II}$ is no longer 1/s. Left is mol/(L s), and on the right stands a concentration squared, so $k_\mathrm{II}$ has the unit L/(mol s).

::: derivation der:req-second (Second order in the same five steps)
1. The rule is @eq:req-second-rate, and $c = c_0$ at $t = 0$.
2. Separate:
$$ -\frac{\mathrm{d}c}{c^2} = k_\mathrm{II}\,\mathrm{d}t. $$
3. Add up both sides, from the start to the moment $t$.
4. The slope of $1/x$ is $-1/x^2$. So the left side is the change of $1/c$:
$$ \frac{1}{c} - \frac{1}{c_0} = k_\mathrm{II}\,t. $$ {#eq:req-second}
5. Solve for $c$. Multiply the equation by $c_0$, which gives $c_0/c = 1 + k_\mathrm{II}\,c_0\,t$, and turn it over:
$$ c = \frac{c_0}{1 + k_\mathrm{II}\,c_0\,t}. $$ {#eq:req-second-curve}
:::

Here is guess 2 again, with $k_\mathrm{II}\,c_0$ in the place of $k$.

::: example ex:req-second (Fast at first, then slow and patient)
A solution starts with $c_0 = \qty{0.10}{mol/L}$, and $k_\mathrm{II} = \qty{0.50}{L/(mol s)}$. These are numbers for a sum. *When is half of it gone, and when are 90 percent gone?*

Half is left when $1/c$ has gone from 10 to 20 L/mol. It grows by 0.50 L/mol in each second, so this takes 20 s. A tenth is left when $1/c$ is 100 L/mol. That is a step of 90, and it takes 180 s.

Compare a first-order reaction whose half-life is also 20 s. By @eq:req-time it has lost 90 percent after $20 \times \ln 10/\ln 2 = 66$ s. The two begin side by side, and at the end one of them takes nearly three times as long.
:::

::: figure fig:req-first-and-second {fig=f1-07-first-and-second width=1}
Two reactions with the same start and the same first half-life of 20 s. On the left are the curves. On the right are the times that each halving takes. For order one they are all equal. For order two each takes twice as long as the one before.
:::

Why does it take so long? Each half has to find its partners in a solution that gets emptier. The next half of what is left starts with half the concentration, so by @eq:req-second it needs twice the time: 20, 40, 80, 160 seconds. If you stop the clock after the first half-life, you cannot tell the two reactions apart.

The straight line helps. For order one, $\ln c$ against the time is straight. For order two it is $1/c$, as @eq:req-second says. @fig:req-second-line draws both reactions on both kinds of axis.

::: figure fig:req-second-line {fig=f1-07-second-line width=1}
The same two reactions on two other axes. The logarithm makes order one straight, and one over the concentration makes order two straight. The slopes are $-k$ and $k_\mathrm{II}$.
:::

::: pitfall pit:req-two (Whose constant is it?)
Take the reaction 2 A → P, and let $k_\mathrm{s}$ count the *events*: $r = k_\mathrm{s}\,c^2$ of them per litre and second. In each event two molecules of A go. So for A the slope is $-2k_\mathrm{s}\,c^2$, and in @eq:req-second you must put $k_\mathrm{II} = 2k_\mathrm{s}$. A factor of two in a rate constant is a common trap, because some tables count the events and others count the molecules. Look for the line where the source writes its rate law. If there is none, you do not know the constant.
:::

## Measure from the resting value {#sec:req-distance}

The next two equations look harder, and they are not. The tea has shown the trick already. @eq:req-cooling says that the temperature changes in proportion to its distance from the room. So do not watch the temperature. Watch the *distance*.

::: derivation der:req-distance (Something comes and something goes)
<!-- chb:allow U003, U004 the letters stand for any quantity that obeys the rule -->
Let $y$ be an amount that gets a steady supply $a$ and loses the share $b$ of itself per unit of time:
$$ \frac{\mathrm{d}y}{\mathrm{d}t} = a - b\,y. $$ {#eq:req-supply}
<!-- chb:allow U003, U004 the letters stand for any quantity that obeys the rule -->
*Where does it rest?* The right side is zero for $y_\infty = a/b$. The index says "after a long time".

<!-- chb:allow U003, U004 the letters stand for any quantity that obeys the rule -->
*How far is it from there?* Call the distance $d = y - y_\infty$. Since $y_\infty$ is a constant, $d$ and $y$ have the same slope. And the right side is
$$ a - b\,y = b\left(\frac{a}{b} - y\right) = -b\,d. $$
<!-- chb:allow U003, U004 the letters stand for any quantity that obeys the rule -->
So the distance obeys $\mathrm{d}d/\mathrm{d}t = -b\,d$. This is order one, and we have solved it:
$$ y = y_\infty + (y_0 - y_\infty)\,\mathrm{e}^{-bt}. $$ {#eq:req-approach}
:::

::: lean der:req-distance
**A computer checked this.** Lean checked @eq:req-approach both ways. The curve obeys the rule, and no other curve with the same start does. For a positive $b$ it also checked that $y$ comes as near to $a/b$ as you like, from each start. The supply $a$ and the share $b$ went in as numbers that never change. The way back and the tank, later in this section, are checked as two cases of the same proof.
:::

Say it in words and you will not have to learn it: *the distance from the resting value dies away like a first-order reaction.* The supply $a$ decides where the curve ends. The share $b$ decides where it ends *and* how fast it gets there. Half of the distance is gone after $\ln 2/b$, from above and from below.

For the tea, $b$ is the $k$ of the cup and $y_\infty$ is the room. For a current that charges something, for a room that is heated, and for the next two examples you have only to find $a$ and $b$.

## There and back {#sec:req-return}

Some molecules have two shapes and flip between them. A turns into B with the constant $k_\mathrm{f}$ (forward), and B turns back into A with $k_\mathrm{r}$ (reverse), both in first order. At the start there is only A. What happens?

Two things change here, and we have a way for one. But no molecule is lost. What is not A is B, so $[\mathrm{A}] = c_0 - [\mathrm{B}]$ at all times. That leaves one unknown.

::: derivation der:req-return (A to B and back)
B comes from A and goes back to A:
$$ \frac{\mathrm{d}[\mathrm{B}]}{\mathrm{d}t} = k_\mathrm{f}\,[\mathrm{A}] - k_\mathrm{r}\,[\mathrm{B}]. $$
Put in $[\mathrm{A}] = c_0 - [\mathrm{B}]$ and collect the terms with $[\mathrm{B}]$:
$$ \frac{\mathrm{d}[\mathrm{B}]}{\mathrm{d}t} = k_\mathrm{f}\,c_0 - (k_\mathrm{f} + k_\mathrm{r})\,[\mathrm{B}]. $$ {#eq:req-return}
This is @eq:req-supply with $a = k_\mathrm{f}\,c_0$ and $b = k_\mathrm{f} + k_\mathrm{r}$. So B comes to rest at
$$ [\mathrm{B}]_\infty = \frac{k_\mathrm{f}}{k_\mathrm{f} + k_\mathrm{r}}\,c_0, $$ {#eq:req-return-rest}
and the distance from there dies away with the constant $k_\mathrm{f} + k_\mathrm{r}$.
:::

::: example ex:req-return (Forward slow, back a little faster)
Let $k_\mathrm{f} = 0.020$ and $k_\mathrm{r} = 0.030$ per minute. *Where does it rest, and when is it halfway there?*

At rest the share of B is $0.020/0.050 = 0.40$. So 40 percent are B and 60 percent are A. The way is half done after
$$ \frac{\ln 2}{\qty{0.050}{}}\ \mathrm{min} = \qty{13.9}{min}. $$
At this moment 20 percent are B. After 30 minutes it is $40 \times (1 - \mathrm{e}^{-1.5}) = 31$ percent.
:::

::: figure fig:req-there-and-back {fig=f1-07-there-and-back width=1}
Fifty molecules at the start and at rest. Each arrow is as wide as the number of molecules that go this way in a minute. At rest the arrows have the same width. The numbers of A and B do not.
:::

::: figure fig:req-return-curve {fig=f1-07-return-curve width=0.85}
The share of B from two starts, with 0.020 and 0.030 per minute. One flask starts with A only, the other with B only. Both rest at 40 percent, and both have done half of their way after 13.9 minutes.
:::

Two things deserve a second look. First, at rest nothing has stopped. A still turns into B, at $0.020 \times 60 = 1.2$ percent per minute, and B turns into A at $0.030 \times 40 = 1.2$. The two rates are equal, and so you see no change. That is the equilibrium of @sec:both-ways, and the quotient of the amounts is $k_\mathrm{f}/k_\mathrm{r}$, the constant $K$.

Second, the speed is the *sum*. Suppose that you measure how B grows, fit an exponential, and find 0.050 per minute. That is not the constant of A → B. It is too large by the way back. You may have expected the opposite, that a way back slows things down. It does make less B. But the curve has a shorter way to go, and it gets there sooner.

## A tank with a flow {#sec:req-tank}

Not every flask is closed. In a factory a solution flows into a stirred tank and out again, and on the way it reacts. A lake with a river behaves alike, and so does the air in a room with an open window. @fig:req-tank shows the tank. It holds the volume $V$, and the flow $\dot V$ is the same at both pipes, so the level stays where it is. The stirrer keeps the concentration $c$ equal everywhere, and therefore what flows out has the concentration of the tank.

::: figure fig:req-tank {fig=f1-07-tank width=1}
A stirred tank, cut open. Three things change the amount of A in it: the flow brings some, the flow takes some, and the reaction uses some.
:::

::: derivation der:req-tank (In, out and used)
Count the *amount* of A, in moles. In a minute the flow brings $\dot V c_\mathrm{in}$. It takes out $\dot V c$. The reaction uses up $kc$ per litre, so $kcV$ in the whole tank. The amount in the tank is $Vc$, and $V$ does not change:
$$ V\,\frac{\mathrm{d}c}{\mathrm{d}t} = \dot V\,c_\mathrm{in} - \dot V\,c - k\,c\,V. $$
Divide by $V$. The quotient $\dot V/V$ is the share of the tank that is replaced in each minute. A drop in the tank has this chance to leave, so by @eq:are-mean-life it stays for the time $\tau = V/\dot V$ on average. With this
$$ \frac{\mathrm{d}c}{\mathrm{d}t} = \frac{c_\mathrm{in}}{\tau} - \left(\frac{1}{\tau} + k\right)c. $$ {#eq:req-tank}
Again it is @eq:req-supply. The resting value is
$$ c_\infty = \frac{c_\mathrm{in}/\tau}{1/\tau + k} = \frac{c_\mathrm{in}}{1 + k\tau}. $$ {#eq:req-tank-rest}
:::

::: example ex:req-tank (Twenty minutes in the tank)
The tank holds 100 L, and 5.0 L/min flow through. The solution that comes in has 0.50 mol/L, and the reaction has $k = 0.050$ per minute. At the start there is only water in the tank. *What comes out in the end, and how soon?*

The mean stay is $\tau = 100/5.0 = 20$ min, and $k\tau = 1.0$. So $c_\infty = 0.50/(1 + 1.0) = \qty{0.25}{mol/L}$. Half of A has reacted, and the other half leaves unused.

The distance dies away with $1/20 + 0.050 = 0.10$ per minute. Half of the way is done after $\ln 2/0.10 = 6.9$ minutes.

*Check at rest:* in come $5.0 \times 0.50 = 2.5$ mol per minute. Out go $5.0 \times 0.25 = 1.25$, and the reaction uses $0.050 \times 0.25 \times 100 = 1.25$. In is out plus used.
:::

::: figure fig:req-tank-bars {fig=f1-07-tank-bars width=1}
What comes in, what goes out and what is used, in mol per minute, at three times. At the start the tank keeps everything. At rest nothing is left over for it, and the concentration stays.
:::

What if you want 90 percent to react? Then $1/(1 + k\tau)$ must be 0.10, so $k\tau = 9$. With the same reaction every drop must stay for 180 minutes on average, and the tank must be nine times larger. In a closed flask 90 percent react in 46 minutes, by @eq:req-time. The stirred tank does so badly because it works all the time at the *low* concentration of its end. On the other hand it never has to be emptied and filled.

## Four equations, one method {#sec:req-four}

| Rule for the slope | Rests at | Curve | Halfway after |
| --- | --- | --- | --- |
| $-k\,c$ | 0 | $c_0\,\mathrm{e}^{-kt}$ | $\ln 2/k$, each time |
| $-k_\mathrm{II}\,c^2$ | 0 | $c_0/(1 + k_\mathrm{II}c_0t)$ | $1/(k_\mathrm{II}c_0)$, then twice as long |
| $k_\mathrm{f}\,c_0 - (k_\mathrm{f} + k_\mathrm{r})\,[\mathrm{B}]$ | $k_\mathrm{f}\,c_0/(k_\mathrm{f} + k_\mathrm{r})$ | @eq:req-approach | $\ln 2/(k_\mathrm{f} + k_\mathrm{r})$ |
| $c_\mathrm{in}/\tau - (1/\tau + k)\,c$ | $c_\mathrm{in}/(1 + k\tau)$ | @eq:req-approach | $\ln 2/(1/\tau + k)$ |

Do not learn the table by heart. Learn the way: read the rule, find the resting value, separate or measure the distance, put the result back.

::: check chk:other-single-equations
1. A second-order reaction has a first half-life of 5 minutes. How much is left after 15 minutes, and how much after 35?
2. Somebody doubles $c_0$. What happens to the half-life in first order, and what in second order?
3. A ⇌ B has $k_\mathrm{f} = 0.10$ and $k_\mathrm{r} = 0.10$ per hour. Where does it rest? How long does half of the way take, and how long would it take without the way back?
4. Put @eq:req-approach back into @eq:req-supply.
5. The flow through the tank of @ex:req-tank is stopped, and the solution stays in it. Which equation holds from now on? What is the new resting value?
:::

In all these cases there was one unknown, or a trick that left only one. The column of the hospital has two, the molybdenum and the technetium. And the slope of the second depends on the first.
