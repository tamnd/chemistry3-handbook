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
