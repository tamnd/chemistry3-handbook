---
title: Solutions
---

## Check yourself

::: answer chk:one-reaction-one-rate
1. Ammonia grows by 0.40 mol/L in an hour, two for each three of hydrogen. The rate is 0.20 mol/(L h).
2. 0.40 mol/(L h). One turn of this equation is half a turn of the other, so the counter goes twice as fast. The vessel does not notice.
3. The curve that falls is A. Of the two that rise, the steeper one is C, and it ends one and a half times as high as B.
4. The second term. The volume falls, so $\mathrm{d}V/\mathrm{d}t$ is negative, and with the minus sign in front the term is positive.
:::

::: answer chk:from-a-signal-to-an-amount
1. One half: $(0.10 - 0.45)/(0.10 - 0.80) = 0.5$.
2. A straight, flat line. Here $b = 0$: the signal is a sum, and it is blind. Take light of another colour.
3. By a factor of 4, because $10^{35.6/59.2} = 4.0$. The size by itself does not tell if it went up or down; the sign of the change does.
4. The scale follows the open cup that gives off a gas. The photometer follows the colour that fades. The pH electrode follows the reaction that uses hydrogen ions, and its numbers must first go back through the logarithm.
:::

::: answer chk:a-slope-from-noisy-points
1. The error from the jumps falls to a half. The error from the bend becomes four times as large.
2. Use points that are further apart, from the same record, with the wanted time in the middle. Or fit a line to a longer piece.
3. $kh = \sqrt[3]{0.03} = 0.31$, so $h$ = 31 s to each side.
4. The choice in the middle. With the nearest points the jump of the readings decides, and with the farthest ones the line cuts across the bend.
:::

::: answer chk:the-first-minutes
1. About 3 percent, half of the part that has reacted.
2. The mean of $c_0$ and $0.94\,c_0$ is $0.97\,c_0$, so the chord now belongs to its own middle. The error falls from 3 percent to less than 0.1.
3. At the start there is no product. This is good when you want to see what A and B do by themselves. It is bad if you stop there, because a product that slows the reaction down stays unseen.
4. The tangent at the start goes from 0.080 mol/L down to zero at 20 min, so $r_0$ is 4.0 mmol/(L min). If you used a chord to 2 min, 10 percent had reacted, and you read about 3.8.
:::

::: answer chk:what-the-instrument-hides
1. $\tau$ = 2 s, because 37 percent of the change are still missing. It shows the reaction 2.0 s late, by $-\ln(1 - 0.02)/0.01$.
2. That you measured the mixing, at least in part. A rate constant does not know how fast you stir.
3. Only that the reaction is not slower than this. A slower reaction would show its own tail.
4. After a few response times the reading is the true curve times a fixed number. A fixed factor moves the line of the logarithm up and does not turn it.
:::

## Problems

::: answer exr:rat-four-slopes
$\ce{NH3}$ falls by 0.060, $\ce{O2}$ by 0.075, and $\ce{NO}$ grows by 0.060 mol/(L s). The rate is 0.015 mol/(L s).
:::

::: solution exr:rat-four-slopes
Divide by the number in front: $0.090/6 = 0.015$ mol/(L s). This is the rate. $\ce{NH3}$ falls by $4 \times 0.015 = 0.060$, $\ce{O2}$ falls by 0.075, and $\ce{NO}$ grows by 0.060 mol/(L s).
:::

::: answer exr:rat-which-signal
(a) and (d) are sums. The others are not.
:::

::: solution exr:rat-which-signal
(a) and (d) are sums. (d) needs the pressure and the temperature to stay as they are. (b) is a logarithm: compute $10^{-\mathrm{pH}}$ first. (c) is not a sum: take the logarithm of the light first, and the absorbance is one. (e) is nothing in particular. The phone bends the brightness, so you need known colours beside the sample to straighten it.
:::

::: answer exr:rat-five-hundredths
1.1 mmol, about $7 \times 10^{20}$ molecules, a bubble of 28 mL.
:::

::: solution exr:rat-five-hundredths
$0.05/44.0 = \qty{1.1e-3}{mol}$, or about $7 \times 10^{20}$ molecules. At 24.8 L/mol this is 28 mL. It is a bubble a little smaller than a table tennis ball. A scale that jumps by 0.01 g misses a bubble of 6 mL, and that is still a big one.
:::

::: answer exr:rat-chord-eight
By 4 percent and by 8 percent. Ten repeats do not change this.
:::

::: solution exr:rat-chord-eight
For order one $0.08/(-\ln 0.92) = 0.959$, so 4 percent too low. For order two $1 - 0.08 = 0.92$, so 8 percent too low. The mean of ten runs has less scatter, and it is too low by the same 4 or 8 percent.
:::

::: answer exr:rat-battery
$\qty{2.6e-6}{mol}$ in a second and 0.61 g in an hour.
:::

::: solution exr:rat-battery
The current is 0.50 A, half a coulomb in a second. Each zinc atom gives two electrons, so $n = 0.50/(2 \times \const[5]{F}) = \qty{2.6e-6}{mol}$ in each second. In an hour this is 9.3 mmol, or 0.61 g. An ammeter counts electrons in a time, so it shows a *rate* and not an amount. Here you would need a sum over the time to get the amount, the other way round than with a scale.
:::

::: answer exr:rat-steady-drop
4.8 mmol/(L min), or \qty{8.0e-5}{mol/(L s)}.
:::

::: solution exr:rat-steady-drop
In each minute 10 mL bring 5.0 mmol of A. The volume grows by 10 mL, and to keep 0.020 mol/L in these new 10 mL, 0.2 mmol of A must stay. The other 4.8 mmol react. In 1.00 L this is $r = 4.8$ mmol/(L min) $= \qty{8.0e-5}{mol/(L s)}$. As a formula, $r = (c_\mathrm{in} - c)\,\frac{1}{V}\,\mathrm{d}V/\mathrm{d}t$. The one who says "nothing reacts" took the slope of the concentration for the rate. A level that does not move only says that as much goes as comes.
:::

::: answer exr:rat-noise-and-distance
$h = u/(\sqrt{2}\,u_\mathrm{slope})$. For 1 percent it is 120 s, and that is longer than the tablet lives.
:::

::: solution exr:rat-noise-and-distance
From @eq:rat-noise-of-slope, $h = u/(\sqrt{2}\,u_\mathrm{slope})$, and the two points are $2h$ apart. One percent of 5 mg/s is 0.05 mg/s, so $h = 8.5/(1.414 \times 0.05) = 120$ s. The tablet is gone after 90 s, so this cannot be done. A scale with one more digit would give $h$ = 12 s. Many readings on one line help too: the 41 seconds of @sec:rat-many-points gave 2.5 percent. And no slope of one tablet can be better for "tablets" than the tablets are equal.
:::

::: answer exr:rat-run-11
A line through zero: order one, with $k$ about 0.0076 per minute.
:::

::: solution exr:rat-run-11
The slopes are 1.47, 0.895 and 0.583 mmHg/min at 60, 120 and 180 minutes, and 0.343 at 240. The pressures there are 186.8, 117.8, 74.4 and 47.3 mmHg. The graph of slope against pressure is a straight line through zero: half the pressure, half the slope. So $r = kp$, order one. The quotients are 0.0079, 0.0076, 0.0078 and 0.0072 per minute, and their mean is 0.0076. The authors give 0.00754. You found a law without a logarithm and without an end point. *What the molecules do:* each one has the same chance to fall apart in the next minute, however many others there are.
:::

::: answer exr:rat-pressure-falls
28.0, 28.0 and 12.0 kPa; 1.2 kPa/min; the gauge stops at 40.0 kPa, and 70 percent are still to come.
:::

::: solution exr:rat-pressure-falls
One turn takes two molecules and gives one, so the gauge falls by as much as one turn. It fell by 12.0 kPa. Ethene and hydrogen have 28.0 kPa each, and ethane has 12.0. The mean rate is 1.2 kPa/min. It will stop at 40.0 kPa, if the reaction goes to its end. By the formula $(40 - 68)/(40 - 80) = 0.70$ is still to come, and 28.0 of 40.0 kPa is the same number.
:::

::: answer exr:rat-how-much-hides
0.47, 0.35 and 0.20 g.
:::

::: solution exr:rat-how-much-hides
The water keeps 0.030, 0.15 or 0.30 g, by $0.034 \times 44.0 = 1.5$ g for each litre. So the scale sees 0.47, 0.35 or 0.20 g. Little water hides less. Full water would hide nothing more, and this is the right part of the idea. But such water loses gas by itself, faster when the bubbles of the tablet stir it. You would trade a loss that hides for a loss that is not from the tablet.
:::

::: answer exr:rat-shared-colour
From 1.0 to 0.4, with the half at 0.7. When B goes on to C, one extent is not enough, and the curve goes down to zero.
:::

::: solution exr:rat-shared-colour
The signal begins at 1.0 and ends at 0.4. Half has reacted when it is in the middle, at 0.7, after 10 minutes. After 20 minutes it is 0.55. The boxes have 8 A; then 4 A and 4 B; then 2 A and 6 B. When B goes on to C, one extent is no longer enough. The amount of B is not $\nu\,\xi$ any more, and the first line of the derivation fails. The curve begins as before, passes 0.4 and goes on to zero.
:::

::: hint exr:rat-best-distance
Put $y = x^2$, or set the derivative of the sum of squares to zero. The powers of $x$ are $-2$ and $4$.
:::

::: answer exr:rat-best-distance
The smallest total error is $0.60\,a^{2/3}$. For half of it you need readings that are 2.8 times as good.
:::

::: solution exr:rat-best-distance
The slope is $kS$. The jumps give $\frac{aS}{\sqrt{2}\,h}$, as a part of the slope $\frac{a}{\sqrt{2}\,x}$. The bend gives $\frac{x^2}{6}$. The sum of the squares is $\frac{a^2}{2x^2} + \frac{x^4}{36}$. Its derivative is $-\frac{a^2}{x^3} + \frac{x^3}{9}$, and this is zero for $x^6 = 9a^2$, so $x = \sqrt[3]{3a}$.

At this place the sum of squares is $\frac{1}{12}(3a)^{4/3}$, and the total error is $\frac{(3a)^{2/3}}{\sqrt{12}} = 0.60\,a^{2/3}$. For $a = 0.005$ this is 1.8 percent. To make the slope twice as good, $a$ must fall by $2^{3/2} = 2.8$. With means of equal readings this takes eight times as many.
:::

::: hint exr:rat-late-exchange
Multiply the equation of the sensor by $e^{t/\tau}$. The left side is then one derivative. For the exchange, write the fraction again with $1/(k\tau)$ in place of $k\tau$, and multiply above and below by $k\tau$.
:::

::: answer exr:rat-late-exchange
The product: fully symmetric. The substance that falls, with a sensor from zero: the same shape, but another height.
:::

::: solution exr:rat-late-exchange
With the factor, $\frac{\mathrm{d}}{\mathrm{d}t}\big(S e^{t/\tau}\big) = \frac{1}{\tau}\big(e^{t/\tau} - e^{(1/\tau - k)t}\big)$. Integrate from 0, where $S = 0$, and divide by $e^{t/\tau}$:
$$ S = 1 - e^{-t/\tau} - \frac{e^{-kt} - e^{-t/\tau}}{1 - k\tau} = 1 - \frac{e^{-kt} - k\tau\,e^{-t/\tau}}{1 - k\tau}. $$
Exchange the two constants. The fraction becomes $\frac{e^{-t/\tau} - \frac{1}{k\tau}e^{-kt}}{1 - \frac{1}{k\tau}}$. Multiply above and below by $k\tau$ and change both signs, and it is the old fraction.

For the substance that falls, with a sensor that starts at zero, $S = \frac{e^{-kt} - e^{-t/\tau}}{1 - k\tau}$. The exchange gives the same curve times $k\tau$. The *shape* is still the same, and the height is not. So if you know which height one mole gives, the size of the peak decides. If you do not, you are where you were.
:::

::: hint exr:rat-correct-the-sensor
$c = S + \tau\,\mathrm{d}S/\mathrm{d}t$. Take the slope from the readings 5 s before and 5 s after.
:::

::: answer exr:rat-correct-the-sensor
82.2, 67.1 and 55.0 percent, and $k$ = 0.020 per second.
:::

::: solution exr:rat-correct-the-sensor
At 10 s the slope is $(81.8 - 96.4)/10 = -1.46$ per second, and $c = 89.5 - 5 \times 1.46 = 82.2$. At 20 s you get 67.1, and at 30 s 55.0. From 10 to 30 s this is $k = \ln(82.2/55.0)/20 = 0.020$ per second. The numbers came from a true $k$ of 0.020, where $c$ is 81.9, 67.0 and 54.9.

A jump of 1 percent in a reading gives the slope an uncertainty of $1/(\sqrt{2} \times 5) = 0.14$ per second. Times $\tau$ this is 0.7 percent, and with the jump of $S$ itself 1.2 percent together. With $\tau$ = 20 s it would be 3 percent. A correction pays with noise. If the sensor is much slower than the reaction, only noise is left.
:::

::: hint exr:rat-both-ions-leave
Subtract 0.200 first. Then look at the times in which half of the rest goes: 10 minutes for the first half, and for the second?
:::

::: answer exr:rat-both-ions-leave
Order two, with a first half of 10 minutes. The friend finds 7.5 minutes.
:::

::: solution exr:rat-both-ions-leave
Yes, a sum: a constant part and a part that is proportional to $c$. $\kappa - 0.200$ is 1.000, 0.667, 0.500, 0.333, 0.250 and 0.143. The first half takes 10 minutes, and the second half (from 0.500 to 0.250) takes 20. That is not order one. The values of $1/(\kappa - 0.200)$ are 1.0, 1.5, 2.0, 3.0, 4.0 and 7.0, a line. So order two, with $kc_0 = 0.10$ per minute.

The friend looks for the middle between 1.200 and 0.343, which is 0.772. The curve passes there at 7.5 minutes and not at 10. The error is large because a reaction of order two has a long tail: even after ten hours 1.6 percent are left. Waiting is no way to the end.

Two experiments are worth your one chance. A solution with only the other ions gives the 0.200 directly, and everything here leans on it. A second run with half of $c_0$ tests the order: the first half must then take 20 minutes. We would take the second one. It tests the law, and if the 0.200 were wrong, it would show that too, because the two runs would not fit one constant.
:::
