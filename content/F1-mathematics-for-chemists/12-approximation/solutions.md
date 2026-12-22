---
title: Solutions
---

## Check yourself

::: answer chk:the-tangent-stands-in
1. After 1 hour the line gives $1 - 0.1154 = 0.885$. After 6 hours it gives $1 - 0.692 = 0.308$. But 6 hours are a half-life, so 0.50 is left. The first answer is good: the exponential gives 0.891, and the line is wrong by 0.7 percent of it. The second is useless.
2. Three times the time gives about nine times the gap, $9 \times 0.0012 = 0.011$. The exact gap is 0.0107.
3. The tangent gives $1 + 0.06/2 = 1.03$. The curve of a root gets flatter and flatter, so it bends down and stays below its tangent. The answer is too high. The true value is 1.0296.
4. The value. $\mathrm{e}^x$ is about 1 near $x = 0$, and $\ln(1+x)$ is only about $x$. The same gap is the part $x^2/2$ of the first and the part $x/2$ of the second. At $x = 0.1$ this is half a percent against five percent.
:::

::: answer chk:one-more-term
1. $1 - 0.2 + 0.02 = 0.82$. The next term is $-0.2^3/6 = -0.0013$. So the true value lies between 0.8187 and 0.8200. It is 0.81873.
2. The height is 1, the slope is 0, and the bend is $-1$. So $\cos x \approx 1 - x^2/2$. There is no term with $x$, because the curve is level at 0.
3. $0.05 - 0.05^2/2 = 0.04875$. The next term is $0.05^3/3 = 0.00004$, so the answer is right to about four decimal places. The true value is 0.04879.
4. No. The stiffness is the bend at the bottom of the well. The energy to break the bond is the height of the wall far outside. Two wells can have the same bend and different depths.
5. No. The curve of a perfect spring is the same on both sides, so the atoms swing equally far in and out. The mean stays where it is. Only the missing term, which makes the well steeper inside, moves the mean outwards.
:::

::: answer chk:which-term-may-go
1. In the first equation $0.001x$ may go. Then $x = 2$, and the dropped term is 0.002 beside 4. In the second one $x^2$ may go. Then $x = 0.004$, and the dropped term is 0.000016 beside 4. The number in front does not decide this. The sizes of the terms at the solution do.
2. The short formula is about half of 6 percent too high, so 3 percent (exactly 3.1). In the pH this is 0.013.
3. Yes, if the water does not count. The short value $s$ is always higher than $h$, so $h/c$ is below 0.02.
4. The equation becomes $h^2 = 0$. The acid would give no oxonium at all, and the solution would be neutral like pure water. $K_\mathrm{a}$ is a factor there, so it has no larger term beside it.
5. The values jump from side to side, so the answer lies between 0.0297 and 0.0299. The jump got about seven times smaller, so the next value will be close to 0.0299.
:::

::: answer chk:digits-that-die
1. The gas has 0.187 g. In the worst case the difference is off by 0.002 g, and this is 1.1 percent.
2. The root is 1.000100, so the first way gives 0.000100. The second way gives $0.0002/2.0001 = 0.000099995$. The first way kept only three digits, and the second keeps all.
3. For those with $K_\mathrm{a}$ far below $c$. There the root is much larger than $K_\mathrm{a}$, and the difference loses nothing. For a large $K_\mathrm{a}$ the root is nearly equal to $K_\mathrm{a}$.
4. The step is too small. The two heights agree in nearly all their 16 digits, and the difference is mostly noise. In @fig:apx-valley the error at $10^{-15}$ is 14 percent. A step near $10^{-8}$ is far better.
5. A share of 2 percent in $c$ gives 1 percent in $h$, and this is 0.004 in the pH. The rounded $\mathrm{p}K_\mathrm{a}$ adds about as much. So 2.42 is a fair answer, and the last two digits mean nothing.
:::

## Problems

::: answer exr:apx-root-tangent
1.02, 0.98 and 10.2. All three are too high.
:::

::: solution exr:apx-root-tangent
The tangent is $1 + x/2$. With $x = 0.04$ and $x = -0.04$ it gives 1.02 and 0.98. For the third write $\sqrt{104} = 10\sqrt{1.04}$, which is about 10.2. The calculator says 1.0198, 0.9798 and 10.198. The curve of the root bends down, so it hangs below its tangent on *both* sides. A step to the left does not change the sign of $x^2$.
:::

::: answer exr:apx-twelve-steps
1. 1.12 with the tangent, 1.127 exactly: about 13 percent too strong. 2. 37 percent.
:::

::: solution exr:apx-twelve-steps
1. $1.01^{12} \approx 1 + 12 \times 0.01 = 1.12$. The exact factor is 1.1268. The tangent misses by 0.007.
2. $0.99^{100} = 0.366$, near $\mathrm{e}^{-1}$. Each step takes 1 percent of the molecules *that are still right*, and these become fewer. The sum of percentages is the tangent. In the first question the sum was 0.12, small beside 1. Here it is 1, and there the tangent is of no use.
:::

::: answer exr:apx-which-tangent
Line 2 is the tangent. Line 1 comes from two readings and is too flat. Line 3 is neither.
:::

::: solution exr:apx-which-tangent
Close to P line 2 and the curve run in the same direction, and the line stays below the curve on both sides. Line 1 meets the curve again at 5 minutes, so it goes through two readings, at 1.5 and at 5 minutes. Its slope is −0.45 mmol/L per minute, and the tangent has −0.94. The curve gets flatter with time, so a line to a later point is too flat. Line 3 passes through P and is steeper than the curve there, so it crosses it. Many lines pass through P. Only one has the right slope.
:::

::: answer exr:apx-one-percent
For about 13 hours.
:::

::: solution exr:apx-one-percent
$k = \ln 2/2.75 = 0.252$ per day. The bound $(kt)^2/2 = 0.01$ gives $kt = 0.141$, and this is 0.56 days, or 13.5 hours. With 0.135 from @ex:apx-polonium it is 12.8 hours. The eye sees a gap only when it is wider than the drawn lines. In the figure one percent of the height is thinner than that. So most people guess a day or more, and after a day the line is wrong by 3.8 percent.
:::

::: answer exr:apx-draw-terms
1. 100, −50, +12.5, −2.1. The sums are 100, 50, 62.5 and 60.4, and the true number is 60.7. 2. The line crosses out 50 circles, nature about 39. 3. The line crosses out 150 of 100 circles.
:::

:::: solution exr:apx-draw-terms
@fig:apx-ans-draw-terms has the bars. For $kt = 0.5$ each bar is much shorter than the one before, and the sum settles near 60.7. For $kt = 1.5$ the terms are 100, −150, +112.5 and −56.3 atoms, with the sums 100, −50, 62.5 and 6.3. The true number is 22.3. The second bar is longer than the first, and nothing has settled after four terms. A square with −50 atoms cannot be drawn. The drawing says at once what the formula does not: you are too far from the start.

::: figure fig:apx-ans-draw-terms {fig=f1-12-ans-draw-terms width=1}
The bars of @exr:apx-draw-terms for $kt = 0.5$ and for $kt = 1.5$. The dashed line is the true number.
:::
::::

::: answer exr:apx-i-got-a-ph
The test is missing: $s/c = 0.83$. The true pH is 3.26.
:::

::: solution exr:apx-i-got-a-ph
A formula gives a number whether its condition holds or not, and a calculator does not know the condition. The short formula holds only while a small share of the acid has split. Divide the answer by the concentration: $8.3\times10^{-4}/0.0010 = 0.83$, so the term that was dropped is not small. By @ex:apx-hf the pH is 3.26, and a pH of 3.08 looks as sensible as this one. That is why "sensible" is no test.
:::

::: answer exr:apx-base
1. $1.33\times10^{-3}$ and $1.33\times10^{-4}$ mol/L of hydroxide, with $s/c$ = 0.013 and 0.13. 2. By about 0.003 and 0.03. 3. Too high.
:::

::: solution exr:apx-base
1. $K_\mathrm{b} = 10^{-4.75} = 1.78\times10^{-5}$. The roots of $1.78\times10^{-6}$ and of $1.78\times10^{-8}$ are 0.00133 and 0.000133. As shares of $c$ they are 1.3 and 13 percent.
2. Half of the share is the error of the hydroxide, 0.67 and 6.7 percent. By @ex:apx-percent 2.3 percent are 0.01 in the pH. This gives 0.003 and 0.03. The quadratic gives 0.0029 and 0.029.
3. The short formula has too much hydroxide. The product of the two ions is fixed, so it has too little oxonium, and the pH is too high. For an acid it had too much oxonium. The mistake is the same one, seen from the other end of the scale.
:::

::: answer exr:apx-two-steps
$1.349\times10^{-3}$, then $1.255\times10^{-3}$ and $1.2615\times10^{-3}$. The true value lies between the last two, and it is $1.261\times10^{-3}$ mol/L.
:::

::: solution exr:apx-two-steps
$K_\mathrm{a} = 10^{-3.74} = 1.820\times10^{-4}$, and $x_0 = \sqrt{1.820\times10^{-6}} = 1.349\times10^{-3}$. Then $x_1 = \sqrt{K_\mathrm{a}\,(0.010 - 0.001349)} = 1.255\times10^{-3}$ and $x_2 = \sqrt{K_\mathrm{a}\,(0.010 - 0.001255)} = 1.2615\times10^{-3}$. The values jump over the true one, so it lies between $x_1$ and $x_2$.

About 12.6 percent has split. The factor is $-0.126/(2 \times 0.874) = -0.072$. The first value is about 7 percent too high. So $x_1$ should be 0.5 percent too low, and $x_2$ about 0.04 percent too high. The quadratic gives $1.2610\times10^{-3}$, and $x_2$ is 0.036 percent above it.
:::

::: answer exr:apx-small-pressure
2. Too low, by about half of $\Delta p/p$. 3. 50.1 J against 49.6 J, and 553 J against 496 J.
:::

::: solution exr:apx-small-pressure
1. Write $y = \Delta p/p$. The logarithm is $\ln\dfrac{1}{1 - y} = -\ln(1 - y) \approx y$. So the work is about $nRT\,\Delta p/p$. The gas law says $nRT/p = V$, and $V\,\Delta p$ is left.
2. The next term of $-\ln(1 - y)$ is $+y^2/2$. All the following ones have a plus as well, so $V\,\Delta p$ is too low. The part that is missing is $y^2/2$ beside $y$, the share $y/2$.
3. $nRT = 2479$ J. For $y = 0.02$ the exact work is 50.1 J and the stand-in 49.6 J, 1.0 percent too low. For $y = 0.2$ they are 553 and 496 J, and the stand-in is 10 percent too low. Both times this is $y/2$.
:::

::: answer exr:apx-four-acids
A below 1 percent, C below 5 percent, B and D more. D fails because of the water. In B 25 of 40 have split, in C one of 40.
:::

::: solution exr:apx-four-acids
1. A has $\mathrm{p}K_\mathrm{a}$ 4.76 and 0.1 mol/L, B has 2.0 and 0.01, C has 3.16 and 1, D has 9.25 and 0.00001. Compute $c/K_\mathrm{a}$, which is 5750 for A, 1 for B and 1450 for C. By @eq:apx-rule 380 is the border for 5 percent *split* and 2450 the border for 2 percent. So A is wrong by less than 1 percent (0.7) and C by a little more (1.3). B is 62 percent too high.
2. D has a huge $c/K_\mathrm{a}$, and hardly any of it splits. But $K_\mathrm{a}c = 5.6\times10^{-15}$ is less than $K_\mathrm{w}$. The short formula gives $7.5\times10^{-8}$, less oxonium than pure water has. The term that was dropped is the hydroxide. With it $h = \sqrt{K_\mathrm{a}c + K_\mathrm{w}} = 1.25\times10^{-7}$, and the short formula is 40 percent too low.
3. In B $f = 0.62$, so 25 of 40 particles have split. In C $f = 0.026$, and this is one of 40. Solution C has a hundred times more acid than B, and in the picture it looks nearly untouched.
:::

::: answer exr:apx-spring-from-curve
About 0.295 kJ/mol per pm², or 490 N/m.
:::

::: solution exr:apx-spring-from-curve
The readings are 17.5 kJ/mol on the left and 12 on the right. From $E = \tfrac{1}{2}k_\mathrm{s}x^2$ with $x^2 = 100$ they give 0.35 and 0.24. In @eq:apx-well the next term has $x^3$. It is positive on the left and negative on the right, with the same size. In the mean of the two sides it cancels. The mean is 14.75 kJ/mol, so $k_\mathrm{s} = 2 \times 14.75/100 = 0.295$ kJ/mol per pm², and $0.295 \times 1661 = 490$ N/m.

The curve was drawn with 480 N/m. The 2 percent that are left come from the term with $x^4$, which has the same sign on both sides. With readings at 5 pm it would be four times smaller, but then you would read smaller energies from the same paper. This is the valley of @sec:apx-valley again.
:::

::: answer exr:apx-ten-digits
Not even one digit is safe. The drop added about $2\times10^{-6}$ mol/L, somewhere between 1.1 and $3.4\times10^{-6}$.
:::

::: solution exr:apx-ten-digits
*First mistake.* The digits of the display were copied. A pH of 4.32 can be anything from 4.315 to 4.325. This is 1.2 percent of $h$ to each side. So the first number is $4.8\times10^{-5}$, and the second one $5.0\times10^{-5}$.

*Second mistake.* Two numbers that differ by 5 percent were subtracted, and the difference was trusted like the numbers. Each one is uncertain by about $0.06\times10^{-5}$. In the worst case the difference is uncertain by $0.11\times10^{-5}$, and it is only $0.23\times10^{-5}$.

*The sentence.* "The oxonium rose by about $2\times10^{-6}$ mol/L. With this display we know only that it is between 1.1 and $3.4\times10^{-6}$ mol/L." To know more, the student needs a display with one more digit, or a larger drop.
:::

::: answer exr:apx-four-digits
1. $1\times10^{-7}$ mol/L. 2. $1.404\times10^{-7}$ mol/L. 3. Hardly one digit against three.
:::

::: solution exr:apx-four-digits
1. The root is $R = 7.118\times10^{-4}$. The difference is $R - K_\mathrm{a} = 0.198\times10^{-4}$, with three digits left, and $h = 9.9\times10^{-6}$. Then $c - h = 0.1\times10^{-6}$, with one digit.
2. $2K_\mathrm{a}c = 1.384\times10^{-8}$ and $K_\mathrm{a} + R = 1.404\times10^{-3}$, so $h = 9.858\times10^{-6}$. Then $h^2/K_\mathrm{a} = 1.404\times10^{-7}$.
3. The first way is 29 percent too low. Its first subtraction cost one or two digits, and the second one cost the rest. The second way is wrong by one unit of the fourth digit. Both used the same $R$, and in both it was rounded in the same place.
:::

::: answer exr:apx-one-degree
2. By 6.6 percent. 3. It says −0.35. With the tangent inside the exponent the rate is 0.26 of the first one, and exactly it is 0.23.
:::

::: solution exr:apx-one-degree
1. The slope of $\ln k$ is $E_\mathrm{a}/(RT^2)$ (@eq:slo-arrhenius). So a cooling by $\Delta T$ changes $\ln k$ by about $-u$ with $u = E_\mathrm{a}\,\Delta T/(RT^2)$. The rate is multiplied by $\mathrm{e}^{-u} \approx 1 - u$.
2. $u = 50{,}000/(R \times 298.15^2) = 0.0676$ for one kelvin. The tangent says 6.8 percent slower, and the exact ratio says 6.6.
3. For 20 kelvin $u = 1.35$. The line gives $1 - 1.35 = -0.35$, and no rate is negative. There were two tangents in question 1, one for $\ln k$ and one for $\mathrm{e}^{-u}$. The second one is broken here, since 1.35 is not small beside 1. The first one is still useful: $\mathrm{e}^{-1.35} = 0.26$. The exact ratio is 0.23. When you drop something, drop it in the place where it does the least harm.
:::

::: answer exr:apx-take-twice
Safe up to $x = \ln 2 = 0.69$ by the result, and in truth up to 2.3.
:::

::: hint exr:apx-take-twice
Climb from below, as in @der:apx-tangent. Compare the slopes first, and the slopes of the slopes before that. For the upper side begin with $\mathrm{e}^x - 1 < x\,\mathrm{e}^x$. Why is this true?
:::

::: solution exr:apx-take-twice
All the quantities here are zero at $x = 0$. So the one with the larger slope stays ahead.

*The lower side.* For $x > 0$ we have $\mathrm{e}^x > 1$. The left side is the slope of $\mathrm{e}^x - 1$, and the right side is the slope of $x$. So $\mathrm{e}^x - 1 > x$. These are the slopes of $\mathrm{e}^x - 1 - x$ and of $x^2/2$. So the first is larger again, and one more climb gives $M > x^3/6$.

*The upper side.* The slope of $x\,\mathrm{e}^x$ is $\mathrm{e}^x + x\,\mathrm{e}^x$, which is more than $\mathrm{e}^x$. So $\mathrm{e}^x - 1 < x\,\mathrm{e}^x$. The slope of $\tfrac{1}{2}x^2\mathrm{e}^x$ is $x\,\mathrm{e}^x$ and something positive, so $\mathrm{e}^x - 1 - x < \tfrac{1}{2}x^2\mathrm{e}^x$. In the same way $M < \tfrac{1}{6}x^3\mathrm{e}^x$.

*How far.* The miss is less than twice the term while $\mathrm{e}^x < 2$, so up to $x = 0.69$. In the figure the miss reaches 2 only at $x = 2.3$. The bound is true but generous. For a small $x$ the miss is about $1 + x/4$ times the term, since the next term of the series is $x^4/24$.
:::

::: answer exr:apx-best-step
1. By the square. 3. A step near $10^{-5}$, with 10 to 11 good digits.
:::

::: hint exr:apx-best-step
Write the series for the two heights, one with $+s$ and one with $-s$, and subtract. In the drawing each power of $s$ is a straight line. You need one point and the climb for each side of the valley.
:::

:::: solution exr:apx-best-step
1. A tenth of the step gives a hundredth of the error, so it falls with $s^2$. By @eq:apx-second the two heights are $f + f's + \tfrac{1}{2}f''s^2$ and $f - f's + \tfrac{1}{2}f''s^2$, where the marks stand for the slope and the bend. In the difference the bend cancels. What remains comes from the cube, and for $\mathrm{e}^x$ it is the share $s^2/6$. With $s = 0.1$ this is 0.00167.
2. The right side is a line that climbs two steps up for one step to the right. It passes through 0.00167 at $s = 0.1$. The left side falls one step for each step to the right, and it passes through $10^{-6}$ at $s = 10^{-10}$. @fig:apx-ans-best-step shows both.
3. The lines meet where $s^2/6 = 10^{-16}/s$, so $s^3 = 6\times10^{-16}$ and $s = 8\times10^{-6}$. The lowest point of the sum lies near it, at $s = \sqrt[3]{3\times10^{-16}} = 7\times10^{-6}$. The error there is $2\times10^{-11}$, between 10 and 11 good digits.

One more point on the other side has bought you more than two digits, with the same computer. The best step got *larger*, because the bend no longer disturbs.

::: figure fig:apx-ans-best-step {fig=f1-12-ans-best-step width=1}
The two valleys of @exr:apx-best-step. The green dots were computed with 16 digits. The lines are $s^2/6$ and $10^{-16}/s$.
:::
::::

::: answer exr:apx-one-partner-in-excess
1. Between 0.500 and 0.536. 3. $n$ = 20 is enough.
:::

::: hint exr:apx-one-partner-in-excess
A can use up at most $[\ce{A}]_0$ of the B. For the second question divide the rate equation by $[\ce{A}]$. Then the slope of $\ln[\ce{A}]$ stands on one side, and the area under $[\ce{B}]$ gives its change.
:::

::: solution exr:apx-one-partner-in-excess
1. $[\ce{B}]$ starts with $n[\ce{A}]_0$. It can fall by $[\ce{A}]_0$ at most, to the share $1 - 1/n$. So the share of A lies between $\mathrm{e}^{-u}$ and $\mathrm{e}^{-u(1 - 1/n)}$. At $u = \ln 2$ with $n = 10$ this is $0.500$ and $2^{-0.9} = 0.536$. No equation had to be solved for this.
2. By the simple formula the part $1 - \mathrm{e}^{-s}$ of A is gone when $u$ has the value $s$. As much B is gone, so $[\ce{B}]/[\ce{B}]_0 \approx 1 - (1 - \mathrm{e}^{-s})/n$. The slope of $\ln[\ce{A}]$ against $s$ is minus this number. The area from 0 to $u$ is
$$ \ln\frac{[\ce{A}]}{[\ce{A}]_0} \approx -\int_0^u\left(1 - \frac{1 - \mathrm{e}^{-s}}{n}\right)\mathrm{d}s = -u + \frac{u - 1 + \mathrm{e}^{-u}}{n}. $$
3. At $u = \ln 2$ the fraction is $(0.693 - 1 + 0.5)/n = 0.193/n$. The share is larger than one half by the factor $\mathrm{e}^{0.193/n} \approx 1 + 0.193/n$. For 1 percent $n$ must be 19.3, so take 20. For $n = 10$ the formula gives 0.5098, and the exact solution 0.5096.

The error grows with time. After five half-lives $u = 3.47$, and the fraction is $2.5/n$. Then even $n = 20$ leaves an error of 13 percent, but of an amount that is only 3 percent of the start.
:::

::: answer exr:apx-when-steps-fail
2. $c/K_\mathrm{a} = 0.75$. 3. The factor is $-2(1 - f)/f$, and the steps settle when more than two thirds have split.
:::

::: hint exr:apx-when-steps-fail
For the second question use @eq:apx-rule. For the third do the same as in @der:apx-steps: put in $x_\text{old} = h(1 + e)$, and leave out $e^2$.
:::

::: solution exr:apx-when-steps-fail
1. The upright lines go from the old value on the diagonal to the curve. That is one use of @eq:apx-steps. The level lines carry the new value back to the diagonal, where it becomes the old value for the next round. On the left the path winds inwards to the crossing, which is the answer. On the right it starts close to the answer and winds outwards. The curve is steeper than the diagonal there.
2. With $f = 2/3$ @eq:apx-rule gives $c/K_\mathrm{a} = (1/3)/(4/9) = 0.75$. The short formula is $s = \sqrt{K_\mathrm{a}c}$. When $c$ is less than $K_\mathrm{a}$, this is more than $c$. Then $c - s$ is negative and has no root. So between $0.75\,K_\mathrm{a}$ and $K_\mathrm{a}$ the steps would settle, but the short formula is a bad place to start from. Begin with $2c/3$ there. Even so, it goes slowly: for six good digits the steps need about 60 rounds near $c = K_\mathrm{a}$ and about 200 at $0.8\,K_\mathrm{a}$. The quadratic is the better way.
3. Put in $x_\text{old} = h(1 + e)$ and use $h = c - h^2/K_\mathrm{a}$:
$$ x_\text{new} \approx c - \frac{h^2}{K_\mathrm{a}}(1 + 2e) = h\left(1 - \frac{2h}{K_\mathrm{a}}\,e\right). $$
From @der:apx-steps we have $K_\mathrm{a}/h = f/(1 - f)$, so the factor is $-2(1 - f)/f$. It is smaller than 1 in size when $2 - 2f < f$, so for $f > 2/3$. The two ways share the work between them, and the border is the same. At the border itself neither of them settles, and you take the quadratic.
:::
