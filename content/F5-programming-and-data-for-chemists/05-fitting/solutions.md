---
title: Solutions
---

## Check yourself

::: answer chk:line-or-curve
1. In B: plus and minus come in a mess, and the misses are of the same size everywhere. In A there is a bow, so the shape is wrong. In C there is no bow, but the misses grow from left to right like a fan. The line may be right, and the points on the right are less exact. They need a smaller weight.
2. Up by 0.18, down by 0.22. The step down is larger.
3. Yes. An error of 3 percent of the reading is an error of 0.03 in each logarithm, at the start and at the end.
4. Only readings with a negative error are thrown away. The rest at the end is too high on average, so the line falls too slowly there. More runs do not help, because all of them have the same fault.
:::

::: answer chk:walk-downhill
1. At A the ground falls to the right, so the step goes to the right. At B, near the lowest place, the step is small and the walk has arrived. At C the ground is flat and high: the step is close to zero, and the walk has not arrived.
2. At $k = 0$ the curve is 1 at both points. The misses are −0.6 and −0.9, and the slopes are −1 and −2. So the step is $(0.6 + 1.8)/(1 + 4) = 0.48$.
3. At $t = 0$ the curve is equal to the height, whatever $k$ is. The slope for $k$ is zero there, and the one for the height is 1.
4. "Did you type 2.1 and 0.55 as the start?" With zero steps the program gave the start back. It may be the lowest place, if the numbers come from an earlier fit. The ± is not absurd here, so this is possible. Another start and a plot will tell.
:::

::: answer chk:where-you-start
1. The points rise to about 0.80, so $E = 0.80$. Half of it, 0.40, is reached after about 2 minutes, so $k = 0.693/2 = 0.35$ per minute.
2. Ten times too large. Then the curve is at its end before the second point, and no point feels $k$. That is the high plain. With a $k$ that is too small there is a slope to follow.
3. About $1/50 = 0.02$ per second.
4. All ten are lost, or the model does not fit at all. If $S$ is as large as for a flat line, there may be no wave of this kind in the signal. Look at the points before you try ten more.
:::

::: answer chk:two-models-one-curve
1. Both are allowed, since both miss by about the error of a reading. Take the one with two numbers. The second model has three more free numbers and wins only a little, as it must.
2. It will find one decay with a constant between 1.00 and 1.05, and nothing will be left over. If you ask for two, you get two numbers with an enormous ±. You can say that one decay is enough for these data. You cannot say that there is only one kind of molecule.
3. The walk did not arrive. The larger model can do all that the smaller one can, so its best $S$ is never larger. Start it from the result of the smaller model.
4. A reading of the end, after a time of five or more $1/k$. In the table of @ex:cur-how-long the step from a free to a known end is worth a factor of fourteen.
:::

::: answer chk:draw-from-your-own-runs
1. The report does not say what the ± contains. How many runs were there? Is the ± from the scatter of the points or from the scatter of the runs? You could also ask which model was used, and which numbers were held fixed.
2. The program gives the uncertainty from the scatter of the 1000 readings round the curve. The scatter from run to run needs several runs, and with one slip in the bag you draw the same run each time.
3. Runs 202, 205, 202, 204 and 204. The mean is $(0.497 + 0.584 + 0.497 + 0.522 + 0.522)/5 = 0.524$.
4. Zero. Each time he has all the slips in his hand, only in another order.
:::

::: answer chk:a-cup-for-an-hour
1. The thermometer measured 21 °C. The 26.2 °C comes out of a model that has no word for the fast loss at the start, and it moved the end to make up for that. A number that was measured beats a number that a wrong model needs.
2. The fast loss is over after a few minutes. With a reading each two minutes there would be two or three points in it, and two free numbers of the model live only there.
3. The two ways have different ideas about the errors, equal ones for the logarithms or equal ones for the pressures. Both ± are also too small, since the pressures come from a smooth curve that was drawn by hand.
4. Question 1 has half an answer. Questions 2 to 6 have none: the start, the shape of what is left, the typical miss and the error of a reading, the number that was held at 331.3 mmHg, and what the ± contains.
:::

## First steps

::: answer exr:cur-three-points
(a) The step is $0.197/1.357 = 0.145$. (b) $k = 0.645$ per minute, and $S$ falls from 0.031 to 0.0032. (c) The walk has nearly arrived.
:::

:::: solution exr:cur-three-points
(a) The table:

| $t$ | curve | miss $r$ | slope $J$ | $J r$ | $J^2$ |
| --: | --: | --: | --: | --: | --: |
| 1 | 0.607 | −0.107 | −0.607 | 0.065 | 0.368 |
| 2 | 0.368 | −0.068 | −0.736 | 0.050 | 0.541 |
| 3 | 0.223 | −0.123 | −0.669 | 0.082 | 0.448 |
| sum | | | | 0.197 | 1.357 |

(b) At 0.645 the curve has 0.525, 0.275 and 0.144. The misses are −0.025, 0.025 and −0.044, and $S = 0.0032$.

(c) The steps shrink from 0.145 to 0.024, a sixth. The one after that is 0.0003. The best value is 0.6695 per minute. @fig:cur-answer-valley shows the way.

::: figure fig:cur-answer-valley {fig=f5-05-answer-valley width=1}
The valley for the three points, with the start at 0.5 and the first three places of the walk.
:::
::::

::: answer exr:cur-start-from-a-table
(a) Start 0.05, end 0.65, height 0.60. (b) At 2 minutes, so $k = 0.35$ per minute. (c) $B + E(1 - \mathrm{e}^{-kt})$.
:::

::: solution exr:cur-start-from-a-table
(a) The first reading is the start, and the last ones change by 0.01 only, so the end is about 0.65.

(b) Half of the way is at $0.05 + 0.30 = 0.35$, and this is the reading at 2 minutes. So $k = 0.693/2 = 0.35$ per minute. Somebody who looks for half of 0.65, which is 0.33, finds a time that is a little too short.

(c) The model needs a start $B$, a height $E$ and a constant $k$. A fit gives $B = 0.051$, $E = 0.599$ and $k = 0.349$ per minute. Your three guesses were off by 2 percent or less, so the program had little left to do.
:::

::: answer exr:cur-read-the-rest
(a) A. (b) B: the shape is wrong. C: something jumped or drifted. D: a wave that the model does not have. (c) For example, the lamp became brighter during lunch.
:::

::: solution exr:cur-read-the-rest
(a) In A the signs change without a rule. That is what chance looks like.

(b) B is a bow: high at both ends and low in the middle. The model has the wrong shape, for example a straight line for a curve. C has one change from minus to plus. The first half lies too low and the second half too high, so something moved between them. D goes up and down with a period of four points. The mains, a stirrer or a pump may do this.

(c) In the morning the detector sees a little less light than after lunch, by the same amount for each reading. The lamp may have become warm and brighter, or somebody turned the glass or wiped it. In your drawing the beam is a little thicker after lunch, and nothing in the sample has changed. No model of the reaction can repair this. Measure the empty glass again after each break.
:::

::: answer exr:cur-largest-r2
(a) The polynomial, with 0.9998. It has 10 free numbers for 12 points. (b) No. (c) $B$ is not needed.
:::

::: solution exr:cur-largest-r2
(a) With ten free numbers the curve can follow nearly each point. It will fail at the next reading, as in @ex:cur-next-point.

(b) No. The curve cannot know the truth better than the readings do. If it comes closer to the points than their error, it has followed the errors.

(c) The third number brought $r^2$ from 0.9989 to 0.9990 and left the typical miss as it was. So the data do not ask for it. They do not say that $B$ is zero either. The honest sentence gives $B$ with its ±.
:::

## One more idea

::: answer exr:cur-step-for-other-models
(a) $J_i = g(t_i)$, and it does not depend on $A$. (b) $J = -t/(1 + kt)^2$. (c) Short runs cannot tell the two laws apart.
:::

::: solution exr:cur-step-for-other-models
(a) The curve is $A\,g(t)$, so it rises by $g(t)$ when $A$ grows by 1. From a start $A_0$ the misses are $y_i - A_0 g_i$, and the step is

$$ \Delta = \frac{\sum g_i (y_i - A_0 g_i)}{\sum g_i^2} = \frac{\sum g_i y_i}{\sum g_i^2} - A_0 . $$

So $A_0 + \Delta = \sum g_i y_i/\sum g_i^2$, and $A_0$ has dropped out. From each start you land at the same place, and this is the lowest one, because the parabola of the derivation is exact here.

(b) By the rule for a quotient, $J = -t/(1+kt)^2$.

(c) At $k = 0$ both slopes are $-t$. So both curves begin with the same fall, $1 - kt$, and differ first in the terms with $(kt)^2$. As long as $kt$ is small, the two laws look the same, and you need a run that goes far enough to tell them apart.
:::

::: answer exr:cur-three-false-valleys
(a) Near 0.464 and 0.536. (b) About 0.04 to 0.05 for 20 seconds and half of that for 40 seconds. (c) For 20 seconds it is just at the edge, and for 40 seconds it is not enough.
:::

::: solution exr:cur-three-false-valleys
(a) With 20 seconds the nearest false valleys lie at 0.428 and 0.571, so 0.072 away. All distances are proportional to one over the length of the run. With 40 seconds they are 0.036 away.

(b) One turn more or less in the whole run is 0.05 per second for 20 seconds. The ridge lies near there. The output shows the same: 0.46 comes home, and 0.56 does not. For 40 seconds the ridge is at 0.025. The start 0.41 came home by a lucky jump, and you should not count on that.

(c) Ten percent of 0.5 is 0.05. For 20 seconds this is on the ridge, and for 40 seconds it is behind it. So the longer run gives a more exact frequency at the end, but it needs a better start. Fit the first 10 seconds first, and use the answer as the start for the whole run.
:::

::: answer exr:cur-how-many-points
(a) 84. (b) 189. (c) The readings of one run are not free of each other.
:::

::: solution exr:cur-how-many-points
(a) Half the uncertainty needs four times as many readings, $4 \times 21 = 84$. A program gives 0.52 percent for 84 readings.

(b) With 21 readings the uncertainty is 3 percent. You want a third of it, so you need nine times as many, 189.

(c) A slow drift of the lamp or a wrong amount at the start shifts thousands of readings together. The program counts them as 10,000 free witnesses. Do the run five times, and you will see a much larger scatter.
:::

::: answer exr:cur-known-or-free-end
(a) The second and the third. (b) A slow curve that goes far down looks the same at the start as a fast one that ends soon. (c) A factor of about eight in the ± of $k$. (d) $kt$ is about 0.55.
:::

::: solution exr:cur-known-or-free-end
(a) The differences from 331.3 are 83, 10, 2.2 and 1.1 mmHg. In units of the ± this is 3.4, 1.7, 1.6 and 3.4. So the first and the last row do not agree inside twice their ±. In the first row this is a sign that the ± from four points with three free numbers is worth little. In the last row it says that the end of the paper and the end that the curve wants are not the same. The end of the paper is a computed number.

(b) The first readings fix the slope at the start, and this slope is $k$ times the end. If the end goes up by a quarter, $k$ goes down by about the same share, and the first points notice almost nothing.

(c) 0.0025 with a free end and 0.0003 with a known one, about eight times better. That is as much as 64 times more readings would give.

(d) $0.0914 \times 6 = 0.55$. This is the first column of the table in @ex:cur-how-long, where a free end makes the constant almost worthless.
:::

::: answer exr:cur-bag-with-a-die
(a) 0.524, 0.561, 0.513, 0.555, 0.530, 0.566. (b) 0.022. (c) 0.017. (d) 3125.
:::

::: solution exr:cur-bag-with-a-die
(a) The first bag has the runs 2, 5, 2, 4, 4: $(0.497 + 0.584 + 0.497 + 0.522 + 0.522)/5 = 0.524$. The others go the same way.

(b) The mean of the six means is 0.542, and their standard deviation is 0.022.

(c) $0.039/2.24 = 0.017$. The two agree as well as they can with six bags. With thousands of bags the scatter comes to 0.0155. It is a little below 0.017, because the bag has the true mean of its own five runs inside, and a small bag makes this visible. For five runs the factor is $\sqrt{4/5}$.

(d) $5^5 = 3125$. The number of different *sets*, without the order, is only 126. This is why a bag with few runs in it cannot tell you much.
:::

::: answer exr:cur-units
(a) Misses in mmHg, $S$ in mmHg², the slopes for $p_0$ without a unit, the slopes for $k$ in mmHg min. (c) Only $S$ changes.
:::

::: solution exr:cur-units
(a) The slope for $p_0$ is mmHg per mmHg, so it has no unit. The slope for $k$ is mmHg divided by (1/min), and that is mmHg min.

(b) For $p_0$: (no unit × mmHg)/(no unit) = mmHg. For $k$: (mmHg min × mmHg)/(mmHg min)² = 1/min. Each step has the unit of its number, without any help from us.

(c) All pressures get the same factor, 0.1333. The time does not change, so $k$ and its ± stay. $r^2$ is a ratio and stays. $S$ gets the factor $0.1333^2 = 0.0178$.

(d) The same data in kPa would let it stop much earlier than in mmHg. A rule for stopping must compare $S$ with something of the same unit. Our program compares it with the sum of the squares of all readings.
:::

## One step further

::: hint exr:cur-weights
For (a) you need only three products, because the first reading has the time 0. In (c), ask what a small miss of the curve becomes when you take the logarithm.
:::

::: answer exr:cur-weights
(a) 0.512 per minute. (b) 0.493 per minute. (c) The products are nearly the misses of the curve. (d) At the end. The logarithm.
:::

::: solution exr:cur-weights
(a) The $\ell$ are 0, 0.511, 0.916 and 1.609. So $k = (0.511 + 1.833 + 4.828)/14 = 0.512$.

(b) The weights are 1, 0.36, 0.16 and 0.04. Above: $0.36 \times 0.511 + 0.16 \times 1.833 + 0.04 \times 4.828 = 0.670$. Below: $0.36 + 0.64 + 0.36 = 1.36$. So $k = 0.493$, close to the 0.497 of the curve.

(c) The products are 0, −0.007, 0.033 and −0.022. A small miss $\delta$ of the curve is a miss of $\delta/y$ for the logarithm. Times $y$, it is $\delta$ again. So the weights $y^2$ undo what the logarithm did to the squares (@law:hon-weight-of-a-log). The two are not exactly the same, because the misses here are not small beside 0.2.

(d) At the end. In your drawing there may be three flashes in one minute and none in the next, although the sample hardly changed. On the paper with the logarithms these few flashes pull at the end of the line with full force.
:::

::: hint exr:cur-two-or-one
In (a), look at the signs from left to right before you look at the sizes. In (c), ask at which time the two models tell you different things.
:::

::: answer exr:cur-two-or-one
(a) A bow: the shape is wrong. (b) Neither. (c) Yes, it could. Take a reading at 20 minutes or later.
:::

::: solution exr:cur-two-or-one
(a) Plus, then three times minus, then twice plus. The largest miss is nine times the error of a reading. This model is out.

(b) The first ± is 7 percent, and the change was 64 percent. The ± holds only if the model is right. It never warns you of a wrong model.

(c) With an end $B$ the signal stays at 0.18 from about 20 minutes on: $0.72\,\mathrm{e}^{-0.245 \times 20} = 0.005$ is left of the fall. If the slow part is a decay too, the signal goes on falling. So wait until the fast part is over, and take one reading at 20 minutes and one much later. Within the first ten minutes the two models are nearly the same curve.
:::

::: hint exr:cur-stopped-at-once
In (b), one of the three numbers in the line of A is not like the others. Ask what it says about the slopes at that place.
:::

::: answer exr:cur-stopped-at-once
(a) A is on the high plain, B began at the lowest place, C is lost. B needs no repair. (b) By the ±. (c) For example: warn if a ± is larger than its number.
:::

::: solution exr:cur-stopped-at-once
(a) In A no point feels $k$, so there is no slope and no step. In B somebody had given the program a start close to the answer, perhaps the result of the last fit. In C the height goes to zero while $k$ is negative. The curve grows in place of falling, and only its tail touches the points. A new start is needed for A and C.

(b) The ± of B is a tenth of a percent, and that of A is a number with 27 digits. No step together with a small ± is a good sign.

(c) "$k$ is 300 ± 1.9 × 10²⁶: the points say nothing about this number. Choose another start." The rule behind it can be: if the ± is larger than the number itself, print a warning and not only the number.
:::

::: hint exr:cur-ten-readings
For (a), draw two curves with different heights through one point at $kt = 1$. In (b), the slope is largest where its own slope is zero. In (c), ask what the plan can never show.
:::

::: answer exr:cur-ten-readings
(a) The height and $k$ cannot be told apart with one time. (b) $t = 1/k$. (c) It cannot show that the law is wrong.
:::

::: solution exr:cur-ten-readings
(a) At a single time the curve is one number, $A\,\mathrm{e}^{-1}$. A larger height with a larger $k$ gives the same. The two are tied completely, with $\rho = 1$ or −1, and @eq:cur-tied divides by zero.

(b) The slope for $k$ is $-t\,\mathrm{e}^{-kt}$. Its size grows with $t$ at first and falls later. Its own slope with respect to $t$ is $-(1 - kt)\,\mathrm{e}^{-kt}$, and this is zero at $t = 1/k$. There one reading says most.

(c) Five readings at the start and five at one later time give two points of the curve, and any falling law goes through two points. If the reaction is not of the first order, you will never find out. With ten times between 0 and 4 the ± is a quarter larger, and you can see a bow. For a law that you know well, the fourth plan is fine.
:::

::: hint exr:cur-tied-with-099
In (a), put 0.99 into $1/\sqrt{1-\rho^2}$. In (c), the part that is left is $u - \rho v$. Square it and add up.
:::

::: answer exr:cur-tied-with-099
(a) 7.1 times, and 3.2 times. (b) No. Each ± becomes half as large. (d) Hold one number fixed at a measured value, or measure where the two numbers act differently.
:::

::: solution exr:cur-tied-with-099
(a) $1/\sqrt{1 - 0.9801} = 7.1$ and $1/\sqrt{1 - 0.9025} = 3.2$.

(b) With four times as many readings at the same times, each sum of products gets the factor 4, and $\rho$ is a ratio of such sums. So it stays. The ± becomes half as large, by the root of 4, and it is still 7.1 times larger than without the tie.

(c) `Share` says how much of $v$ is in $u$: $\sum u_i v_i/\sum v_i^2 = \rho$, since $v$ has the length 1. What is left is $w_i = u_i - \rho v_i$. The square of its length is $\sum u_i^2 - 2\rho \sum u_i v_i + \rho^2 \sum v_i^2 = 1 - 2\rho^2 + \rho^2 = 1 - \rho^2$.

(d) First way: measure one of the two numbers in another experiment and hold it fixed, as with the room of the cup or the end of run 26. Second way: take readings at times or amounts where only one of the two numbers has an effect. Here you do need new readings. If both ways are closed, report the combination of the two numbers that the data do fix.
:::

::: hint exr:cur-three-faults
Compare the ± with the digits in front of it. Then multiply $k$ by 6 minutes, and ask how much of the way the signal has gone.
:::

::: answer exr:cur-three-faults
(a) Too many digits, a ± from one run, an end that was free and not reached, and $r^2$ as a proof. (b) $kt = 0.25$. (c) For example: "Our run was too short to fix the constant."
:::

::: solution exr:cur-three-faults
(a) *Digits:* with ± 0.0002 the value ends at 0.0414. *One run:* the 700 readings are one series, and the ± does not contain the scatter from run to run. *The end:* $B$ was free and nobody saw it, so $k$ and $B$ are tied. *The proof:* $r^2 = 0.9993$ is no argument for an order. A straight line may have nearly the same value over such a short piece.

(b) $0.0414 \times 6 = 0.25$. The table begins at 0.5, and there the uncertainty of $k$ was already 27 percent for an error of 1 percent and 21 readings. With 700 readings chance has less power, but every slow drift goes into $k$ in full.

(c) "In 6 minutes the signal fell by about a fifth of its height. A decay of the first order fits these points, and so would other laws. We cannot give a useful value for $k$ yet." Ask for a run of an hour or more, for a measured end, and for the same run on three other days.
:::
