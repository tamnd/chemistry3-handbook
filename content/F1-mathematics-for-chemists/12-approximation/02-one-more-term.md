---
title: One more term
---

The line $1 - kt$ was too low, by a little less than $(kt)^2/2$. So add $(kt)^2/2$. For the polonium after 100 days, with $kt = 0.5009$, the line said 0.4991. The new value is
$$ 1 - \qty{0.5009}{} + \frac{\qty{0.5009}{}^2}{2} = \qty{0.6245}{}, $$
and the true one is 0.6060. The line missed by 0.107. The new value misses by 0.019, and now it is too *high*. We have put back a little too much.

You can guess what comes next. If the line needed a repair with the square of $kt$, perhaps the repair needs a repair with the cube. @fig:apx-terms shows how this goes on.

::: figure fig:apx-terms {fig=f1-12-terms width=1 interactive=count-the-terms}
The curve $\mathrm{e}^{-kt}$ for the polonium, and what 2, 3, 4 and 5 terms make of it. Each new term keeps the stand-in on the curve for longer. The dots are the values at 100 days.
:::

## Same height, same slope, same bend {#sec:apx-taylor}

Where do the numbers in front come from? The tangent has the same height and the same slope as the curve. A parabola has one more number to choose, so it can have the same *bend* too. With a cube, it can also have the same change of the bend. Ask for all of this at one point, and nothing is left to choose.

::: derivation der:apx-taylor (The terms of $\mathrm{e}^x$) {lean="none: the library Mathlib has this series, and the proofs of this chapter use its first terms"}
We look for a sum of powers that copies $\mathrm{e}^x$ at $x = 0$:
<!-- chb:allow U003 pure numbers, or the stiffness of a spring, and not the quantities with these letters elsewhere -->
$$ p(x) = a_0 + a_1x + a_2x^2 + a_3x^3 + \dots $$
Take slopes again and again, and put $x = 0$ each time. All powers of $x$ that are still there vanish, and one number is left.

- The height of $p$ is $a_0$.
- The slope is $a_1 + 2a_2x + 3a_3x^2 + \dots$, and at zero it is $a_1$.
- The slope of the slope is $2a_2 + 6a_3x + \dots$, and at zero it is $2a_2$.
- The next one starts with $6a_3$, and $6 = 3 \cdot 2 \cdot 1$.

<!-- chb:allow U003, U004 pure numbers, or the parts of a bond curve, and not the quantities with these letters elsewhere -->
The curve $\mathrm{e}^x$ is its own slope, so all its slopes at zero are $\mathrm{e}^0 = 1$. This gives $a_0 = 1$, $a_1 = 1$, $a_2 = \tfrac{1}{2}$ and $a_3 = \tfrac{1}{6}$. The number in front of $x^n$ is one divided by $n! = 1\cdot2\cdot3\cdots n$:
$$ \mathrm{e}^x = 1 + x + \frac{x^2}{2} + \frac{x^3}{6} + \frac{x^4}{24} + \dots $$ {#eq:apx-exp-series}
:::

Nothing here depends on the exponential, except the values of the slopes. The same steps for any smooth quantity $f$ near a point $x_0$ give
$$ f(x_0 + \Delta x) \approx f(x_0) + \frac{\mathrm{d}f}{\mathrm{d}x}\,\Delta x + \frac{1}{2}\,\frac{\mathrm{d}^2f}{\mathrm{d}x^2}\,(\Delta x)^2, $$ {#eq:apx-second}
with both derivatives taken at $x_0$. The sum with all its terms is called the [Taylor series]{.idx} of $f$. When it comes back to $f$, and how large the rest is after each term, is shown in Volume math3:N1.

Here are the curves of @fig:apx-tangent-table with one term more. The last column tells what is still missing.

| Curve | Tangent and one more term | The next term |
| --- | --- | --- |
| $\mathrm{e}^x$ | $1 + x + \tfrac{1}{2}x^2$ | $+\tfrac{1}{6}x^3$ |
| $\ln(1+x)$ | $x - \tfrac{1}{2}x^2$ | $+\tfrac{1}{3}x^3$ |
| $\sqrt{1+x}$ | $1 + \tfrac{1}{2}x - \tfrac{1}{8}x^2$ | $+\tfrac{1}{16}x^3$ |
| $1/(1+x)$ | $1 - x + x^2$ | $-x^3$ |
| $\sin x$ | $x$ | $-\tfrac{1}{6}x^3$ |

The sine has no square. Its bend at zero is zero, so the tangent already does the work of two terms. This is why $\sin x \approx x$ was so good in @fig:apx-range-strips.

## Caught between two sums {#sec:apx-between}

The line was too low, and with three terms the value was too high. This is no accident. The climbing argument of @der:apx-tangent works again, and each time it uses the result before.

::: derivation der:apx-bound (A bound for three terms)
Write $u = kt > 0$, and call the new miss $M$:
<!-- chb:allow U003 pure numbers, or the stiffness of a spring, and not the quantities with these letters elsewhere -->
$$ M = 1 - u + \frac{u^2}{2} - \mathrm{e}^{-u}. $$
At $u = 0$ it is zero. Its slope is $-1 + u + \mathrm{e}^{-u}$. That is an old friend: the gap between the curve and its tangent. From @eq:apx-gap we know that it lies above zero and below $u^2/2$.

So $M$ climbs, and it is above zero. But it climbs more slowly than $u^3/6$, which has the slope $u^2/2$ and starts at zero as well. Together:
$$ 0 \;<\; 1 - u + \frac{u^2}{2} - \mathrm{e}^{-u} \;<\; \frac{u^3}{6}. $$ {#eq:apx-three}
:::

Do the same with this result, and you get four terms with the bound $u^4/24$, too low this time. It never stops. The sums jump over the true value from one side to the other, and they miss it by less than the next term.

For a chemist this is worth more than the series itself. You need two sums that follow each other, and the true value is between them. After 100 days, three terms say 0.6245 and four terms say 0.6036. So the share is between these two, and nobody had to ask a calculator for $\mathrm{e}^x$. Five terms say 0.6062, and the window is 0.0026 wide.

::: example ex:apx-series ($\mathrm{e}^{-1}$ by hand)
After one mean life the share $\mathrm{e}^{-1}$ is left. The terms are $1$, $1$, $\tfrac{1}{2}$, $\tfrac{1}{6}$, $\tfrac{1}{24}$, $\tfrac{1}{120}$ with alternating signs. Add them one by one:
$$ 1, \quad 0, \quad \qty{0.5}{}, \quad \qty{0.3333}{}, \quad \qty{0.3750}{}, \quad \qty{0.3667}{}. $$
@fig:apx-zigzag shows them. The true value is between the last two, so it is 0.37 with two good digits. The calculator says 0.3679.

*Half the time.* For $\mathrm{e}^{-0.5}$ the terms are $1$, $0.5$, $0.125$, $0.0208$, $0.0026$, and the sums are 1, 0.5, 0.625, 0.6042, 0.6068. The true value is 0.6065. After five terms you have three good digits, because half the step makes the fifth power of it 32 times smaller.
:::

::: figure fig:apx-zigzag {fig=f1-12-zigzag width=1}
The sums for $\mathrm{e}^{-1}$ and for $\mathrm{e}^{-0.5}$, one term after the other. The dashed lines are the true values. Each jump goes too far, but less so each time.
:::

The jumps suggest a rule for daily use. *The first term that you leave out tells you the size of your mistake.* When the signs change from term to term and the terms shrink, this is a true bound, as in @eq:apx-three. When all the signs are the same, as in $\mathrm{e}^{0.5}$, the mistake is a little larger than the first missing term. Then take twice that term, and for a small $x$ you are on the safe side.

@fig:apx-repair puts the repairs for 100 days under each other.

::: figure fig:apx-repair {fig=f1-12-repair width=1}
What each term does for the polonium at 100 days. Each bar shows how far the sum still is from the true value, to the left when it is too low. The last three rows stand once more on the right, 20 times larger.
:::

How much further does the longer sum carry you? In @ex:apx-polonium the line held for 27 days with an error below 1 percent. Three terms hold for 71 days. That is good, and it is less than you may have hoped for. Another term buys you more *digits* close to the point, but it does not buy much more *range*.

Take $kt = 5$ as a warning. The sums begin with 1, −4, 8.5, −12.3 and 13.7, and the true value is 0.0067. The terms grow before they shrink, and you need 20 of them for an error below 1 percent. @eq:apx-three is still true, but a bound of $5^3/6 = 21$ helps nobody. A small $x$ is the condition for the whole idea. Far from the point, choose another point.

## Why a bond is a spring {#sec:apx-bond}

Now look at a place where the first term is not there at all. In @fig:bon-valley-of-two-atoms you saw the energy of two hydrogen atoms at each distance of their nuclei. At 74 pm there is a lowest point, and a molecule sits near it. What is the stand-in for the curve there?

At a lowest point the slope is zero (@sec:slo-flat). So in @eq:apx-second the middle term drops out. We count the energy $E$ from the floor of the valley and call the stretch $x$. Then the height is zero too, and one term is left:
<!-- chb:allow U003 pure numbers, or the stiffness of a spring, and not the quantities with these letters elsewhere -->
$$ E \approx \frac{1}{2}k_\mathrm{s}x^2, \qquad k_\mathrm{s} = \frac{\mathrm{d}^2E}{\mathrm{d}x^2} \text{ at the lowest point}. $$ {#eq:apx-spring}
This is the energy of a spring that you stretch by $x$. The number $k_\mathrm{s}$, the bend of the valley, is its stiffness. The s stands for spring, since $k$ is taken in this chapter. @fig:apx-bond-well shows the parabola in the valley of hydrogen.

::: figure fig:apx-bond-well {fig=f1-12-bond-well width=1}
(a) The energy of two hydrogen atoms, counted from the lowest point, and the parabola with the same bend. (b) The lowest part, enlarged. The grey line is the lowest energy that the molecule can have, 26 kJ/mol above the floor. Calculated energies [@pachucki2010].
:::

Read the figure once more. Nobody told the hydrogen molecule to be a spring. *Every* smooth valley is a parabola close to its floor. The bond in $\ce{HCl}$, the angle in water, a pendulum and an atom in a crystal all sit in valleys. So they all swing like springs, as long as they swing a little. This is why Chapter 9 can draw a molecule as balls and springs.

How strong is such a spring? The bend of the hydrogen curve is 0.347 kJ/mol for each square picometre. For one molecule in the units of a workshop this is 576 N/m. If you could hang a bag of 1 kg on a spring of this strength, it would become 17 mm longer. A bond is no stiffer than a spring from a drawer. It swings so fast only because an atom is so light.

## Where the spring ends {#sec:apx-spring-ends}

@fig:apx-bond-well also shows that the two curves part soon. How soon? For this you need the next term. A simple formula with the shape of such a valley makes it easy to find.

::: derivation der:apx-well (A valley and its parabola)
Take a valley of depth $D$ with
<!-- chb:allow U003, U004 pure numbers, or the parts of a bond curve, and not the quantities with these letters elsewhere -->
$$ E = D\left(1 - \mathrm{e}^{-ax}\right)^2. $$
Far to the right $\mathrm{e}^{-ax}$ goes to zero, so $E$ goes to $D$: the bond is broken. For $x = 0$ it is zero. For negative $x$ the exponential grows quickly, and this is the wall. The formula is known as the [Morse curve]{.idx}.

Put two terms of the series in, with $u = ax$:
<!-- chb:allow U003, U004 pure numbers, or the parts of a bond curve, and not the quantities with these letters elsewhere -->
$$ 1 - \mathrm{e}^{-ax} \approx ax - \frac{(ax)^2}{2} = ax\left(1 - \frac{ax}{2}\right). $$
Take the square. For a small $ax$ the square of the bracket is about $1 - ax$, by the rule of @ex:apx-percent:
<!-- chb:allow U003 pure numbers, or the stiffness of a spring, and not the quantities with these letters elsewhere -->
$$ E \approx D\,a^2x^2\,(1 - ax). $$ {#eq:apx-well}
<!-- chb:allow U003 pure numbers, or the stiffness of a spring, and not the quantities with these letters elsewhere -->
The first part is the parabola, with $\tfrac{1}{2}k_\mathrm{s} = Da^2$. The bracket says how wrong it is: by the share $ax$.
:::

::: lean der:apx-well
<!-- chb:allow U003 pure numbers, and not the quantities with these letters elsewhere -->
**A computer checked this.** Lean checked on which side the parabola is wrong. For a stretch the true $E$ lies below the parabola, but above the right side of @eq:apx-well. So the parabola is too high by less than the share $ax$ of itself. When the bond is pressed together, the true $E$ lies above both. The Morse curve went in as it is, and a real bond follows it only roughly. Lean also checked @der:apx-bound, for any number of terms. The sums jump over the true value from one side to the other, and each one misses it by less than the first term that was left out.
:::

For hydrogen $D = 458$ kJ/mol, and $k_\mathrm{s} = 0.347$ kJ/mol per pm² gives $a = \sqrt{k_\mathrm{s}/2D} = 0.0195$ per picometre. So $ax$ is $x$ divided by 51 pm. A stretch of 5 pm should make the spring wrong by about a tenth, and 10 pm by about a fifth. The table takes the true curve, and not the formula:

| Stretch $x$, pm | Spring, kJ/mol | Bond, kJ/mol | Spring against bond |
| --- | --- | --- | --- |
| −10 | 17.3 | 21.8 | 20 percent too low |
| −5 | 4.3 | 4.8 | about 10 percent too low |
| +5 | 4.3 | 3.9 | 11 percent too high |
| +10 | 17.3 | 14.1 | 23 percent too high |
| +40 | 277 | 132 | more than twice as much |

The estimate was good. It even has the right signs: a bond is harder to press together than its spring, and easier to stretch.

Now the question of the whole chapter: small against what? Look at the first two rows of @fig:apx-spring. A hydrogen molecule can never rest on the floor. It has at least 26 kJ/mol, as you saw in @sec:bon-two-numbers. On the true curve this energy reaches from 11 pm on the short side to 14 pm on the long side. For the spring it would be 12 pm on both. So even the quietest hydrogen molecule is a bad spring, wrong by a third at its widest. Heavy atoms move much less, and for them the spring is a good stand-in.

::: figure fig:apx-spring {fig=f1-12-spring width=1}
One pair of hydrogen atoms at four distances, with the energy that the spring asks for and the energy that the bond asks for. The distances are to scale, and the sizes of the circles are not. A spring never breaks. A bond does.
:::

@fig:apx-spring shows the last limit. A spring pulls harder and harder, the longer you make it. A bond gives up. The stiffness does not tell you how much energy it takes to break it, for this number is far away from the lowest point. The tangent does not know the curve, and the parabola does not know it either.

The pendulum is the same story once more, and you can see it with your eyes. The force that brings it back is the weight times $\sin\theta$, and nearly every book puts $\theta$ in its place. The missing term is $\theta^3/6$, so the error is the share $\theta^2/6$. At 10° the angle is 0.1745 in radians, and the share is half a percent. At 30° it is nearly 5 percent. @fig:apx-pendulum shows both.

::: figure fig:apx-pendulum {fig=f1-12-pendulum width=1}
(a) A small and a large swing of one pendulum. The upright dashed line is the place of rest. (b) How much the angle $\theta$ is larger than its sine, in percent. The dashed curve is the estimate $\theta^2/6$ from the first missing term.
:::

::: check chk:one-more-term
1. Find $\mathrm{e}^{-0.2}$ with three terms, without a calculator. Between which two numbers does the true value lie?
2. The series of $\cos x$ begins with $1 - \tfrac{1}{2}x^2$. Which two facts about the curve at $x = 0$ does this tell you?
3. You need $\ln(1.05)$ with an error below 0.0001. Is $x - \tfrac{1}{2}x^2$ enough?
4. Two molecules have the same stiffness $k_\mathrm{s}$. Do they need the same energy to break?
5. A bond in a hot molecule stretches further than it shrinks. So on average it is a little longer than the distance at the lowest point. Would this also be true for a perfect spring?
:::

In this section a curve was given, and we chose how many terms to keep. In chemistry it is often the other way round. An equation stands on the paper with all its terms, it is hard to solve, and you would like to throw one of them out. Which one may go?
