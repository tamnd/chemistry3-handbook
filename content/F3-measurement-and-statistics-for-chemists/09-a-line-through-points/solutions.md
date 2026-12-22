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
2. You cannot tell from $r^2$. Anna's range is ten times as long, and this raises her $r^2$ also if she reads worse. With evenly spaced standards and the same scatter, Binh's rest would be 100 times as large a part of the total as Anna's. It is only four times as large, so Binh's readings scatter less. Ask for the scatter $u$ of both, and for the residuals.
3. All $y_i$ are equal to their mean, so the total is zero, and the formula says $0/0$. There was nothing for the line to take away, so the question has no answer. The line is still perfect.
4. The first part, $S_{xx}B^2$, grows with $B^2$, and the rest stays the same. So the rest is a smaller part of the total, and $r^2$ is larger.
:::

::: answer chk:where-to-put-the-points
1. Even spacing: the distances from 5 are 5, 3, 1, 1, 3, 5, so $S_{xx} = 70$ and $u_B = 0.120\,u$. Three at each end: $S_{xx} = 6 \times 25 = 150$ and $u_B = 0.082\,u$.
2. The mean is 19.2, so the point at 100 is 81 out and the others 14 to 18. Its square is 6534 of the 7851 units of $S_{xx}$, and the slope is almost its reading divided by its amount. If it is 3 percent too high, the slope is about 3 percent too high, and the small standards cannot correct it.
3. The third has the weight $1/2^2 = 1/4$.
4. Each of them, if you take the readings in a mixed order and write the order down. Then draw the residuals against the order. If you go from small to large, the drift goes into the slope, and no plan shows it.
:::
