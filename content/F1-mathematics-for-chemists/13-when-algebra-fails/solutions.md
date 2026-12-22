---
title: Solutions
---

## Check yourself

::: answer chk:too-high-or-too-low
1. There is too much minus. So $h$ must grow, and the pH is lower than 3.5.
2. The width is 1, and the middle of the last interval is wrong by at most $1/2^{n+1}$. This must be at most 0.01, so $2^{n+1}$ must be at least 100. $2^7 = 128$ is enough, and six guesses will do.
3. No. The two curves can miss each other: one rises toward 1 and stays below it, and the other falls toward 2 and stays above it. A rising and a falling side meet at most once. That they do meet needs a second look, as at the two fences of @thm:num-one-root.
4. Here $h = K_2$, so the second and the third form are equal. The weights are $h^3 : K_1h^2 : K_1h^2 : K_1K_3h$. Divide them by $K_1h^2$, and they are $0.038 : 1 : 1 : 0.050$. The sum is 2.088, and the shares are 1.8, 47.9, 47.9 and 2.4 percent. The mean charge is $z = (1 + 2 + 3 \times 0.050)/2.088 = 1.51$.
5. pH 4.0, the middle between the two values. There the form with no charge and the form with two charges are equal, so the mean charge is 1, and the sodium balances it.
:::

::: answer chk:follow-the-tangent
1. The slope is $2x$. From 1.5 the height is 0.25 and the way is $0.25/3 = 0.08333$, so you land at 1.41667. There the height is 0.006944 and the way is $0.006944/2.8333 = 0.002451$, so you land at 1.414216. It is wrong by 0.000002.
2. About six, and then about twelve. Each digit costs halving a little more than three guesses. For three more digits it needs ten guesses, and for nine more it needs thirty.
3. Nowhere. The tangent is level there and never meets the line. In @eq:num-newton you would divide by zero.
4. At 5 bar the gas is thin, and the simple law is wrong only by a few percent. The first error is small, and a small error is what the squaring needs.
5. It has found the other root of the equation, the negative one. The arithmetic is right. Give it a start on the high side, or an interval with only positive numbers in it.
:::

::: answer chk:step-through-time
1. Each step multiplies by 0.8: 80, 64, 51.2. The formula says 54.9, so the walk is too low by 3.7.
2. The first slope is $-20$ per second and the trial lands at 80. The slope there is $-16$. The mean is $-18$, and the step lands at 82. The formula says 81.9.
3. About 0.008, the difference of the two. A better answer is $0.490 + 0.008 = 0.498$.
4. Below. The curve gets steeper all the time, and each piece keeps the slope of its start, which is too small by the end.
5. The sum is 1.060 and should be 1. The 0.060 that went to C was not taken out of B. The right line is 0.640, 0.300, 0.060.
:::

::: answer chk:fast-and-slow
1. $k\,\Delta t < 2$ gives 0.5 s. Without a swing it is $k\,\Delta t \le 1$, so 0.25 s.
2. Each step divides by $1 + 4 \times 0.5 = 3$: 33.3, 11.1, 3.7. The walk comes down calmly, and at the end it is about 15 times too high. Calm is not right.
3. The limit is $2/50 = 0.04$ minutes. One hour has 60 minutes, so you need at least 1500 steps, and more if you want no swing.
4. The slow one. If there is only the fast decay, you stop looking after a few hundredths of a second, and ten or twenty short steps are enough. It is stiff only if you want to follow something slow for a long time beside it. The unit is missing too: 100 per second is 6000 per minute, and the reaction is the same.
5. The equation is $y_\text{new} + y_\text{new}^2 = 1$. Its positive root is $(\sqrt{5} - 1)/2 = 0.618$. The formula gives 0.5, so the backward step lands too high, as in @fig:num-three-factors.
:::

::: answer chk:can-you-trust-it
1. (a) Half the step. (b) The sum. The known case finds it too. (c) Not the sum and not half the step, because the program does its work well with a wrong constant. The known case does not find it either, if you put the same 0.51 into the formula. Only somebody who reads the constant again, or who does it all in a second way from the source, will see it.
2. The changes are $-0.040$ and $-0.020$, so they halve, and what still follows is about $-0.020$. The best answer is 2.400. In the second case the changes are $-0.040$ and $-0.039$. They do not get smaller as they should. Do not trust any of the three, and look for a fault.
3. The amount of A and C together, and the amount of B and C together. Each C holds one A and one B.
4. Set the second and the third constant to zero, or to something tiny. Then only one proton can leave, and you can compare with ethanoic acid in @ex:num-acetic. You can also give it an acid with three far constants and look at the places where the pH must lie in the middle between two of them.
5. The rule can be wrong, or a constant. Something can be missing in the model. The rounding of so many steps can add up. The short step answers only one question.
:::
