---
title: Answers
---

## The checks

::: answer chk:cal-drift
1. Too small, because the drift takes something away from the strong glasses. From strong to thin it is too large. In both cases the points lie well on a line, and you see nothing.
2. The line moves a little towards this point, and all others keep close to it. In the residuals one point stands far out, and its neighbours lie a little to the other side. You can see it.
3. No. All standards hold 1 percent less than you think, the points still lie on a line, and all results are 1 percent too high. Only a second stock from another balance shows it.
:::

::: answer chk:cal-plans
1. Plan A. In B there is no point in the middle, and in C the sample lies far beyond the last glass.
2. In B. Two places always lie on a line. In C you would see a bend only up to 2.5 mg/L, and not where the sample is.
3. Make two of the glasses once more from the stock, for example those with 4 and 8 mg/L. The repeats tell you how large a residual may be. One of the two could come from a second stock.
:::

::: answer chk:cal-which-pattern
1. A is an arch: the signal is not proportional, for example because light goes around the dye. B is a drift, because the axis is the order of the readings: the instrument gets warm. C is a funnel: the error is a part of the reading, for example from a pipette. D has no pattern: this is noise.
2. In D. The mean of three readings has a smaller scatter. In A and B the mean of three wrong values stays wrong. In C it helps at the high end, if the scatter comes from the reading and not from the pipette.
3. In C. The line itself is right. But give the bar for the place of your sample and not one $s$ for all.
:::

::: answer chk:cal-read-back
1. The line rises from 0.010 at zero to 0.330 at 8 mg/L. The slope is $0.320/8 = 0.040$ L/mg, and the constant is 0.010.
2. $(0.170 - 0.010)/0.040 = 4.0$ mg/L.
3. It lies at the mean of the standards, so the last term is zero. Once: $\frac{0.004}{0.040}\sqrt{1 + \frac{1}{5}} = 0.11$ mg/L. Four times: $0.10 \times \sqrt{\frac{1}{4} + \frac{1}{5}} = 0.07$ mg/L.
4. It is above the last standard. You thin it with a known factor, for example two, and read it again.
:::

::: answer chk:cal-shift-or-tilt
1. A: tilt. B: nothing. C: shift. D: both, for the red line begins higher and is steeper.
2. In C. In D the blank takes away the shift, and the tilt stays. B needs no help.
3. In C. The step after the addition is as large as in water, and still each reading is too high. This is why you need both tests.
4. Too large.
:::

::: answer chk:cal-which-way
1. The mineral waters: the line made in water. The addition was found again, there are forty samples, and nothing else is needed.
2. The sauce: standard additions. The slope is lower by three tenths, and there is no sauce without the substance in which you could make standards.
3. The blood: an internal standard, added at the beginning. In each run another share is lost, and only a friend on the same way tells you how much.
:::

::: answer chk:cal-report-it
1. Sample A: below 0.08 mg/L. Sample B: found, between 0.08 and 0.24 mg/L, no number given. Sample C: 0.90 mg/L, with a bar of 0.03. Sample D: below 0.08 mg/L.
2. For samples B and D. Both lie close to a border, and a second glass can move them to the other side. If you read again, say in the report that you did, and use both readings.
3. No. In $3 s_0/B$ both numbers have doubled, and the limit is the same.
:::

## First steps

::: answer exr:cal-read-one
(a) 65 mg/L. (b) It lies far above the last standard. (c) 0.6 percent, and 17 percent.
:::

::: solution exr:cal-read-one
(a) The thin drink has $c = (0.314 - 0.0020)/0.0480 = 6.50$ mg/L. Ten times this is 65 mg/L.

(b) The last standard has 10 mg/L and reads 0.482. Nobody has tested the line up to 1.9. If the line went on, the drink should have read $0.0020 + 0.0480 \times 65 = 3.1$. It read 1.9, so the instrument bends long before.

(c) He finds $0.314/0.0480 = 6.54$, which is 0.6 percent too much. At $A = 0.014$ the right value is $0.012/0.0480 = 0.250$ mg/L, and he finds 0.292. That is 17 percent too much. A small constant is dangerous at the low end and harmless at the high end.
:::

::: answer exr:cal-ten-blanks
(a) 0.0023 and 0.0010. (b) 0.12 mg/L, and 0.41 mg/L. (c) No.
:::

::: solution exr:cal-ten-blanks
(a) The sum is 23.0 thousandths, so the mean is 2.30. The squares of the distances add to 9.40, divided by nine they give 1.044, and the root is 1.02. So $s_0 = 0.00102$.

(b) $3 \times 0.00102/0.025 = 0.12$ mg/L, and $10 \times 0.00102/0.025 = 0.41$ mg/L.

(c) The mean is a height, and you subtract it. The limit comes from the width of the hill and not from its place. It would get worse if the blank jumped more.
:::

::: answer exr:cal-name-the-pattern
(a) A is an arch, B a funnel, C has no pattern. (b) The points of D climb with the order of reading: a drift.
:::

::: solution exr:cal-name-the-pattern
(a) In A the ends are negative and the middle is positive. In B the numbers are small at the low end and large at the high end, and the sign changes from glass to glass. In C the signs change and the sizes are all alike.

(b) In the order 6, 0, 10, 4, 2, 8 the numbers of D are $-5.1$, $-2.3$, $-1.7$, 1.1, 3.4 and 4.6. They climb from the first reading to the last, by about 2 thousandths each time.

(c) A: a curve with a square, or a shorter range. B: weights, so that the strong glasses have less to say. C: use the line. D: let the instrument warm up and read again. If this is not possible, read one glass again and again between the others, and take the drift off.
:::

::: answer exr:cal-two-laboratories
(a) 0.072 and 0.18 mg/L. (b) No.
:::

::: solution exr:cal-two-laboratories
(a) $3 \times 0.0012/0.050 = 0.072$ mg/L and $3 \times 0.0030/0.050 = 0.18$ mg/L.

(b) The first one says that there is something, somewhere between 0.07 and 0.24. The second one says that there is less than 0.18. A value of 0.10 fits both sentences.

(c) For example: "Both are right, and the first one can see more. If you need a number, ask for a method with a lower limit, because neither of the two can give you one here."
:::

## Two ideas at once

::: answer exr:cal-iron-in-wine
(a) $S = 0.152 + 0.0600\,x$, so 2.53 mg/L in the flask. (b) 6.3 mg/L. (c) 0.05 mg/L. (d) You subtract it from each reading, and the wine has 5.8 mg/L.
:::

:::: solution exr:cal-iron-in-wine
(a) The mean of the additions is 1.5, and the mean of the readings is 0.242. The slope is
$$ \frac{(-\qty{1.5}{})(-\qty{0.090}{}) + (-\qty{0.5}{})(-\qty{0.029}{}) + (\qty{0.5}{})(\qty{0.028}{}) + (\qty{1.5}{})(\qty{0.091}{})}{\qty{2.25}{} + \qty{0.25}{} + \qty{0.25}{} + \qty{2.25}{}} = \frac{\qty{0.300}{}}{\qty{5.00}{}} = \qty{0.0600}{} . $$
The height at zero is $0.242 - 1.5 \times 0.0600 = 0.152$, and $0.152/0.0600 = 2.53$ mg/L (@fig:cal-answer-additions).

::: figure fig:cal-answer-additions {fig=a1-11-answer-additions width=1}
For @exr:cal-iron-in-wine. The line runs back to $-2.53$ mg/L. The bar at the crossing is one uncertainty to each side. The dashed line is what is left after the colour of the wine is taken off.
:::

(b) The wine was thinned from 20 to 50 mL. $2.53 \times 50/20 = 6.3$ mg/L.

(c) The residuals are 0, 1, $-2$ and 1 thousandths. The sum of their squares is 6, and for four points and a line one divides by two: $s = 0.0017$. The crossing is $2.53 + 1.5 = 4.03$ away from the mean of the additions, so
$$ u = \frac{\qty{0.0017}{}}{\qty{0.0600}{}}\sqrt{\frac{1}{4} + \frac{\qty{4.03}{}^2}{\qty{5.00}{}}} = \qty{0.054}{}\ \mathrm{mg/L} . $$
For the wine this is 0.14 mg/L.

(d) The colour of the wine is a shift. Additions do not mend it, and each reading is too high by 0.012. The line goes down by this amount and keeps its slope: $(0.152 - 0.012)/0.0600 = 2.33$ mg/L, and $5.8$ mg/L in the wine. The background made 9 percent, four times as much as the bar.
::::

::: answer exr:cal-find-the-lie
(a) $A = 0.0200 + 0.0451\,c$. (b) 1.26 and 9.21 by the report, 0.89 and 9.32 by the free line. (c) "No dye gives no signal." The blank reads 0.020.
:::

::: solution exr:cal-find-the-lie
(a) The mean of $c$ is 5, and the mean of $A$ is 0.2453. With $S_{cc} = 70$ the slope is $3.154/70 = 0.0451$, and the constant is 0.0200.

(b) The line of the report has the slope $\sum cA/\sum c^2 = 0.0478$. It gives $0.060/0.0478 = 1.26$ and $0.440/0.0478 = 9.21$. The free line gives $(0.060 - 0.0200)/0.04506 = 0.89$ and $0.420/0.04506 = 9.32$. The strong sample is wrong by 1 percent and the weak one by 42 percent.

(c) The glass without dye gives 0.020, and it stands in the table of the report itself. Perhaps the cell is a little cloudy. No dye gives no signal *of the dye*, and something else gives 0.020.

(d) The number is right, and it does not help. After the forced line the residuals are 20, 15, 8, 4, $-2$ and $-7$ thousandths: they fall from left to right without a break. With the free line none is larger than 1.3. Ask to see what is left.
:::

::: answer exr:cal-friend-with-you
(a) 4.0, 3.4 and 2.5 mg/L. (b) 4.19, 4.21 and 4.17 mg/L. (c) 5, 20 and 40 percent. (d) Only what happens after the addition.
:::

::: solution exr:cal-friend-with-you
(a) The medicine gives $0.310/5.0 = 0.062$ for each mg/L. So the three runs give 3.98, 3.37 and 2.50. Each of them is too small, and they do not agree.

(b) At equal concentrations the ratio is $0.310/0.620 = 0.500$. The three ratios are 0.419, 0.421 and 0.417. The first one gives $0.419/0.500 \times 5.0 = 4.19$ mg/L, and the others 4.21 and 4.17.

(c) Without a loss the second substance gives 0.620. The runs kept $0.589/0.620 = 0.95$, then 0.80 and 0.60.

(d) A substance that comes in at the end has lost nothing on the way. The ratio then sees only the last step, for example a syringe that draws too little. The result comes out too small, like those in (a).
:::

::: answer exr:cal-molecules-to-tilt
(b) Water: 0, 0.060, 0.120, 0.180. Juice: 0, 0.040, 0.080, 0.120. (d) The line of the juice becomes as steep as the line of the water, and it stays below it.
:::

::: solution exr:cal-molecules-to-tilt
(a) In water 6 of 6 are free. In the juice 4 of 6 are free, and 2 sit at a partner. With 12 molecules the numbers are 12, and 8 of 12. It is important that the *share* stays the same. If you drew two held molecules in both boxes of juice, then you have a shift and not a tilt.

(b) Two thirds of 0.060 is 0.040. Both lines begin at zero, and the one of the juice is flatter.

(c) The juice looks paler than the water with the same amount of dye. A held molecule does not take light at this colour.

(d) Each partner holds one molecule and no more. When all partners are taken, each new dye molecule stays free, and the signal grows by 0.060 for each mg/L again. But the molecules that are held stay held. So the line of the juice is flatter first, then it bends and runs parallel to the water line, below it. It never meets it. This is a residual pattern that you can now read as a story about molecules.
:::

::: answer exr:cal-ends-or-spread
(a) E: 150 and 0.000098 L/mg. S: 70 and 0.000143 L/mg. For the slope E is better. (c) E is wrong by 0.006 in the middle, five times $s$, and shows nothing.
:::

::: solution exr:cal-ends-or-spread
(a) E: $6 \times 5^2 = 150$, and $0.0012/\sqrt{150} = 0.000098$. S: $25 + 9 + 1 + 1 + 9 + 25 = 70$, and $0.0012/\sqrt{70} = 0.000143$.

(b) At 0 there is water only. At 5 nearly all molecules are single, with a pair here and there. At 10 there are twice as many molecules and *four times* as many pairs, because a pair needs two that meet. To the eye the glass with 10 is darker than the one with 5, but a little less than twice as strong.

(c) At 10 mg/L the signal is 0.500, and at 0 it is 0. The line of plan E has the slope 0.050 and gives 0.250 at 5 mg/L. The truth is $0.2625 - 0.00625 = 0.2563$. The difference is 0.0063, five times $s$. The six points of E lie well on their line, and there is no hint. In plan S the residuals are $-3.3$, 0.7, 2.7, 2.7, 0.7 and $-3.3$ thousandths, an arch.

(d) When you know from earlier work that the line is straight in this range, or when all samples lie near the two ends.
:::

::: answer exr:cal-good-enough
(a) "Below 0.08 mg/L (three times the scatter of the blank)." (b) No. (c) In 23 of 100. (d) At most half of what is allowed.
:::

::: solution exr:cal-good-enough
(a) The 0.06 lies under the limit of the method, so it does not go into the report as a number.

(b) He knows only that there is less than 0.08, if he trusts one reading. A better sentence is: "In our water less than 0.08 mg/L was found, and 0.10 is allowed."

(c) The limit is three widths, so one width is $0.08/3 = 0.0267$ mg/L. The value 0.08 lies $0.02/0.0267 = 0.75$ widths below 0.10. So 23 of 100 pools at the border would get the report "below 0.08". It looks like a comfortable distance and is not one.

(d) If the limit is half of what is allowed, then the allowed value lies three widths above the line. The method would miss it once in 740 times. Two readings of two samples are better still.
:::

## An evening each

::: hint exr:cal-volume-grows
Count the amount and the volume apart, and only then divide.
:::

::: answer exr:cal-volume-grows
(b) 0.0800, 0.1569, 0.2308, 0.3019 and 0.3704, and he finds 2.28 mg/L. (c) $S\,(V_0 + v)$, which meets the axis at $v = -c_0 V_0/c_\mathrm{s}$. (d) $-1.00$ mL, so 2.00 mg/L.
:::

::: solution exr:cal-volume-grows
(a) The sample brings the amount $c_0 V_0$, and the standard brings $c_\mathrm{s} v$. Together they are in the volume $V_0 + v$. The signal is $k$ times the concentration.

(b) After 1 mL there are $100 + 100 = 200$ µg in 51 mL. That is 3.92 mg/L, and it gives 0.1569. He believes that it is 4. The best line through his five points has the slope 0.0363 and the height 0.0828, so he finds $0.0828/0.0363 = 2.28$ mg/L. This is 14 percent too much. The last glass is thinner than he thinks, so the line is too flat and runs back too far.

(c) $S\,(V_0 + v) = k c_0 V_0 + k c_\mathrm{s} v$ is a line in $v$. It is zero when $c_0 V_0 + c_\mathrm{s} v = 0$, that is at $v = -c_0 V_0/c_\mathrm{s}$. The slope $k$ falls out again, as in @der:cal-crossing.

(d) The products are 4.00, 8.00, 12.00, 16.00 and 20.00. They climb by 4.00 for each mL and meet the axis at $-1.00$ mL. So $c_0 = 1.00 \times 100/50 = 2.00$ mg/L. In the lab you save yourself this work if you fill all glasses up to the same volume.
:::

::: hint exr:cal-best-place
A positive quantity is smallest where its square is smallest, and the square has no root.
:::

::: answer exr:cal-best-place
(c) 21.3, 12.0 and 7.3 mg/L.
:::

::: solution exr:cal-best-place
(a) Only the last term contains $c$. It is a square, so it is never negative, and it is zero at $c = \bar{c}$.

(b) Write $p = \frac{1}{M} + \frac{1}{N}$. The square of $u(c)/c$ is, up to the constant $(s/B)^2$,
$$ g(c) = \frac{p}{c^2} + \frac{(c - \bar{c})^2}{S_{cc}\,c^2} . $$
With $z = 1/c$ this is $p z^2 + (1 - \bar{c} z)^2/S_{cc}$, a parabola in $z$. Its slope is zero when $2 p z = 2\bar{c}\,(1 - \bar{c} z)/S_{cc}$. Multiply by $S_{cc}\,c/2$ and you get $p\,S_{cc} = \bar{c}\,(c - \bar{c})$. This is the result.

(c) $S_{cc}/\bar{c} = 14$. One reading: $5 + 14 \times 1.167 = 21.3$. Three readings: $5 + 14 \times 0.5 = 12.0$. No end of readings: $5 + 14/6 = 7.3$.

(d) As long as you stay between the glasses, the bar in percent falls all the way up to the last one. So the upper end is the best place there. It does *not* mean that you should read at 21 mg/L. The formula does not know whether the line is still a line there.
:::

::: hint exr:cal-molecules-at-the-limit
First find how many grams are in the drop.
:::

::: answer exr:cal-molecules-at-the-limit
(a) 38 million dye molecules, or 145 million atoms of lead. (b) At $2.6 \times 10^{-17}$ g/L, about 38 million times less.
:::

::: solution exr:cal-molecules-at-the-limit
(a) The drop is $5 \times 10^{-5}$ L, so it holds $5 \times 10^{-14}$ g. Divided by 793 g/mol this is $6.3 \times 10^{-17}$ mol. Times $\const[4]{N_A}$ it gives $3.8 \times 10^{7}$ molecules. For lead it is $1.5 \times 10^{8}$ atoms.

(b) One molecule has the mass $793/N_\mathrm{A} = 1.3 \times 10^{-21}$ g. In $5 \times 10^{-5}$ L this makes $2.6 \times 10^{-17}$ g/L.

(c) If the best laboratory says "not found", then a single drop can still hold millions of molecules. That is no reason to be afraid. It says that "nothing" is not a word for a measurement. Whether so few molecules do any harm is another question, and Volume E8 asks it.
:::

::: hint exr:cal-funnel
A table with the columns $w$, $wc$ and $wA$ does the whole of (b).
:::

::: answer exr:cal-funnel
(a) 1.37 mg/L. (b) 1.50 mg/L. (c) The second one. (d) Hardly: 40.6 and 40.2 mg/L.
:::

::: solution exr:cal-funnel
(a) The line is $A = 0.00157 + 0.009807\,c$, and $(0.0150 - 0.00157)/0.009807 = 1.37$ mg/L.

(b) The weights are 1, 0.25, 0.04, 0.01, 0.0025 and 0.0004, with the sum 1.3029. So $\bar{c}_w = 1.4353$ and $\bar{A}_w = 0.014385$. The line is $A = 0.00009 + 0.009957\,c$, and the sample holds 1.50 mg/L.

(c) The ratios $A/c$ are 0.01010, 0.00985, 0.01012, 0.00990, 0.01015 and 0.00980. All lie within 2 percent of 0.0100, and none is better than the others. So a reading of 0.0150 must be close to 1.5 mg/L. The first line is wrong there because the glass with 50 mg/L lies 2 percent low. That is 0.010 in $A$, as much as the whole signal of the first glass, and with equal votes it pulls the line down at the high end and up at the low end.

(d) The first line gives 40.6 and the second one 40.2. They differ by 1 percent, and the method is no better than that.
:::

::: hint exr:cal-plan-lead
Begin with the test that can save you all the others.
:::

::: answer exr:cal-plan-lead
(a) 0.06 µg/L in water and 0.12 µg/L in such a wine. The rest is a plan, and there is more than one good plan.
:::

::: solution exr:cal-plan-lead
(a) $3 \times 0.0004/0.020 = 0.06$ µg/L. With half the slope it is 0.12 µg/L.

(b) One plan for a bottle: four small flasks with 3 mL of wine each. They get 1, 2, 3 and 4 portions of a lead standard and are filled up to 5 mL with the same acid. A fifth flask gets no lead and is twice as large, with 6 mL of wine filled up to 10 mL, because it is read most often. This takes 18 mL of wine, and 2 mL stay in reserve. A sixth flask has everything except wine; it is the blank for the reagents. Each flask is read twice, which takes 4 of its 5 mL, and the order is drawn. How large is a portion? Nobody knows before the first reading. So the flask without an addition is read first, once, and then you choose the last addition about twice as large as what is there. This flask is read again at the end, because of the drift. That makes four readings, or 8 of its 10 mL. If nothing is found, it is about ten times the limit.

A good plan also says what it does *not* find. If the wine itself gives a height without any lead, the additions do not see it. A second method, or a colour that no lead takes, has to answer this.

(c) After three or four bottles you compare the slopes. If they agree within their bars, take one slope for all. Then each further bottle needs two flasks: one as it is, and one with a single addition as a check.

(d) In each flask 3 mL of wine were thinned to 5 mL, or 6 mL to 10 mL. A limit of 0.12 µg/L in the flask is $0.12 \times 5/3 = 0.20$ µg/L in the wine. For example: "Below 0.20 µg/L of lead in the wine (three times the scatter of the blank, with the slope that we measured in this wine)."
:::
