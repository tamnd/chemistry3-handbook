---
title: The tangent stands in
---

Look at the two people with the polonium once more, and give them 200 days instead of 30. @fig:apx-polonium shows how their curves part. The line and the exponential leave the top together, in the same direction. Then the exponential bends away, because there is less and less polonium that can decay. The line cannot know this. It goes on losing half a percent of the *first* amount every day.

::: figure fig:apx-polonium {fig=f1-12-polonium width=1}
The same two curves for 300 days. The grey box is the window of @fig:apx-first-month. The line is at zero after 200 days, and later it is below zero, which no amount can be.
:::

Where does the line come from? The half-life of polonium-210 is 138.376 days [@lnhb], so
$$ k = \frac{\ln 2}{\qty{138.376}{d}} = \qty{0.0050091}{1/d}. $$
The share that is left is $\mathrm{e}^{-kt}$. At $t = 0$ its height is 1, and its slope is $-k$. The line $1 - kt$ has the same height and the same slope there. It is the tangent of the curve at the start.

## A line in place of a curve {#sec:apx-tangent}

In @sec:slo-zoom you looked at a curve through a magnifying glass, and it became straight. Now turn this around. If the curve is nearly its tangent close to a point, then you may *compute* with the tangent there. For a line you need two numbers, the height and the slope. Then every other value is one multiplication and one sum.

::: definition def:apx-linear (Linear approximation) {lean="none: a definition, with nothing to prove"}
Take a quantity $f$ that depends on $x$, with a derivative at the point $x_0$. For a small step $\Delta x$ away from this point, the **linear approximation** is
$$ f(x_0 + \Delta x) \approx f(x_0) + \frac{\mathrm{d}f}{\mathrm{d}x}\,\Delta x, $$ {#eq:apx-tangent}
with the derivative taken at $x_0$. It puts the tangent at $x_0$ in place of the curve.
:::

With $f = \mathrm{e}^{-kt}$ and the point $t = 0$ this is $\mathrm{e}^{-kt} \approx 1 - kt$. The wavy sign $\approx$ says "about". It is an honest sign, but it does not say how much. Put some days in:

| Days $t$ | $kt$ | Line $1 - kt$ | Curve $\mathrm{e}^{-kt}$ | Gap |
| --- | --- | --- | --- | --- |
| 10 | 0.050 | 0.9499 | 0.9511 | 0.0012 |
| 20 | 0.100 | 0.8998 | 0.9047 | 0.0049 |
| 40 | 0.200 | 0.7996 | 0.8184 | 0.0188 |
| 80 | 0.401 | 0.5993 | 0.6698 | 0.0706 |
| 160 | 0.801 | 0.1985 | 0.4487 | 0.2501 |

Look at the last column. Each row has twice the time of the row above. Is the gap twice as large? No. It is nearly four times as large, at least in the first rows. Two times the time, four times the gap: this is how a *square* grows.

@fig:apx-three-views puts the source beside the two formulas.

::: figure fig:apx-three-views {fig=f1-12-tangent-three-views width=1}
A source with 100 atoms in place of the many of a real one. After 100 days about 61 are left. The line says 50, because it takes away as many atoms on the last day as on the first. Which atoms are gone is left to chance.
:::

## How wide is the gap? {#sec:apx-gap}

To see the gap, you need the exact curve. But the whole point of the line was to do without it. So we want a bound: a simple number that the gap cannot pass. It comes from one idea. When two quantities start together and one always climbs faster, it stays ahead.

::: derivation der:apx-tangent (The gap between $\mathrm{e}^{-kt}$ and its tangent)
Write $u = kt$, a pure number above zero, and call the gap $D$:
<!-- chb:allow U003 D is the gap here, a pure number, and not a length -->
$$ D = \mathrm{e}^{-u} - (1 - u). $$
At $u = 0$ it is $1 - 1 = 0$. Its slope is
$$ \frac{\mathrm{d}D}{\mathrm{d}u} = 1 - \mathrm{e}^{-u}. $$
*First step.* For $u > 0$ the exponential is less than 1, so this slope is above zero. The gap starts at zero and climbs, so $D > 0$. In other words, the curve is above its tangent:
$$ \mathrm{e}^{-u} > 1 - u. $$
*Second step.* Turn this line around, and it reads $1 - \mathrm{e}^{-u} < u$. The left side is the slope of the gap. So the gap climbs more slowly than anything with the slope $u$. The quantity $u^2/2$ has this slope, and it starts at zero too. So $D$ stays below it. Together:
$$ 0 \;<\; \mathrm{e}^{-kt} - (1 - kt) \;<\; \frac{(kt)^2}{2} \qquad \text{for } kt > 0. $$ {#eq:apx-gap}
:::

::: lean der:apx-tangent
**A computer checked this.** Lean checked both sides of @eq:apx-gap for every $kt$ above zero. The proof is about the exponential. Whether a real substance decays like an exponential is a question for an experiment.
:::

Two things are in this line. It says on which side you are wrong: the straight line is always too low. And it says how much at the most: half of the square of $kt$. You can work this out without a single exponential. For 20 days it is $0.1002^2/2 = 0.0050$, and the table has 0.0049. @fig:apx-gap draws the gap and its bound.

::: figure fig:apx-gap {fig=f1-12-gap width=1 interactive=tangent-gap}
(a) The gap at 40 and at 80 days, as an upright bar between the line and the curve. (b) The bars on their own, enlarged, for every tenth day. The dashed curve is the bound $(kt)^2/2$.
:::

Why a square? One factor $kt$ is there because the slope of the line is out of date. After the time $t$ the true slope has changed by about $k \cdot kt$. The other factor is there because this wrong slope has acted for the time $t$. The half comes in because the slope was not wrong from the start: it went wrong bit by bit, and on the way its mean mistake was half of the last one.

This is not special to polonium. Near a point, *every* smooth curve leaves its tangent like a square, and the number in front is half of the slope of the slope, the bend of @sec:slo-bend. Volume math3:N1 has the proof. On paper with two logarithmic axes a square is a straight line that climbs two steps for each step to the right, as in @fig:apx-gap-loglog.

::: figure fig:apx-gap-loglog {fig=f1-12-gap-loglog width=0.85}
The gap on two logarithmic axes. Ten times fewer days give a gap that is a hundred times smaller. Near 100 days the curve begins to fall below its bound.
:::

Read the figure from right to left, and it tells you why the tangent is so useful. Make the step ten times smaller. The change that you want to compute gets ten times smaller, but the mistake gets a hundred times smaller.

## For how long does the line hold? {#sec:apx-how-long}

There is no answer to this as long as nobody says what "hold" means. So say it first. Let the line be good enough as long as it is wrong by less than 1 percent of the true value.

::: example ex:apx-polonium (One percent for the polonium)
*An estimate from the bound.* The gap is at most $u^2/2$ with $u = kt$. The value is not far from 1. So ask for $u^2/2 = 0.01$. This gives $u = \sqrt{0.02} = 0.141$.

*A test.* At $u = 0.141$ the line gives 0.8590 and the exponential 0.8685. The gap is 0.0095, and this is 1.09 percent of 0.8685. That is a little too much, because the value has already dropped below 1. At 0.135 the line gives 0.8650 and the exponential 0.8737. The gap is 0.0087, and this is 1.00 percent. So the limit is $kt = 0.135$.

*The days.* $t = 0.135/(\qty{0.0050091}{1/d}) = \qty{27}{d}$. The line holds for four weeks. After 30 days it is wrong by 1.2 percent, after 60 days by 5.5 percent, and after 100 days by 18 percent.
:::

The limit is a value of $kt$ and not a time. For technetium-99m with $k = 0.1154$ per hour the same 0.135 is 70 minutes. For the 5730 years of carbon-14 it is more than a thousand years. "Small" always means small against something, and here it is $1/k$, the mean life of @def:are-mean-life. The line $1 - kt$ reaches zero exactly after one mean life.

Watch the words "percent of the true value" as well. At 200 days the gap is 0.37 of the first amount. But it is *all* of what is left, for the line says zero. The same gap can be a small part of one number and a large part of another.

## A small table of stand-ins {#sec:apx-small-table}

You will meet the same few curves again and again. For each one the tangent at an easy point is worth knowing by heart. @fig:apx-tangent-table has five. All you need is the height at the point and the slope from @sec:the-rules.

::: figure fig:apx-tangent-table {fig=f1-12-tangent-table width=1}
Five curves and their tangents at $x = 0$, with the values at $x = 0.10$. In the row of the sine the angle is counted in radians, so 0.10 is an angle of 5.7°.
:::

Take the third row. The height of $\sqrt{1+x}$ at $x = 0$ is 1. A root is the power one half, so the slope is $\tfrac{1}{2}(1+x)^{-1/2}$, and at zero this is $\tfrac{1}{2}$. The stand-in is $1 + x/2$. The root of 1.10 is then about 1.05, and the calculator says 1.0488.

How far may you go with each one? @fig:apx-range-strips answers for 1 percent of the value. The strips are far from equal. The root holds for a change of a quarter and more. The logarithm holds only up to 0.02. Is its bend so strong? No, it is as strong as that of $\mathrm{e}^x$. The reason is the value itself. Near $x = 0$ the exponential is about 1, but $\ln(1+x)$ is about $x$, a small number. A gap of $x^2/2$ is a tiny part of 1. It is a much larger part of $x$, namely $x/2$.

::: figure fig:apx-range-strips {fig=f1-12-range-strips width=0.95}
How far from $x = 0$ the tangent stays within 1 percent of the true value.
:::

::: example ex:apx-percent (Small percentages add up)
You dilute a solution. The pipette gives 0.6 percent too much, and the flask was filled 0.3 percent too low. The new concentration is $c\,V_1/V_2$, so it changes by the factor
$$ \frac{1 + \qty{0.006}{}}{1 - \qty{0.003}{}} \approx (1 + \qty{0.006}{})(1 + \qty{0.003}{}) \approx 1 + \qty{0.006}{} + \qty{0.003}{} = \qty{1.009}{}. $$
It is 0.9 percent too high. The exact factor is 1.00903. The first step used the row $1/(1+x)$ of the table with $x = -0.003$. The second left out the product $0.006 \times 0.003 = 0.000018$, the small corner of @fig:slo-square-strips. As long as percentages are small, you add them in your head.

*The pH.* A meter reads 0.01 too high. What does this mean for the concentration $h$ of oxonium ions? The pH is $-\ln h/\ln 10$. When $h$ changes by the part $x$, the pH changes by $-\ln(1+x)/2.303 \approx -x/2.303$. So $x \approx -0.01 \times 2.303 = -0.023$. A hundredth in the pH is 2.3 percent in $h$, and you can remember this for life.
:::

## When is it gone? {#sec:apx-gone}

You owe the owner of the box an answer. The line said 200 days, and that was wrong. The exponential says never, since $\mathrm{e}^{-kt}$ is never zero. Can this be right? There is only a finite number of atoms.

Take a source with one milligram. With 210 g/mol this is $2.87\times10^{18}$ atoms. Each half-life halves the number, and $2^{61.3} = 2.9\times10^{18}$. So after 61 half-lives we expect about one atom. That is $61.3 \times 138.4$ days, or 23 years. Even then nobody can name the day. The formula gives the mean for a great many atoms, and when only a few are left, chance decides, as in Chapter 11.

So the exponential is a stand-in too. It puts a smooth curve in the place of a number that falls in steps of one. For $10^{18}$ atoms the step is far too small to see. For the last ten atoms the curve is no better than the ruler was at 200 days.

::: check chk:the-tangent-stands-in
1. Technetium-99m has $k = 0.1154$ per hour. What does the line $1 - kt$ give after 1 hour and after 6 hours? The half-life is 6.0 hours. Which of the two answers would you use?
2. For the polonium the gap at 10 days is 0.0012. Estimate the gap at 30 days in your head, without $\mathrm{e}^x$.
3. Find $\sqrt{1.06}$ without a calculator. Is your answer too high or too low, and how do you know?
4. A friend says: "For $\mathrm{e}^x$ and for $\ln(1+x)$ the gap is about $x^2/2$. So both tangents are equally good." What did the friend forget?
:::

The bound told you that the line is too low, and by how much: a little less than $(kt)^2/2$. This is a strange mistake. If you know its sign and nearly its size, why do you still make it? Add the missing piece back in.
