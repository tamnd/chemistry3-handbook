---
title: Solutions
---

## Check yourself

::: answer chk:what-best-means
1. The sums of squares are 16 and 16, so least squares finds them equally good. You may still prefer the first one, because the second could have a rogue at its last point. The sum does not tell you that, and the fourth section takes it up.
2. Yes, when all points lie on the line exactly. With two points this is always so. With measured numbers and more points it is so rare that you should ask if somebody drew the points from the line.
3. The temperature is known much better, so it is $x$, and the volume is $y$.
4. Each residual gets smaller by 1. The residuals add to zero, so the sum of squares grows by $5 \times 1^2 = 5$, from 223 to 228. For the best line, each move makes the sum larger.
:::

::: answer chk:the-line-by-completing-squares
1. $\bar{x} = 1.5$ and $\bar{y} = 4$. The $X_i$ are $-1.5$, $-0.5$, 0.5 and 1.5, so $S_{xx} = 5$. $S_{xy} = -1.5 - 1 + 3 + 10.5 = 11$. So $B = 2.2$ and $A = 4 - 3.3 = 0.7$.
2. When there are only two points, and whenever the residuals of the first and the last point of the best line are both zero. For three points or more this is an accident.
3. Each $y_i$ is divided by 60, so $S_{xy}$, $B$, $\bar{y}$ and $A$ are divided by 60 too.
4. Nothing. The mean point stays where it was, and the new $X_i$ is zero, so $S_{xy}$ and $S_{xx}$ stay the same.
:::

::: answer chk:how-sure-is-the-slope
1. In the first case $u_B$ is halved. In the second case each $X_i$ is doubled, so $S_{xx}$ is four times as large, its root is doubled, and $u_B$ is halved too.
2. $u_B = 0.058/\sqrt{82.5} = 0.0064$ g/mL.
3. Three points leave one degree of freedom, so $t_{95} = 12.71$ and the range is $5.0 \pm 5.1$. It even holds zero.
4. The constant. The slope is 1.5 uncertainties from 1, which happens often. The constant is 3 uncertainties from 0, so the new scale probably shows 0.03 g too much at every mass.
:::

::: answer chk:look-at-what-is-left
1. A bow, open to the top. The points follow a curve, so use a shorter range or fit a curve. With only eight points, check first that the bow is larger than the scatter of repeated readings.
2. They add up to zero, so if one is positive, at least one other is negative.
3. It is zero. The ten points at $x = 8$ only fix the height of the line there, at their mean. The far point fixes the rest, so the line goes through it exactly.
4. The instrument may have drifted during the work. Since the concentration rose with time, she cannot tell a curve from a drift. She should have measured the standards in a mixed order, or some of them again at the end.
:::

::: answer chk:reading-back
1. $x_0 = (0.42 - 0.02)/0.10 = 4.0$ mg/L. The reading brings $0.005/0.10 = 0.05$ mg/L.
2. Here $u/B = 0.2$ mg/L, $\bar{x} = 6$ and $S_{xx} = 40$. At 6 mg/L: $0.2\sqrt{1 + 1/5} = 0.22$ mg/L. At 12 mg/L: $0.2\sqrt{1 + 1/5 + 36/40} = 0.29$ mg/L. The second one lies beyond the last standard, where no point tests the line.
3. The piece of the line stays, $1/N$ and the distance term. So does each error that all readings share, such as a slow change of the sample.
4. Dilute it by a known factor so that it falls between the standards, best near their mean. Read it again, and multiply the result by the factor. Or make a stronger standard, and test with the residuals that the line still holds there.
:::

::: answer chk:what-r-squared-says
1. $r^2 = 1 - 2/50 = 0.96$. In the other unit both sums are a million times as large, so $r^2$ is the same.
2. You cannot tell from $r^2$. Anna's range is ten times as long, and this raises her $r^2$ also if she reads worse. With evenly spaced standards and the same scatter, Binh's rest would be about 100 times as large a part of the total as Anna's. It is only four times as large, so Binh's readings scatter less. Ask for the scatter $u$ of both, and for the residuals.
3. All $y_i$ are equal to their mean, so the total is zero, and the formula says $0/0$. There was nothing for the line to take away, so the question has no answer. The line is still perfect.
4. The first part, $S_{xx}B^2$, grows with $B^2$, and the rest stays the same. So the rest is a smaller part of the total, and $r^2$ is larger.
:::

::: answer chk:where-to-put-the-points
1. Even spacing: the distances from 5 are 5, 3, 1, 1, 3, 5, so $S_{xx} = 70$ and $u_B = 0.120\,u$. Three at each end: $S_{xx} = 6 \times 25 = 150$ and $u_B = 0.082\,u$.
2. The mean is 19.2, so the point at 100 is 81 out and the others 14 to 18. Its square is 6534 of the 7851 units of $S_{xx}$, and the slope is almost its reading divided by its amount. If it is 3 percent too high, the slope is about 3 percent too high, and the small standards cannot correct it.
3. The third has the weight $1/2^2 = 1/4$.
4. Each of them, if you take the readings in a mixed order and write the order down. Then draw the residuals against the order. If you go from small to large, the drift goes into the slope, and no plan shows it.
:::

## Problems

::: answer exr:fit-four-points
The best line is $y = 0.8 + 1.9\,x$. The water gets $1.9 \pm 0.2$ °C warmer in a minute.
:::

::: solution exr:fit-four-points
$\bar{x} = 3$ and $\bar{y} = 6.5$. The $X_i$ are $-2$, $-1$, 1 and 2, so $S_{xx} = 10$ and $S_{xy} = -6 - 4 + 9 + 20 = 19$. Then $B = 1.9$ and $A = 6.5 - 5.7 = 0.8$. The line has the heights 2.7, 4.6, 8.4 and 10.3, and the residuals are $+0.3$, $-0.6$, $+0.6$ and $-0.3$. They add to zero. Their squares add to 0.90, so $u = \sqrt{0.90/2} = 0.67$ °C and $u_B = 0.67/\sqrt{10} = 0.21$ °C per minute.
:::

::: answer exr:fit-four-stories
(a) is the third story, (b) the fourth, (c) the second and (d) the first.
:::

::: solution exr:fit-four-stories
(a) is a fan. An error of 3 percent is small for a weak solution and large for a strong one. Each glass has a few more or a few fewer particles of dye than it should, always the same share of them. (b) has no order. The particles are right in number, and the light is right too. Only the reading jumps, by the same step at each point. (c) has a rogue. In a flask with too much water the same particles have more room, so there are fewer in the way of the light, and the point lies below the line. (d) is a bow. In a dark solution the particles take nearly all the light. More particles find nothing left to take, and the signal bends towards a ceiling.
:::

::: answer exr:fit-dispenser
No. The pump lets out 0.6 percent less than its scale says. The constant shows no push that is the same for all volumes.
:::

::: solution exr:fit-dispenser
The slope should be 0.9982. It is $0.0062/0.0021 = 3.0$ uncertainties away. With twelve points there are ten degrees of freedom, and $t_{95} = 2.23$. The range is $0.9920 \pm 0.0047$, or 0.9873 to 0.9967, and 0.9982 is outside. The pump gives $0.9920/0.9982 = 0.994$ of what it says. The constant is a third of its uncertainty from zero, so there is no sign of a fixed amount that is lost with every stroke. Correct the scale by a factor, not by a step.
:::

::: answer exr:fit-rogue-out
$y = 4.006 + 0.3454\,x$, with $u = 0.0031$. The rogue lies 4.24 above this line, which is more than a thousand times $u$. You may not drop it only for this.
:::

::: solution exr:fit-rogue-out
The sums are $\sum x_i = 86$ and $\sum y_i = 69.76$, so $\bar{x} = 8.6$ and $\bar{y} = 6.976$. $S_{xx} = 92.4$ and $S_{xy} = 31.914$, which gives $B = 0.3454$ and $A = 4.006$. The squares of the residuals add to $7.6 \times 10^{-5}$, so $u = 0.0031$. At $x = 13$ the line has the height 8.496, and the rogue lies $12.74 - 8.50 = 4.24$ above it. No scatter of this size makes such a point. So something else happened there: a slip of the pen, another sample, or something new. Look for the cause, and if you report the line of the ten, report the eleventh beside it. Anscombe made these numbers up, so here there is no cause to find.
:::

::: answer exr:fit-read-a-colour
$5.00 \pm 0.04$ mg/L. Three more readings of the unknown help more.
:::

::: solution exr:fit-read-a-colour
$\bar{x} = 4$, $\bar{y} = 0.242$, $S_{xx} = 40$ and $S_{xy} = 2.398$. So $B = 0.05995$ L/mg and $A = 0.0022$. The residuals are 0.8, $-3.1$, 4.0, $-1.9$ and 0.2 thousandths, and $u = 0.0032$. The mean signal of the unknown is 0.3017, and $x_0 = 0.2995/0.05995 = 5.00$ mg/L. With $u/B = 0.053$ mg/L,
$$ u(x_0) = \qty{0.053}{}\sqrt{\frac{1}{3} + \frac{1}{5} + \frac{\qty{1.0}{}^2}{40}} = \qty{0.039}{}\ \mathrm{mg/L}. $$
Two more standards change $\frac{1}{5}$ to $\frac{1}{7}$, and the result is about 0.037. Three more readings change $\frac{1}{3}$ to $\frac{1}{6}$, and it is 0.033. The larger piece is the one to work on.
:::

::: answer exr:fit-five-cups
The density is $0.790 \pm 0.004$ g/mL, so it is not water. The constant, 30.65 g, is the mass of the empty cup.
:::

::: solution exr:fit-five-cups
The table has the volumes 5, 10, 15, 20 and 25 mL and the masses 34.6, 38.5, 42.6, 46.4 and 50.4 g. $\bar{x} = 15$, $\bar{y} = 42.5$, $S_{xx} = 250$ and $S_{xy} = 197.5$. So $B = 0.790$ g/mL and $A = 30.65$ g. The residuals are 0, $-0.05$, 0.10, $-0.05$ and 0 g, so $u = 0.071$ g, $u_B = 0.0045$ g/mL and $u_A = 0.07$ g. Water has 1.00 g/mL, and that is 47 uncertainties away. The constant is what the scale shows with no liquid in the cup. Weigh the empty cup: it should have about $30.65 \pm 0.07$ g. Look at what the line did for you. You never had to weigh the empty cup to get the density.
:::

::: answer exr:fit-perfect-report
Both residuals are zero, there are no degrees of freedom, and $u$ is $0/0$. The least that helps is one more standard, somewhere in the middle.
:::

::: solution exr:fit-perfect-report
A line goes through any two points, so $r^2 = 1$ comes out for good work and for bad work. The report does not say how sure the slope is, and it cannot. A third standard near the middle is the first point that can disagree. It tests if the signal is a line at all, and it gives a first $u$. But with one degree of freedom $t_{95}$ is 12.71, so ask for five standards or more, and for the residuals. If there is no time for that, the two standards can each be read again. This gives the scatter of a reading, but it does not test the line.
:::

::: answer exr:fit-line-through-zero
$b = 1.379 \pm 0.036$ s/mg, with $N - 1$ under the line. It is no gift. You paid with the statement that the line goes through zero.
:::

::: solution exr:fit-line-through-zero
The sum of squares is
$$ \sum (y_i - bx_i)^2 = b^2\sum x_i^2 - 2b\sum x_i y_i + \sum y_i^2 = \sum x_i^2\left(b - \frac{\sum x_i y_i}{\sum x_i^2}\right)^2 + \text{the rest}, $$
and the rest has no $b$ in it. The bracket is zero at $b = \sum x_i y_i/\sum x_i^2$. For the clock, $\sum x_i y_i = 71{,}704$ and $\sum x_i^2 = 51{,}999$, so $b = 1.379$. The squares of the residuals add to 274. One number was fixed, so divide by $N - 1 = 4$: $u = \sqrt{274/4} = 8.3$ s, and $8.3/\sqrt{51{,}999} = 0.036$.

The uncertainty is small because the line has a pin at zero, far from the points, and we told the formula that this pin is exact. If the true line does not go through zero, $b$ is wrong by more than 0.036, and nothing warns you. The free line gave $1.44 \pm 0.09$, and the weighted one 1.57.
:::

::: answer exr:fit-keep-the-constant
The signal 1.50 gives 5.92 and 5.94 mg/L, and the signal 0.10 gives 0.32 and 0.40 mg/L. Keep the constant, or measure it better.
:::

::: solution exr:fit-keep-the-constant
With the constant: $(1.50 - 0.02)/0.250 = 5.92$ and $(0.10 - 0.02)/0.250 = 0.32$. Without it: $1.50/0.2527 = 5.94$ and $0.10/0.2527 = 0.40$. In the middle of the standards the choice does not matter. For the weak sample it changes the result by a quarter. "It agrees with zero" is true, but the constant agrees with 0.05 as well. To leave it out is to say that you know it is zero, and the points do not say that. Tell your colleague to read a sample without any of the substance a few times. If this gives zero with a small uncertainty, use it as one more point of the line. And a sample at 0.3 mg/L needs standards near 0.3.
:::

::: answer exr:fit-lever
The new line passes 6 above the old one at $x = 5$. The residual of the wrong point is only 4, and the good point at $x = 4$ now has the same distance, $-4$, on the other side.
:::

::: solution exr:fit-lever
Take the old line as zero, so that the points are 0, 0, 0, 0 and 10. The mean goes up by $10/5 = 2$. The slope goes up by the vote of the last point times 10, which is $\frac{2}{10} \times 10 = 2$. At $x = 5$ the line has gone up by $2 + 2 \times 2 = 6$. The residuals of the five points are $+2$, 0, $-2$, $-4$ and $+4$. So the line runs after the wrong point and covers more than half of the way. In the picture of the residuals the point with the mistake looks no worse than its neighbour, and all five look like honest scatter. A mistake at the end of a short line hides. In the middle, at $x = 3$, the same mistake moves the line by 2 and leaves a residual of 8.
:::

::: answer exr:fit-two-methods
Method 2 for the sample with 1 mg/L, in spite of its lower $r^2$. Method 1 for the one with 15 mg/L.
:::

::: solution exr:fit-two-methods
What counts is $u/B$, the scatter in units of the concentration. Method 1 has $0.0144/0.050 = 0.29$ mg/L, and method 2 has $0.156/1.20 = 0.13$ mg/L. The higher $r^2$ of method 1 comes from its range, which is ten times as long. For one reading at 1 mg/L, @eq:fit-read-back gives
$$ \qty{0.29}{}\sqrt{1 + \frac{1}{5} + \frac{9^2}{250}} = \qty{0.36}{}\ \mathrm{mg/L} \quad\text{and}\quad \qty{0.13}{}\sqrt{1 + \frac{1}{5}} = \qty{0.14}{}\ \mathrm{mg/L}. $$
At 15 mg/L method 1 gives $0.29\sqrt{1.2 + 25/250} = 0.33$ mg/L. Method 2 has no standard there. You could dilute the sample ten times and read 1.5 mg/L, but then the uncertainty is multiplied by ten too, and it is about 1.5 mg/L.
:::

::: answer exr:fit-coffee
The two missing residuals are both $+1$. Two rules tie the five residuals together, so only three of them are free.
:::

::: hint exr:fit-coffee
You know the first rule from @sec:fit-mean-point. For the second, write $d_i = (y_i - \bar{y}) - BX_i$, multiply by $X_i$ and add up. The definition of $B$ makes the sum zero. Then you have two equations for two unknowns. If three residuals are given, the other two follow, whatever the readings were.
:::

::: answer exr:fit-twice-as-wide
The band is twice as wide at $\sqrt{3S_{xx}/N}$ from the mean. For the five points this is 2.45, a little beyond the last point, which is 2 from the mean. For a million even points it is $L/2$, exactly at the ends.
:::

::: hint exr:fit-twice-as-wide
Write the height as $\bar{y} + BX$. The two pieces are separate, so $u_h^2 = u^2\left(\frac{1}{N} + \frac{X^2}{S_{xx}}\right)$. The second term is never negative, and it is zero only at $X = 0$. Twice as wide means four times the square: $\frac{1}{N} + \frac{X^2}{S_{xx}} = \frac{4}{N}$.
:::

::: answer exr:fit-root-three
$\sqrt{27/11} = 1.57$ for ten readings, as in @ex:fit-where. For a million readings the factor comes near $\sqrt{3} = 1.73$ and never reaches it.
:::

::: hint exr:fit-root-three
For plan 2 each reading is $L/2$ from the mean, so $S_{xx} = NL^2/4$. For plan 1 use $\sum X_i^2 = \sum x_i^2 - N\bar{x}^2$, which you get by multiplying out. Let the readings stand at $0, h, 2h, \dots$ with $h = L/(N-1)$. You should find $S_{xx} = \dfrac{L^2 N(N+1)}{12(N-1)}$. Test it with 0 and $L$, where $N = 2$.
:::

::: answer exr:fit-short-enough
The nine points leave a largest residual of 0.68 mV, at 5 °C. The five points from 15 to 35 °C leave 0.14 mV. For 0.1 mV the range is about 15 degrees wide, from 17 to 33 °C or so.
:::

::: hint exr:fit-short-enough
You saw in @fig:fit-ends-hide-a-curve how a smooth curve leaves its chord. Near its middle a bow looks like a parabola, and the distance of a parabola from a line grows with the square of the length. Half the range leaves a quarter of the bow, which foretells $0.68/4 = 0.17$ mV. For 0.1 mV the length must shrink by $\sqrt{0.1/0.68} = 0.38$. The slope is $-0.645$ mV for each degree over the long range and $-0.647$ over the short one.
:::

::: answer exr:fit-hidden-order
The residuals climb with the number of the run, by about 0.4 from one run to the next: the instrument drifts. Without the drift the scatter falls from 1.04 to about 0.07, and the slope stays 2.03. In rising order the slope would have been 2.43, with small residuals and no warning.
:::

::: hint exr:fit-hidden-order
Fit the line first: $B = 2.029$ and $A = 3.87$. Draw its residuals against the number of the run and not against $x$. Then take $0.4 \times (\text{run} - 4.5)$ away from each $y$ and fit again. The slope stays because the runs were mixed: multiply $\text{run} - 4.5$ by $X_i$ for each point and add up. The sum is zero, so the drift has no say in $S_{xy}$. In rising order, run and $x$ are the same number, and 0.4 goes into the slope.
:::

::: answer exr:fit-slope-of-a-log
The last point brings 93 percent of $u_B^2$. The weights are $y^2$, so that 100, 50, 25, 12.5 and 6.25 have the weights 1, $\frac{1}{4}$, $\frac{1}{16}$, $\frac{1}{64}$ and $\frac{1}{256}$. With them $u_B$ falls from 0.0033 to 0.0013 per minute. The slope is $-0.069$ per minute.
:::

::: hint exr:fit-slope-of-a-log
A small change of $y$ changes $\ln y$ by the change divided by $y$, because $\ln(y + 1) - \ln y = \ln(1 + 1/y)$, which is close to $1/y$ when $y$ is large. So the bars are 0.01, 0.02, 0.04, 0.08 and 0.16. In @der:fit-slope-error leave the $u_i$ inside the sum: $u_B^2 = \sum c_i^2 u_i^2$, with the votes $X_i/1000$. With weights, $u_B = 1/\sqrt{\sum w_i X_i^2}$, where $X_i$ is the distance from the weighted mean, 3.3 minutes. The equal errors of the readings have become unequal errors of the logarithms.
:::

::: answer exr:fit-one-hour
One good plan reads at 0, 1, 2 and 3 minutes, at 29.5 and 30.5, and at 57, 58, 59 and 60. The slope will be good to 0.0025 g per minute, about 1 percent of it. If the mean of the two in the middle lies more than about 0.3 g below the line of the others, the drying slows down. The rule that you cannot keep is the mixed order.
:::

::: hint exr:fit-one-hour
Here $x$ is the time itself, and nobody can read minute 60 before minute 1. So a drift of the scale looks like drying. Put a dry thing of about the same mass, a stone or a full jar, on the scale between the readings. If its mass changes, the scale drifts, and you can take the drift away. For the test in the middle: the mean of two readings has $0.2/\sqrt{2} = 0.14$ g, and the line of the eight others has $0.2/\sqrt{8} = 0.07$ g there. Together this is 0.16 g, and two of these are 0.3 g.
:::
