---
title: Solutions
---

## Check yourself

::: answer chk:a-rule-for-the-slope
1. The slope is the same everywhere, so they are straight lines that fall. $k$ has the unit of the left side, mol/(L min). This is a reaction of order zero.
2. Each step multiplies by $1 - 2 \times 0.1154 = 0.769$. Three steps give $100 \times 0.769^3 = 45.5$. That is too little: in each step you keep the steep slope of its start, while the real slope gets flatter.
3. It contains the time and not the height, as in $\mathrm{d}c/\mathrm{d}t = a\,t$. Then a curve pushed up or down is again a solution. Chapter 5 was about such equations.
4. The right side is zero for $c = r_0/k = 0.6/0.2 = \qty{3}{mol/L}$. At $c = 0$ the slope is $+0.6$ mol/(L h), so the curve goes up, toward 3 mol/L.
5. The slope is $-65\,k\,\mathrm{e}^{-kt}$. The bracket $T - 20$ is $65\,\mathrm{e}^{-kt}$, and $-k$ times it is the same. At $t = 0$ the function gives 85 °C, the tea.
:::

::: answer chk:first-order
1. $\mathrm{d}c/c^2 = -k\,\mathrm{d}t$ and $\mathrm{d}c/c = -k\,t\,\mathrm{d}t$. The third one cannot be separated: no division brings $r_0$ and $k\,t\,c$ apart into a factor with $c$ only and a factor with $t$ only.
2. It gives $\ln c = 0$ at the start, so $c = 1$ and not 2.0 mol/L. The constant is missing. With it the line reads $\ln (c/c_0) = -kt$, and there the logarithm also gets a pure number.
3. Each 10 minutes leave the share 0.80. After three times $0.80^3 = 0.512$ is left, so 48.8 percent are used up.
4. By @eq:req-time after $\ln(100/30)/k = 1.204/0.1154 = \qty{10.4}{h}$, at about 25 past six in the evening. They never have the same. Both fall by the same factor, so the quotient stays at 100 to 30 for ever.
5. The difference comes from the whole area under $k$, and not from $k$ at the moment. As long as $k$ is above the value of the first two hours, the area gets further ahead. The reading at 390 min has 16 °C, and in the hour before it the logarithm still fell by 0.0040 per minute. Only when the room gets cool does the curve catch up.
:::

::: answer chk:other-single-equations
1. The second half-life lasts 10 minutes, so after 15 minutes a quarter is left. The third lasts 20 minutes, so after 35 minutes an eighth is left.
2. In first order nothing happens. In second order it is $1/(k_\mathrm{II}\,c_0)$, so it falls to one half.
3. At one half of each. Half of the way takes $\ln 2/0.20 = 3.5$ hours. Without the way back B would go to 100 percent, and half of that way would take $\ln 2/0.10 = 6.9$ hours.
4. The slope of the curve is $-b\,(y_0 - y_\infty)\,\mathrm{e}^{-bt}$. On the other side, $a - b\,y = a - b\,y_\infty - b\,(y_0 - y_\infty)\,\mathrm{e}^{-bt}$. Since $a = b\,y_\infty$, the first two terms cancel, and the two sides are equal. At $t = 0$ the curve gives $y_0$.
5. Nothing comes in and nothing goes out, so $1/\tau = 0$ and $\mathrm{d}c/\mathrm{d}t = -k\,c$. The new resting value is zero.
:::

::: answer chk:two-steps-in-a-row
1. $\mathrm{d}[\mathrm{A}]/\mathrm{d}t = -k_1[\mathrm{A}]$, then $k_1[\mathrm{A}] - k_2[\mathrm{B}]$ for B, $k_2[\mathrm{B}] - k_3[\mathrm{C}]$ for C, and $k_3[\mathrm{C}]$ for D. Each rate stands there once with a plus and once with a minus, so the sum is zero.
2. After $\ln(0.10/0.30)/(0.10 - 0.30) = \ln 3/0.20 = \qty{5.5}{h}$. When the constants change places, numerator and denominator both change their sign, so the time stays the same. The height does not: with the fast step first B gets three times as high, because the factor in front has $k_1$ in it.
3. By @eq:req-top $[\mathrm{B}] = 0.30 \times 0.20/0.10 = \qty{0.60}{mol/L}$.
4. That there is B from the first moment. The slope of C is $k_2[\mathrm{B}]$, and at the start there is none. His curve would be right for a reaction that goes from A to C in one step.
5. Its slope is $k_1[\mathrm{A}]\,\mathrm{e}^{k_2t}$, and none of the factors is negative. The loss of B has been put into the factor, so only arrivals change $u$.
:::

::: answer chk:the-limits
1. The ratio is 3 in both, so the shape is the same, and B reaches the same share of the start. The times are different: $1/k_1$ is 50 seconds in the first chain and a third of a day, 8 hours, in the second.
2. After $1/k = 5$ minutes. Then B is $1/\mathrm{e} = 36.8$ percent of the start, and A has the same share.
3. $1/2 + 1/0.5 = 0.5 + 2 = 2.5$ hours. The slow step has 2 of them, 80 percent.
4. The slope of B is small compared with the gain and the loss, but it is not zero. B falls together with A, because $[\mathrm{B}] \approx (k_1/k_2)[\mathrm{A}]$. Where the slope is exactly zero, B has its top, and that is one instant.
5. No. The mean time is the sum $1/k_1 + 1/k_2$, and the sum does not know the order. Even the whole curve of C would not tell her. She has to look at B: with the slow step first there is little of it, and with the slow step last there is much.
:::

::: answer chk:meet-the-data
1. The smaller one, because the slower exponential is the last one left. Whether the smaller one is $k_1$ or $k_2$ you cannot say.
2. $k_1 = 0.05$ and $k_2 = 0.4$ per minute. By @der:req-swap the activity is the same at every time.
3. A curve can pass far above some points and far below others, and the mean of the differences is still zero. The squares cannot cancel. The mean of the differences tells you something else: whether the curve lies too high or too low as a whole.
4. Perhaps neither. Six readings that end after five hours do not fix the slow constant, and both pairs lie in the same long valley. They need readings of the late hours, where only the slow exponential is left.
5. Yes. The amount of B at the top depends on the order. With the slow step first it is small, and with the fast step first it is large. By @eq:req-top and @ex:req-table the ratio of the constants fixes the height.
:::

::: answer chk:four-wrong-readings
*(a)* is wrong. At the top the gain equals the loss, $k_1[\mathrm{A}] = k_2[\mathrm{B}]$, and the amounts are equal only if the constants are. (b) is right. (c) is wrong. C is the same curve for both orders. She has to measure B, or prepare B and watch it by itself. (d) is wrong. At the start B loses nothing, but it gains $k_1[\mathrm{A}]_0$, and at no later time does it rise as fast.
:::

## Problems

::: answer exr:req-fields
Field (a) has rule 1, field (b) has rule 2 and field (c) has rule 3. Rule 4 is left over. Its lines are level at the height 0 and get steeper with the height, and its curves grow.
:::

::: solution exr:req-fields
In field (b) all short lines in one column are parallel, and those in one row are not. So the slope depends on the time and not on $c$, and only rule 2 is like that. Its lines are level at $t = 0.8/0.2 = 4$ hours. In the other two the rows are parallel. In field (a) the lines are level at the height 3, and rule 1 is zero for $c = 0.6/0.2 = 3$. In field (c) they are level at the bottom only, which is rule 3.

For rule 4 the slopes at the heights 0, 1, 2 and 4 are 0, 0.2, 0.4 and 0.8 mol/(L h). A curve that starts at 1 passes 2 after $\ln 2/0.2 = 3.5$ hours and 4 after 7 hours. The line at the height 0 is a resting value, but nothing comes back to it: a curve that starts a little above it moves away.
:::

::: answer exr:req-test-it
The slope is $-a\,t\,c_0\,\mathrm{e}^{-at^2/2} = -a\,t\,c$, so it is a solution, and at $t = 0$ it gives $c_0$. The unit of $a$ is one over a time squared. The halves of this curve get shorter.
:::

::: solution exr:req-test-it
The chain rule gives the factor in front: the exponent $-at^2/2$ has the slope $-at$. The right side of the equation is $-a\,t$ times the function, and that is the same thing.

The left side has the unit mol/(L min), when the time is in minutes. On the right stand $a$, a time and a concentration. So $a$ must be in 1/min². The exponent then is a pure number, as it should be.

Half is left when $at^2/2 = \ln 2$, so at $t = \sqrt{2\ln 2/a} = 1.18/\sqrt{a}$. A quarter is left when $at^2/2 = 2\ln 2$, and that is $\sqrt2$ times as late, at $1.67/\sqrt{a}$. The second half took only $0.49/\sqrt{a}$. The reaction gets faster because its catalyst gets better.
:::

::: answer exr:req-two-lives
$k = 0.00426$ per minute, the half-life is 163 min and the mean life 235 min. One percent is left after 1081 min, or 18 hours.
:::

::: solution exr:req-two-lives
88 percent are left after 30 min, so $k = -\ln 0.88/30 = 0.1278/30 = 0.00426$ per minute. The half-life is $\ln 2/k = 163$ min. The mean life is $1/k = 235$ min. For 1 percent use @eq:req-time: $\ln 100/k = 4.605/0.00426 = 1081$ min. *Check:* 1 percent lies between six halves (1.6 percent) and seven (0.8 percent), so between 976 and 1139 min.
:::

::: answer exr:req-which-is-b
Curve 3 does not belong to the chain. Curve 1 is A, curve 2 is B and curve 4 is C. The top of B comes after 7 minutes, with 25 percent of A and 50 percent of B. So $k_2/k_1 = 0.5$, and $k_1 = 0.20$ and $k_2 = 0.10$ per minute.
:::

::: solution exr:req-which-is-b
A starts at 100 and falls. B starts at zero, rises and falls again. Two curves only rise. C must begin flat, because at the start there is no B, and curve 3 is steepest at its beginning. The sum is a second test. After 7 minutes curves 1, 2 and 4 give $25 + 50 + 25 = 100$. With curve 3 in the place of curve 4 you get about 109.

At the top $k_1[\mathrm{A}] = k_2[\mathrm{B}]$, so $k_2/k_1 = 25/50 = 0.5$. A falls to one half in 3.5 minutes, so $k_1 = \ln 2/3.5 = 0.20$ per minute, and $k_2$ is half of it. *Check* with @eq:req-tmax: $\ln 0.5/(0.10 - 0.20) = 6.9$ minutes.
:::

::: answer exr:req-pond
The pond rests at 0.10 mg/L and has half of it after 4.6 days. When the weedkiller stops, half is gone again after 4.6 days.
:::

::: solution exr:req-pond
It is the tank of @sec:req-tank. The mean stay is $\tau = 2000/100 = 20$ days, and $k\tau = 0.10 \times 20 = 2.0$. So $c_\infty = 0.30/(1 + 2.0) = \qty{0.10}{mg/L}$. The distance from rest dies away with $1/20 + 0.10 = 0.15$ per day, and half of the way takes $\ln 2/0.15 = 4.6$ days.

When clean water comes in, only the supply changes. The new resting value is zero, and the constant 0.15 per day stays. So the way down has the same half-life as the way up. Take care with $k$: the weedkiller breaks down with 0.10 per day, but it also runs out of the pond. If the stream dried up as well, the half-life would be $\ln 2/0.10 = 6.9$ days.
:::

::: answer exr:req-boxes
*(a)* Two arrows leave A, one to B and one to C, and $[\mathrm{A}] + [\mathrm{B}] + [\mathrm{C}]$ stays. (b) A → B → C with a third arrow from B back to A, and the same sum stays. (c) One arrow from A to B, and $[\mathrm{A}] + 2[\mathrm{B}]$ stays.
:::

::: solution exr:req-boxes
Look for the terms that appear twice, with a minus in one line and a plus in another. Each pair is one arrow, from the minus to the plus.

*(a)* $k_1[\mathrm{A}]$ goes from A to B, and $k_2[\mathrm{A}]$ goes from A to C. These two run side by side and not one after the other. (b) $k_1[\mathrm{A}]$ goes from A to B, $k_\mathrm{r}[\mathrm{B}]$ from B to A and $k_2[\mathrm{B}]$ from B to C. (c) The two terms are not equal. A loses twice what B gains, so two A make one B: 2 A → B. One B holds two units of A and counts twice in the sum, as in @sec:what-never-changes. *Check:* $-k_\mathrm{II}[\mathrm{A}]^2 + 2 \cdot \tfrac12 k_\mathrm{II}[\mathrm{A}]^2 = 0$.
:::

::: answer exr:req-ninety
First order: 33 and 66 minutes. Second order: 90 and 990 minutes. With half the start the half-life of the first stays 10 minutes, and that of the second becomes 20 minutes.
:::

::: solution exr:req-ninety
In first order the time to 90 percent is $10 \times \ln 10/\ln 2 = 33.2$ min. For 99 percent it is another factor of ten and so the same time again. In second order $1/c$ rises in a straight line. In 10 minutes it goes from $1/c_0$ to $2/c_0$, so by $1/c_0$. For a tenth it has to go to $10/c_0$, nine steps of 10 minutes. For a hundredth it goes to $100/c_0$, and that is 99 steps. The last few percent are what makes a second-order reaction slow. With half the start each molecule finds half as many partners, and the time doubles.
:::

::: answer exr:req-say-it
"In every minute as many molecules of B are lost as new ones come from A." It is exact at the top of B only. It is nearly true for a long time when B is used up much faster than it is made. The amounts are equal only if both steps are equally fast.
:::

::: solution exr:req-say-it
The sentence compares two flows and not two amounts. If the second step is ten times as fast, then one tenth of A as B is enough for equal flows.

For A ⇌ B the two flows go in opposite directions between the same two boxes. When they are equal, *both* amounts stay as they are, for ever. In the chain the flow comes in from A and goes out to C. Even while the two flows are equal, A gets less and C gets more, and a moment later the balance is gone. The first is equilibrium. The second is a balance on the way.
:::

::: answer exr:req-best-stop
After 4.4 hours, with 54 percent of the start as B. An hour later it is 53 percent. If the half-lives change places, the best time is the same, 4.4 hours, but there is only 22 percent.
:::

::: solution exr:req-best-stop
$k_1 = \ln 2/2.0 = 0.3466$ and $k_2 = \ln 2/5.0 = 0.1386$ per hour, so $r = k_2/k_1 = 0.40$. By @eq:req-tmax
$$ t_\mathrm{max} = \frac{\ln \qty{0.40}{}}{\qty{0.1386}{} - \qty{0.3466}{}}\ \mathrm{h} = \frac{\qty{0.9163}{}}{\qty{0.2079}{}}\ \mathrm{h} = \qty{4.4}{h}. $$
At this time A is $\mathrm{e}^{-0.3466 \times 4.406} = 0.217$, and B is $0.217/0.40 = 0.543$. After 5.4 hours @eq:req-chain gives 0.532. That is 2 percent less than the best, because a curve is flat near its top. The chemist can stop at any time from 3.1 to 6.0 hours and still gets 95 percent of the best amount.

For the other order $t_\mathrm{max}$ does not change, by its symmetry. But now $r = 2.5$. A is $\mathrm{e}^{-0.1386 \times 4.406} = 0.543$, and B is $0.543/2.5 = 0.217$. The numbers of A and B have changed places too. When the wanted substance goes away faster than it comes, no clock will save it.
:::

::: answer exr:req-tea
55.7 °C after 20 minutes, and 60 °C after 16.2 minutes. The *difference* from the room halves every 23 minutes, so after 23 minutes the tea has 52.5 °C.
:::

::: solution exr:req-tea
The curve is $T = 20 + 65\,\mathrm{e}^{-0.030t}$, in °C and minutes. After 20 minutes it is $20 + 65\,\mathrm{e}^{-0.60} = 20 + 65 \times 0.5488 = 55.7$. For 60 °C the difference must fall from 65 to 40, so $t = \ln(65/40)/0.030 = 0.4855/0.030 = 16.2$ minutes.

The friend halves the wrong number. Let him go on: after 115 minutes his tea would have $85/32 = 2.7$ °C, in a room of 20 °C. What halves is the distance from the resting value, 65, 32.5, 16.25 and so on. If he counts in kelvin, his mistake gets even larger, for half of 358 K is 179 K. The distance is the same on both scales.
:::

::: answer exr:req-milk
Milk first gives 58.3 °C after ten minutes, and milk last gives 57.6 °C. Milk of 20 °C makes no difference. If the fuller cup has a smaller $k$, milk first wins by a larger margin.
:::

::: solution exr:req-milk
*Milk now.* The mixture has $(200 \times 85 + 40 \times 5)/240 = 71.7$ °C. After ten minutes it is $20 + 51.7\,\mathrm{e}^{-0.30} = 58.3$ °C.

*Milk later.* The black tea has $20 + 65\,\mathrm{e}^{-0.30} = 68.2$ °C after ten minutes. Then the milk comes in: $(200 \times 68.15 + 40 \times 5)/240 = 57.6$ °C.

The hot tea loses more heat to the room. But the difference is only 0.6 degrees, and few tongues would notice.

*Milk at room temperature* does something simple to the distance from the room: it multiplies it by $200/240$. The cooling multiplies it by $\mathrm{e}^{-0.30}$. The order of two multiplications does not matter, so both ways give 60.1 °C. The cold milk is different, because it stands 15 degrees *below* the room. If you leave it in the refrigerator until the end, nothing warms it. If it is in the cup, the room does a little of the work.

*The fuller cup.* It holds more, and loses heat through nearly the same surface. If $k$ falls in proportion to the volume, it is $0.030 \times 200/240 = 0.025$ per minute, and milk first gives $20 + 51.67\,\mathrm{e}^{-0.25} = 60.2$ °C. Now it is 2.6 degrees warmer than milk last. This point, which the first calculation left out, counts more than the rest.
:::

::: answer exr:req-wrong-separation
The units do not fit, since $r_0$ and $k$ cannot be subtracted. And with $c_0 = 0$ the formula stays at zero for ever, although something is made. The mistake is in the first step. The right solution is $c = \frac{r_0}{k}\left(1 - \mathrm{e}^{-kt}\right)$.
:::

::: solution exr:req-wrong-separation
$r_0$ is in mol/(L s) and $k$ in 1/s, so $r_0 - k$ has no meaning. There is a third sign as well. The equation has a resting value, $r_0/k$, and the formula goes to zero or grows without end.

In the first line the friend divides by $c$, but only one of the two terms. Divided correctly, the right side is $r_0/c - k$, and the $c$ is still there. To separate, divide by the *whole* right side:
$$ \frac{\mathrm{d}c}{r_0 - k\,c} = \mathrm{d}t. $$
Or do not separate at all and use the distance, as in @der:req-distance: $a = r_0$, $b = k$, and with $c_0 = 0$ you have the answer above. Put it back: its slope is $r_0\,\mathrm{e}^{-kt}$, and $r_0 - k\,c = r_0 - r_0(1 - \mathrm{e}^{-kt})$ is the same.
:::

::: answer exr:req-early-c
After 1 minute the short formula gives 0.48 molecules and the exact one 0.44. After 4 minutes it is 7.7 against 5.5. For D expect $t^3$.
:::

::: solution exr:req-early-c
With $[\mathrm{A}]$ constant and no loss, B grows as a straight line, $[\mathrm{B}] = k_1[\mathrm{A}]_0\,t$. The slope of C is $k_2[\mathrm{B}] = k_1k_2[\mathrm{A}]_0\,t$. Add up, and the area under a straight line is a triangle: $[\mathrm{C}] = \tfrac12 k_1k_2[\mathrm{A}]_0\,t^2$.

For the 64 molecules $\tfrac12 \times 0.10 \times 0.15 \times 64 = 0.48$, so C is $0.48\,t^2$. The exact values are 0.44, 1.63 and 5.55 after 1, 2 and 4 minutes, against 0.48, 1.92 and 7.68. The short formula is always too high, because in truth A gets less and B loses some.

Each further step means adding up once more, so the power goes up by one: $\tfrac16 k_1k_2k_3[\mathrm{A}]_0\,t^3$ for D. A substance that starts like a parabola had at least one step before the last one. This tells a chemist something, if the first readings are good enough.
:::

::: answer exr:req-lead
*(a)* After 33 days. (b) 13.9 and 82.3 percent. (c) After a year the short way is good within 1 percent, and after 30 days it is nearly a third too high. (d) That of the polonium, by 1.7 percent.
:::

::: solution exr:req-lead
The constants are $k_1 = 8.537 \times 10^{-5}$ for lead, 0.1383 for bismuth and 0.005009 for polonium, all per day.

*(a)* The bracket of @eq:req-activity is 0.99 when $\mathrm{e}^{-(k_2 - k_1)t} = 0.01$, so after $4.605/0.1382 = 33$ days. The lead has lost only 0.3 percent in this time. For the bismuth the supply is as good as steady.

*(b)* Without the bismuth it is a chain of two steps, with 0.005009 as the second constant. The activity in percent of the lead at the start is $100\,\frac{k_2}{k_2 - k_1}(\mathrm{e}^{-k_1t} - \mathrm{e}^{-k_2t})$. After 30 days this is $101.73 \times (0.9974 - 0.8605) = 13.9$, and after 365 days it is $101.73 \times (0.9693 - 0.1607) = 82.3$.

*(c)* On average a nucleus stays bismuth for $5.012/\ln 2 = 7.2$ days. The polonium runs behind by about this time. In the first month that is much. After a year the curve is flat, and a week makes no difference. So you may leave out a fast step when you ask for times that are long compared with its mean life.

*(d)* The quotient of the activities rests at $k_2/(k_2 - k_1) = 1.017$. The polonium is a little more active than the lead that feeds it, for the reason of @sec:req-follows: it still remembers a time when there was more lead. After five years the lead has 86 percent of its first activity, and the polonium has 87 percent of the same number.
:::

::: answer exr:req-two-tanks
It is A → B → C with two equal constants, 0.050 per minute. The second tank is darkest after 20 minutes, with 7.4 g in it, so 0.074 g/L. With 50 L in the second tank it is darkest after 13.9 minutes, with 5.0 g in it and 0.10 g/L. For the water that leaves, the order of the tanks does not matter.
:::

::: solution exr:req-two-tanks
In each minute $5.0/100 = 0.050$ of a tank is replaced. Let $m_1$ and $m_2$ be the masses of dye. Then
$$ \frac{\mathrm{d}m_1}{\mathrm{d}t} = -\qty{0.050}{}\,m_1, \qquad \frac{\mathrm{d}m_2}{\mathrm{d}t} = \qty{0.050}{}\,m_1 - \qty{0.050}{}\,m_2. $$
Nothing changes chemically here, but the equations do not know that. By @eq:req-equal $m_2 = 20\ \mathrm{g} \times kt\,\mathrm{e}^{-kt}$. The top is at $1/k = 20$ min, with $20/\mathrm{e} = 7.4$ g in 100 L.

A tank of 50 L has $k_2 = 0.10$ per minute. The top is at $\ln 2/0.050 = 13.9$ min. By then the first tank has fallen to $20 \times \mathrm{e}^{-0.693} = 10$ g, and by @eq:req-top $m_2 = 10 \times 0.050/0.10 = 5.0$ g. In 50 L that is 0.10 g/L.

With the small tank first there are 10 g in the second tank at the same time. But this tank has 100 L, so again 0.10 g/L. The water that flows out carries $k_2m_2$ per minute, and that is the signal of @der:req-swap. It does not change when the constants change places. Somebody who only sees the pipe at the end cannot tell which tank is the larger one.
:::

::: answer exr:req-second-wash
A second wash after 11 to 12 hours is best, at seven to eight in the evening. The two give 166 percent of what one wash a day gives. At five in the afternoon it is 164 percent.
:::

::: solution exr:req-second-wash
After $h$ hours the second wash finds the share $f(h)$ of @ex:req-generator, and the column starts again with the molybdenum that is left. So the morning wash finds $\mathrm{e}^{-k_1h}f(24\ \mathrm{h} - h)$.

| Hour of the second wash | after 6 h | 9 h | 11.4 h | 12 h | 14 h |
| --- | --- | --- | --- | --- | --- |
| Second wash, % | 61.3 | 77.7 | 86.5 | 88.3 | 92.9 |
| Next morning, % | 92.2 | 86.2 | 79.7 | 77.8 | 70.6 |
| Together, % | 153.6 | 163.9 | 166.3 | 166.1 | 163.5 |

It is not twice as much, because the column does not get a full day either time. In half a day it fills to 88 percent. So two washes find more than one, for the technetium that is taken out early cannot decay in the column, but it is less than double. The best place is near the middle of the day and a little before it, since the molybdenum gets weaker. At five in the afternoon you get 164 in the place of 166. Again the top is flat, and the working day may decide.
:::

::: hint exr:req-exposure
A bit of deposit that came $x$ minutes before the end of the exposure is $t + x$ minutes old. Its activity is the old curve at the time $t + x$. Then add up from $x = 0$ to $x = \theta$. For (b) use $\mathrm{e}^{-u} \approx 1 - u + \tfrac12u^2$ twice, once in each direction.
:::

::: answer exr:req-exposure
With the clock at the start of the exposure the misfit is 5.2 percent of the top, and with the clock at its end 2.3 percent. The plain formula has 1.8 percent. So the ten minutes do not explain the difference. They make it larger.
:::

::: solution exr:req-exposure
*(a)* In each short time $\mathrm{d}x$ the same amount of A comes. The part of age $t + x$ has an activity proportional to $\mathrm{e}^{-k_1(t+x)} - \mathrm{e}^{-k_2(t+x)}$, by @eq:req-signal. Add up over $x$:
$$ \int_0^\theta \mathrm{e}^{-k(t + x)}\,\mathrm{d}x = \mathrm{e}^{-kt}\,\frac{1 - \mathrm{e}^{-k\theta}}{k} = g\,\mathrm{e}^{-kt}, $$
once for each constant.

*(b)* For small $k\theta$ the bracket $1 - \mathrm{e}^{-k\theta}$ is nearly $k\theta - \tfrac12(k\theta)^2$. So $g \approx \theta\,(1 - \tfrac12k\theta) \approx \theta\,\mathrm{e}^{-k\theta/2}$, and $g\,\mathrm{e}^{-kt} \approx \theta\,\mathrm{e}^{-k(t + \theta/2)}$. The factor $\theta$ is the same for both constants. What remains is the old curve, five minutes later on its way. On average the deposit is five minutes old when the rod comes out. For the ten minutes of the rod the two formulas differ by less than 0.1 percent of the top.

*(c)* The shares of the top are

| Time, min | 15 | 30 | 60 | 120 | 220 | 305 | Misfit |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Reading | 0.23 | 0.37 | 0.63 | 0.91 | 1.00 | 0.96 | |
| Clock starts when the rod goes in | 0.137 | 0.314 | 0.578 | 0.869 | 0.999 | 0.975 | 5.2 % |
| Clock starts when the rod comes out | 0.258 | 0.414 | 0.646 | 0.897 | 1.000 | 0.969 | 2.3 % |
| Plain formula | 0.200 | 0.366 | 0.614 | 0.883 | 1.000 | 0.972 | 1.8 % |

The first three readings, on the way up, lie between the second and the third line of numbers. A shift of about 2 minutes would bring the curve near them, and an exposure of ten minutes gives a shift of $+5$ or of $-5$. So the exposure is a real effect, and it has to go into a good calculation. But by itself it is not the reason. Something else is there that the book does not tell. Perhaps the gas did not come and go at once, or the instrument needed some time. We cannot know.
:::

::: hint exr:req-way-back
Put the two exponentials into the two rules and cancel $\mathrm{e}^{-\lambda t}$. You get two equations for $a$ and $b$. Multiply them so that $a$ and $b$ cancel. For (d) ask with which chance a molecule in B goes on to C, and how often it has to try on average.
:::

::: answer exr:req-way-back
*(b)* $\lambda^2 - (k_1 + k_2 + k_\mathrm{r})\,\lambda + k_1k_2 = 0$. (c) $\lambda = 1$ and 6 per hour, $[\mathrm{B}] = 0.4\,[\mathrm{A}]_0(\mathrm{e}^{-t} - \mathrm{e}^{-6t})$ with $t$ in hours, and the top is at 0.36 h with 23 percent. (d) The mean time is 1.17 h, against 0.83 h without the way back. (e) No.
:::

::: solution exr:req-way-back
*(a)* $\mathrm{d}[\mathrm{A}]/\mathrm{d}t = -k_1[\mathrm{A}] + k_\mathrm{r}[\mathrm{B}]$ and $\mathrm{d}[\mathrm{B}]/\mathrm{d}t = k_1[\mathrm{A}] - (k_\mathrm{r} + k_2)[\mathrm{B}]$.

*(b)* The slope of $a\,\mathrm{e}^{-\lambda t}$ is $-\lambda$ times the function. So the rules give $(k_1 - \lambda)\,a = k_\mathrm{r}\,b$ and $(k_\mathrm{r} + k_2 - \lambda)\,b = k_1\,a$. Multiply the left sides and the right sides, and $a\,b$ cancels:
$$ (k_1 - \lambda)(k_\mathrm{r} + k_2 - \lambda) = k_1k_\mathrm{r}. $$
Multiply out, and the two terms $k_1k_\mathrm{r}$ cancel. What is left is the equation of the answer.

*(c)* $\lambda^2 - 7\lambda + 6 = 0$ has the solutions 1 and 6. For $\lambda = 1$ the first condition says $b = \tfrac12a$, and for $\lambda = 6$ it says $b = -2a$. At the start A is 1 and B is 0, so the two parts of A are $\tfrac45$ and $\tfrac15$:
$$ [\mathrm{A}] = [\mathrm{A}]_0\left(\tfrac45\,\mathrm{e}^{-t} + \tfrac15\,\mathrm{e}^{-6t}\right), \qquad [\mathrm{B}] = [\mathrm{A}]_0\,\tfrac25\left(\mathrm{e}^{-t} - \mathrm{e}^{-6t}\right). $$
The top is at $\ln 6/5 = 0.358$ h. There A is 0.582 and B is 0.233. The gain is $2 \times 0.582 = 1.16$ and the loss $5 \times 0.233 = 1.16$. Look at the two values of $\lambda$. Neither of them is a constant of a step. Somebody who fits two exponentials finds 1 and 6 per hour and has not found $k_1$ or $k_2$.

*(d)* From B a molecule goes on to C with the chance $p = k_2/(k_\mathrm{r} + k_2)$, and otherwise it goes back. On average it needs $1/p$ rounds, as you need six throws of a die for one six. Each round lasts $1/k_1$ in A and $1/(k_\mathrm{r} + k_2)$ in B. So
$$ \frac{k_\mathrm{r} + k_2}{k_2}\left(\frac{1}{k_1} + \frac{1}{k_\mathrm{r} + k_2}\right) = \frac{k_\mathrm{r} + k_2}{k_1k_2} + \frac{1}{k_2} = \frac{1}{k_1} + \frac{1}{k_2} + \frac{k_\mathrm{r}}{k_1k_2}. $$
With the numbers it is $\tfrac12 + \tfrac13 + \tfrac13 = 1.17$ hours. The last term is the price of the way back. If $k_\mathrm{r}$ is much larger than $k_2$, this term is the largest of the three. That is the case of @sec:fas-not-the-first. There the forward steps and their two constants do not tell you how long it takes.

*(e)* The sum $k_1 + k_2 + k_\mathrm{r}$ and the product $k_1k_2$ stay, so both $\lambda$ stay. The slope of C is $k_2[\mathrm{B}]$, and with the general form of (c) this is $[\mathrm{A}]_0\,k_1k_2\,(\mathrm{e}^{-\lambda_1t} - \mathrm{e}^{-\lambda_2t})/(\lambda_2 - \lambda_1)$, where $\lambda_1$ is the smaller one. So C is blind to the exchange here too, as long as $k_\mathrm{r}$ stays the same.
:::

::: hint exr:req-drug
The late part of B always belongs to the smaller of the two constants, whichever step it is. For (d) you need an experiment without a tablet, or the height of the curve.
:::

::: answer exr:req-drug
*(a)* After 1.9 h, 82 percent. (b) After 13.9 h, 25 percent. (c) 6.9 h for the quick tablet and 13.9 h for the slow one. The second is the half-life of the tablet and not of the body. (d) A measurement without the tablet, with the substance given straight into the blood in a hospital. The late half-life then belongs to the body.
:::

::: solution exr:req-drug
*(a)* $t_\mathrm{max} = \ln(1.5/0.10)/1.4 = 2.708/1.4 = 1.9$ h. A is then $\mathrm{e}^{-1.5 \times 1.934} = 0.055$, and B is $0.055 \times 1.5/0.10 = 0.82$. (b) $t_\mathrm{max} = \ln 2/0.05 = 13.9$ h. A is 0.50 and B is $0.50 \times 0.05/0.10 = 0.25$. The slow tablet never gives a high value, but it lasts: after 36 hours there is 14 percent in the blood, against 3 percent from the quick one.

*(c)* The slower exponential is left at the end. For the quick tablet it is $k_\mathrm{e}$, with $\ln 2/0.10 = 6.9$ h. For the slow one it is $k_\mathrm{a}$, with $\ln 2/0.05 = 13.9$ h. The body removes the substance as fast as before. But it can only remove what has arrived, and the tablet sets the pace. The person has measured the tablet.

*(d)* A measurement without a tablet. In a hospital the substance can go straight into the blood, from a drip. Then there is no first step, and the curve falls with $k_\mathrm{e}$ from the start. Another tablet with a faster release would do as well: if the late half-life changes, it belonged to the tablet. The shape of one curve cannot decide it (@sec:req-swap). The height could, but only if the whole dose reaches the blood, and nobody may take that for granted. This is a problem about curves. It has no advice about a medicine in it.
:::

::: hint exr:req-fifty-or-hundred
A is the same in both mechanisms, and $[\mathrm{A}] + [\mathrm{B}] + [\mathrm{C}]$ is the start. What does this say about the difference in B and the difference in C? For the size, use the short formula @eq:req-steady.
:::

::: answer exr:req-fifty-or-hundred
The two mechanisms differ by at most 0.9 percent of the start, in B as well as in C, at a tenth of the time $1/k_1$. You need an error of about 0.3 percent of the start or less. For C that is a small part of the reading. For B it is a third of the reading. Take the instrument that reads B.
:::

::: solution exr:req-fifty-or-hundred
A does not know the second step. So what is missing in C must be in B, and the two differences have the same size and opposite signs. By @eq:req-steady B is about $[\mathrm{A}]/50$ or $[\mathrm{A}]/100$, which is 2 or 1 percent of A. The difference is about 1 percent of A. It is largest early, when A is still nearly the whole, but B must have had time to build up.

The exact values, in percent of the start:

| Time in units of $1/k_1$ | 0.02 | 0.05 | 0.1 | 0.2 | 0.5 | 1 |
| --- | --- | --- | --- | --- | --- | --- |
| B, ratio 50 | 1.25 | 1.77 | 1.83 | 1.67 | 1.24 | 0.75 |
| B, ratio 100 | 0.85 | 0.95 | 0.91 | 0.83 | 0.61 | 0.37 |
| Difference | 0.40 | 0.82 | 0.92 | 0.84 | 0.63 | 0.38 |

*(a)* and (b) Measure at about a tenth of $1/k_1$. To tell two values apart that differ by 0.9, the error should be about a third of that, 0.3 percent of the start. For C the two values are 7.7 and 8.6 there, so you compare two numbers that are nearly equal. For B you compare 1.8 with 0.9, and one is twice the other.

*(c)* The one for B. Its error of 0.2 is less than a fourth of the difference. The error of 0.5 of the other one is more than half of it. With many readings the second instrument may still do it, but only if its error is chance and not a fault in its scale.

*(d)* Little. If $k_1$ is free, a value that is 1 percent smaller moves the curve for the ratio 100 toward the curve for the ratio 50. At half of $1/k_1$ the two then differ by 0.32 percent of the start in the place of 0.63, and at $1/k_1$ by almost nothing. So the late readings do not help any more. Only the early ones still know the difference, for C begins as a parabola: at a tenth of $1/k_1$ there is still 0.83 percent between the two. But an error of a hundredth of $1/k_1$ in the start of the clock changes C there by 0.9 percent, and hides this too. With B you have no such trouble. Nobody confuses a factor of two in the height with 1 percent in $k_1$. *Measure the substance that differs, and not the one that is easy to see.*
:::
