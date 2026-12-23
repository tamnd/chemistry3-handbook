---
title: The limits
---

A goes to B, and B goes to C. One step has the constant 1 per hour, and the other has 10 per hour. You may choose the order. *In which order does C come sooner: with the slow step first, or with the slow step last?* Put your answer on the sheet with the three curves. You will probably feel sure about it.

## One number decides the shape {#sec:req-ratio}

The curve of B has two constants. Do we need a new picture for each pair? Take $k_1 = 0.10$ and $k_2 = 0.15$ per minute, and then 6 and 9 per hour. That is the same pair in another unit, so the picture is the same. Only the numbers below the axis change. What counts for the shape is how the two constants compare:
$$ r = \frac{k_2}{k_1}. $$
For the 64 molecules $r$ is 1.5, and for the technetium it is 11.

To compare different ratios fairly, we measure the time in units of $1/k_1$, the mean life of A (@sec:are-mean-life). Then A is the same curve in every picture, and only B and C change. @fig:req-four-ratios has four of them.

::: figure fig:req-four-ratios {fig=f1-07-four-ratios width=1}
The same first step with four second steps. A is the same curve each time. From left to right the second step gets faster, and B gets lower and has its top earlier. In the last picture B lies nearly on the axis.
:::

How high does B get? At the top $k_1[\mathrm{A}] = k_2[\mathrm{B}]$ holds, by @eq:req-top, so B is $[\mathrm{A}]/r$ there. And A we know at all times.

::: example ex:req-table (The top for four ratios)
*Find the top of B for $r = 10$.* Multiply @eq:req-tmax by $k_1$, and write $r\,k_1$ for $k_2$. Then only the ratio is left:
$$ k_1\,t_\mathrm{max} = \frac{\ln r}{r - 1} = \frac{\ln 10}{9} = \qty{0.256}{}. $$ {#eq:req-tmax-ratio}
A has fallen to $\mathrm{e}^{-0.256} = 0.774$ of the start. B is a tenth of this, 0.0774. The same work for the other ratios:

| $k_2/k_1$ | $k_1\,t_\mathrm{max}$ | A at the top | Highest B |
| --- | --- | --- | --- |
| 0.1 | 2.56 | 0.077 | 0.774 |
| 1 | 1 | 0.368 | 0.368 |
| 10 | 0.256 | 0.774 | 0.0774 |
| 100 | 0.0465 | 0.955 | 0.00955 |

With a slow second step you can collect up to 77 percent of the start as B. With a second step that is a hundred times faster you never see even one percent.
:::

::: figure fig:req-tmax-map {fig=f1-07-tmax-map width=0.85}
The time of the top for each ratio, in units of $1/k_1$. The axis of the ratio is logarithmic. A faster second step brings the top forward, and the curve has no gap at the ratio 1.
:::

This is useful when B is the substance that you want to sell. A chemist stops such a reaction near the top, and looks for conditions that make $r$ small.

The table has a line that our formula cannot give. For $k_2 = k_1$ it says zero divided by zero. But the curve in @fig:req-tmax-map runs through that place as if nothing were there.

## When both steps are equal {#sec:req-equal}

Zero divided by zero is no result, and it is no disaster either. It says that this way of calculating has come to its end. So we go back to the last line that was still right, and that is the slope of $u$ in @eq:req-u.

::: derivation der:req-equal (Two equal constants)
1. *Put in $k_1 = k_2 = k$.* In @eq:req-u the exponent $(k_2 - k_1)\,t$ is zero, so the exponential is 1:
$$ \frac{\mathrm{d}u}{\mathrm{d}t} = k\,[\mathrm{A}]_0. $$
2. *Add up.* The slope is constant, so $u$ is a straight line from zero: $u = k\,[\mathrm{A}]_0\,t$.
3. *Go back to B.* Multiply by $\mathrm{e}^{-kt}$:
$$ [\mathrm{B}] = [\mathrm{A}]_0\;k\,t\;\mathrm{e}^{-kt}. $$ {#eq:req-equal}
4. *The top.* The slope of $t\,\mathrm{e}^{-kt}$ is $(1 - k\,t)\,\mathrm{e}^{-kt}$. It is zero for $t_\mathrm{max} = 1/k$, and there $[\mathrm{B}]$ is $[\mathrm{A}]_0/\mathrm{e} = 0.368\,[\mathrm{A}]_0$.
:::

::: lean der:req-equal
**A computer checked this.** Lean took one constant for both steps from the beginning, so there was never a zero to divide by. It checked @eq:req-equal, and that B has its top at $1/k$ and nowhere else, with $[\mathrm{A}]_0/\mathrm{e}$ at the top. That the curves for nearly equal constants lie close to this one is not a part of the proof. The figure below shows it for two ratios.
:::

The formula looks different from @eq:req-chain, because $t$ now stands in front as a factor. Does the shape change suddenly at this one ratio? @fig:req-equal-constants shows that it does not. The curves for the ratios 0.9 and 1.1 lie close to it, one on each side. Make the ratios 0.99 and 1.01, and you cannot tell the three curves apart.

::: figure fig:req-equal-constants {fig=f1-07-equal-constants width=0.85}
B for the ratios 0.9, 1 and 1.1. The middle curve comes from the new formula, and the other two from the old one.
:::

::: pitfall pit:req-nearly-equal (Constants that are nearly equal)
Two constants are never *exactly* equal, so do you need @eq:req-equal at all? Yes, because of rounding. Take $k_1 = 1$, $k_2 = 1.0001$ and $t = 1$, and write the two exponentials with four decimals. Both are 0.3679. Their difference is 0, and 10,000 times 0 is 0. But the right value is 0.368. The difference of two nearly equal numbers has lost all its digits. When two constants differ by less than about one percent, take the formula for equal ones.
:::

## Which step does the product wait for? {#sec:req-bottleneck}

Now to your answer on the sheet. C is what is left of the start:
$$ [\mathrm{C}] = [\mathrm{A}]_0 - [\mathrm{A}] - [\mathrm{B}] = [\mathrm{A}]_0\left(1 - \frac{k_2\,\mathrm{e}^{-k_1t} - k_1\,\mathrm{e}^{-k_2t}}{k_2 - k_1}\right). $$ {#eq:req-product}
Write 2 where there is a 1, and 1 where there is a 2. Above the line the two terms change places, so the sign turns. Below the line the sign turns too. So the fraction stays what it was.

*C does not care about the order.* With the slow step first or last, C comes at the same time. Look for it in @fig:req-four-ratios. The curves of C for the ratios 0.1 and 10 would agree if both were drawn over the same hours. (There the slow step is 1 in one picture and 0.1 in the other, so they are not drawn like this.)

How can this be? Follow one molecule. It waits as A for a time that is decided by chance, with the mean $1/k_1$. Then it waits as B, with the mean $1/k_2$. It arrives after the sum of the two waits, and a sum does not ask what came first:
$$ \text{mean time to C} = \frac{1}{k_1} + \frac{1}{k_2}. $$ {#eq:req-mean-time}
For 1 and 10 per hour that is $1 + 0.1 = 1.1$ hours. The slow step has 91 percent of the waiting time, wherever it stands (@fig:req-two-waits). That is the exact meaning of "the product waits for the slow step".

::: figure fig:req-bottleneck {fig=f1-07-bottleneck width=1}
Two funnels, one above the other. Left: the narrow neck comes first, and the lower funnel stays nearly empty. Right: the narrow neck comes second, and the lower funnel fills. The narrow neck decides in both cases when the glass is full. A drawing with a limit: water does not leave a funnel by a first-order rule.
:::

So what does the order change? It decides where the molecules wait. With the slow step first they wait as A, and hardly any B is there. With the slow step last they wait as B. Two people who measure only C cannot tell the two cases apart. One who measures B sees the difference at once.

And how much does the fast step matter? Compare the time until half of the start has become C. The slow step has 1 per hour each time.

| Constant of the other step, 1/h | 1 | 10 | 100 | without it |
| --- | --- | --- | --- | --- |
| Half of the start is C after, h | 1.678 | 0.798 | 0.703 | 0.693 |

With a ratio of 100 you are 1.4 percent off if you forget the fast step. With a ratio of 10 it is 13 percent, and the time that you give is too short. And with two equal steps no step is *the* slow one, and you may not forget either. In P2 Chapter 6 the slow step got its name, the rate-determining step (@def:fas-rate-determining-step). Here you see how much slower it has to be for the accuracy that you need.

::: figure fig:req-two-waits {fig=f1-07-two-waits width=1}
The mean time until a molecule is C, as two waits in a row. The two upper rows have the slow step first and last, and they are equally long. In the third row the steps are equal. In the last one the fast step is a thin line that you may forget.
:::

One warning belongs here. All of this holds for steps that go forward only. If B can go back to A, a molecule may have to wait as A many times, and then the mean time is longer than the sum. The constants of the two forward steps no longer tell you which step the product waits for, because the way back counts too. In the example with $\ce{N2O5}$ in @sec:fas-not-the-first the first step runs 1300 times for each molecule that gets through. @exr:req-way-back works this out.

## A substance that nearly hides {#sec:req-steady}

Let the second step be much faster than the first, $k_2 \gg k_1$. B is used up almost as soon as it is made. What becomes of the formula? In the fraction, $k_2 - k_1$ is nearly $k_2$. In the bracket, $\mathrm{e}^{-k_2t}$ is gone after a short time. What is left is short:
$$ [\mathrm{B}] \approx \frac{k_1}{k_2}\,[\mathrm{A}]_0\,\mathrm{e}^{-k_1t} = \frac{k_1}{k_2}\,[\mathrm{A}]. $$ {#eq:req-steady}

You can get this line without solving anything. Write that B gets as much as it loses, $k_1[\mathrm{A}] = k_2[\mathrm{B}]$, and divide by $k_2$. Chemists do this all the time, and they call it the [steady state]{.idx}. In long mechanisms it is often the only way to a result by hand.

But stop for a moment. We used the same line for the *top* of B, and there it held at one instant only. Now we use it for all times. And B is not constant: it falls together with A. How can both be right?

Compare sizes. Take $k_2/k_1 = 100$ and the time $1/k_1$. In units of $k_1[\mathrm{A}]_0$, B gets 0.3679 and loses 0.3716. Its slope is the difference, $-0.0037$. So B does fall. But its slope is a hundred times smaller than the gain and the loss. *Steady* does not mean that B stands still. It means that gain and loss are nearly equal, and that the small difference may be left out beside them.

::: example ex:req-steady (How good is the short formula?)
Let $k_1/k_2 = 0.01$. *How much B is there at $t = 1/k_1$, as a share of the start?*

Exact, by @eq:req-chain: $\frac{1}{99}\left(\mathrm{e}^{-1} - \mathrm{e}^{-100}\right) = 0.003716$.

Short, by @eq:req-steady: $0.01 \times \mathrm{e}^{-1} = 0.003679$.

The short value is 1 percent too low. This does not get better with time, because the exact fraction is $k_1/(k_2 - k_1)$ and the short one is $k_1/k_2$. Their quotient stays at $100/99 = 1.0101$.
:::

::: figure fig:req-steady-state {fig=f1-07-steady-state width=1}
B for $k_2/k_1 = 100$, exact and by the short formula, in percent of the start. Left: the first tenth of the time $1/k_1$. The short formula begins at 1 percent, although there is no B at the start. Right: the whole course. After the steep start you see one line.
:::

At the start the short formula is wrong. It gives 1 percent of B at $t = 0$, and there is none. B needs a few times $1/k_2$ to build up. After $5/k_2$ the term $\mathrm{e}^{-k_2t}$ is below 1 percent.

So before you use the short formula, ask two questions. Is $k_2$ at least a hundred times $k_1$, if an error of 1 percent is allowed? And is the time longer than $5/k_2$? For the technetium the ratio is 11, and the rule gives a value that is 9 percent too low. That is why the quotient of @eq:req-activity comes to rest at 0.964 and not at 0.876.

The other limit is easier. Let the *first* step be much faster, $k_1 \gg k_2$. Then A is gone after a short time and everything has become B. From there B decays like any single substance, $[\mathrm{B}] \approx [\mathrm{A}]_0\,\mathrm{e}^{-k_2t}$. The chain has turned into one step.

::: check chk:the-limits
1. One chain has 0.02 and 0.06 per second, another has 3 and 9 per day. What is the same in the two pictures of B, and what is different?
2. $k_1 = 0.20$ per minute, and $k_2$ has the same value. When is there most of B, and what share of the start is it?
3. A chain has 2 per hour and then 0.5 per hour. What is the mean time until a molecule is C? What does the slow step contribute to it?
4. "In the steady state $\mathrm{d}[\mathrm{B}]/\mathrm{d}t = 0$, so $[\mathrm{B}]$ is constant." Correct this sentence.
5. Somebody measures C in a chain and finds a mean time of 1.1 hours. Can she say that the first step is the slow one?
:::

A chain with two known constants holds no more secrets. In the laboratory it is the other way round. You have some points of a curve and look for the constants, and then the exchange of 1 and 2 comes back as a real problem.
