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

## First steps

::: answer exr:num-three-halvings
Between 2.5 and 2.625. The hydroxide is far too small to count at such a pH.
:::

::: solution exr:num-three-halvings
The hydroxide is about $10^{-12}$ mol/L there, which is nothing beside a thousandth.

| pH | plus | minus | so the pH is |
| --- | --- | --- | --- |
| 2.5 | 0.003 16 | 0.002 97 | higher |
| 2.75 | 0.001 78 | 0.005 05 | lower |
| 2.625 | 0.002 37 | 0.003 89 | lower |

It lies between 2.5 and 2.625. The first guess was already nearly right, and the test said so: the two sides differ by only 6 percent. Halving takes no notice of that. The root is at pH 2.514.
:::

::: answer exr:num-how-many
Ten with the pH. With the concentration 23 near $10^{-6}$ and 13 near $10^{-3}$.
:::

::: solution exr:num-how-many
One percent of a concentration is $\log_{10} 1.01 = 0.0043$ of a pH. The pH lies in an interval of the width 5, so $5/2^{n+1}$ must be at most 0.0043. That needs $2^{n+1} \ge 1160$, and $2^{11} = 2048$ does it: ten guesses, wherever the root is.

For the concentration the width is 0.1 mol/L. Near $10^{-6}$ one percent is $10^{-8}$, so $2^{n+1} \ge 10^7$, and this takes 23 guesses. Near $10^{-3}$ it is $10^{-5}$, and 13 guesses will do. Halving the pH treats all sizes alike. Halving the concentration looks for a small number with a coarse rule.
:::

::: answer exr:num-which-roots
1. A one, B three, C one. 2. A and B. 3. The one at 4.2. 4. There is no change of sign, so halving cannot begin.
:::

::: solution exr:num-which-roots
1. A has one positive zero, at 3.1. The other two are negative, and as concentrations they mean nothing. B has three. C has one, at 2.4, where it only touches the line.
2. For A and for B, because the curve is below the line at 0 and above it at 5.
3. The middle is 2.5, and there B is below the line. So the part from 2.5 to 5 is kept, and it has only the root at 4.2 in it. Halving finds one root and does not tell you that there are two more.
4. C is never below the line. No interval has a change of sign, and halving cannot begin. The tangent works, though more slowly than usual, because the slope is zero at the root itself. Or you look for the lowest point, which is a zero of the slope.
:::

::: answer exr:num-three-steps
0.551 with whole days, 0.568 with half days, 0.585 from both together. The formula gives 0.583.
:::

::: solution exr:num-three-steps
With whole days the factor is 0.82: 0.820, 0.672, 0.551. With half days it is 0.91, and six of them give 0.568. The difference is 0.017, so the second run still lacks about as much, and the better answer is $0.568 + 0.017 = 0.585$. The formula gives 0.583. Two poor runs have made a good one.
:::

::: answer exr:num-next-step
2 and 1 mmol/L; $k = 0.25$ per minute. The long step lands at $-2$ mmol/L, and no glass can hold that.
:::

::: solution exr:num-next-step
A step of 2 minutes takes away one half, so $k\,\Delta t = 0.5$ and $k = 0.25$ per minute. The next steps land at 2 and at 1. The formula has 4.85, 2.94 and 1.79 at these times, so the walk is too low.

The first slope is $-2$ mmol/L per minute. Five minutes of it are $-10$, and the dashed line ends at $-2$ mmol/L. In the glass this would mean that more molecules have broken down than there were. The slope belongs to the first moment, when all of them were there. While they get fewer, fewer break down in each minute, and the long step did not look.
:::

::: answer exr:num-wrong-line
The line of 3 minutes. It should be 0.512, 0.434, 0.054. What went to C was not taken out of B.
:::

::: solution exr:num-wrong-line
Add up each line. The sums are 1, 1, 1, 1.034 and 1.035 (the last digit is rounding). The line of 3 minutes is wrong. In this step C got 0.034 from B, and nobody took it out of B. The line should be 0.512, 0.434 and 0.054.

The next line was computed from the wrong one. The step itself is done correctly, since the sum did not change any more, but B and C are too large. One fault travels through all the lines after it, so look for the *first* line where the sum breaks.
:::

::: answer exr:num-sum-not-enough
For example a wrong constant, a step that is too long, and a loss that is computed from the wrong substance.
:::

::: solution exr:num-sum-not-enough
Four examples. A rate constant is wrong: the sum stays 1, and a known case, or somebody who reads the source again, finds it. The step is too long: half the step finds it. Two constants are exchanged: the known case finds it, for example with the second constant set to zero. What goes to C is computed from A and not from B: again the known case finds it, and @exr:num-keeps-the-sum has this one. The sum only tests that nothing gets lost on the way from one box to the next. It does not know how much should have gone.
:::

## Two ideas at once

::: answer exr:num-methanoic
pH 2.90. The short formula says 2.87, and its concentration is too high by 7 percent.
:::

::: solution exr:num-methanoic
In mmol/L the constant is 0.18 and the acid is 10, so $x^2 + 0.18\,x - 1.8 = 0$. The short formula gives $\sqrt{1.8} = 1.3416$. There the height is $0.18 \times 1.3416 = 0.2415$ and the slope is $2.6833 + 0.18 = 2.8633$. The way is 0.0843, and you land at 1.2573. The next landing is 1.2547, where it stays.

So $h = 1.255\times10^{-3}$ and the pH is 2.90. The short formula says 2.87. Its concentration is too high by 7 percent. For ethanoic acid with 0.10 mol/L it was 0.7 percent. The short formula forgets the part that has already lost its proton. Here this is one molecule in eight, and there it was one in 76.
:::

::: answer exr:num-gas-twenty
1.135 L. The simple law is wrong by 10 percent here, and by 37 percent at 50 bar.
:::

::: solution exr:num-gas-twenty
The simple law says $24.943/20 = 1.2472$ L. The pressure there is $20.71 - 2.35 = 18.36$ bar, so 1.64 bar are missing. The slope is $-17.195 + 3.773 = -13.42$ bar/L. The volume must shrink by 0.122 L, and you land at 1.1248 L. There the pressure is 20.16 bar and the slope is $-16.16$ bar/L, so you go back up by 0.0099 L, to 1.1347 L. One more tangent changes the last digit to 1.1348.

The simple law is wrong by 10 percent here and by 37 percent at 50 bar. The molecules are farther apart, so their pull matters less. A start that is wrong by a tenth lies in the region where the digits double, and one that is wrong by a third needs a jump or two to get there.
:::

::: answer exr:num-longest-step
$2/k$ for both. The smallest value of the factor of Heun is one half, at $k\,\Delta t = 1$.
:::

::: solution exr:num-longest-step
A forward step gives $T_\mathrm{new} = T - k\,\Delta t\,(T - T_\mathrm{r})$. Subtract $T_\mathrm{r}$ on both sides: $T_\mathrm{new} - T_\mathrm{r} = (1 - k\,\Delta t)(T - T_\mathrm{r})$. This is the decay of @eq:num-forward-factor again, for the distance. So the longest step is $2/k$. If it is longer, the cup jumps from hot to colder than the room, then to hotter than at the start, and so on.

The factor of Heun is $1 - x + \frac{1}{2}x^2$ with $x = k\,\Delta t$. It is smaller than 1 as long as $\frac{1}{2}x^2 < x$, so for $x < 2$: the same limit. Write it as $\frac{1}{2} + \frac{1}{2}(1 - x)^2$, and you see that it is never below one half. This walk does not swing. When the step is too long, it climbs, away from the room. The better method does not allow a longer step. It makes a short step more exact.
:::

::: answer exr:num-order-runs
R: forward, 2 minutes, 0.8. P: forward, 5 minutes, 0.5. Q: forward, 15 minutes, $-0.5$. S: backward, 5 minutes, 0.667.
:::

::: solution exr:num-order-runs
R is the forward run with 2 minutes and the factor 0.8. P is the forward run with 5 minutes and the factor 0.5. Q is the forward run with 15 minutes and the factor $1 - 1.5 = -0.5$. S is the backward run with 5 minutes and the factor $1/1.5 = 0.667$. It is the only one above the curve.

In the table of Q a share is negative, and nobody can overlook that. The other three fall smoothly, and their tables look alike. Without the formula you would suspect none of them, and P and S are wrong by as much as 0.12 and 0.08. Only a second run with half the step shows it.
:::

::: answer exr:num-two-sours
More sour by a little, pH 1.94. Nearly all the oxonium comes from the citric acid.
:::

::: solution exr:num-two-sours
With $c_1$ for the citric acid and $c_2$ for the ethanoic acid the balance is
$$ h = c_1\,z(h) + \frac{K_\mathrm{a}\,c_2}{h + K_\mathrm{a}} + \frac{K_\mathrm{w}}{h}. $$
At pH 1.95 the plus side is 0.0112. The citric acid gives $0.125 \times 0.0897 = 0.0112$, which is no wonder, since this is the pH of the lemon part by itself. The ethanoic acid adds $1.738\times10^{-5} \times 0.415/0.0112 = 0.000\,64$. There is a little too much minus, so the pH is a little lower: 1.94.

The mixture is nearly as sour as the lemon part, and the vinegar, with three times as many molecules, adds almost nothing. The oxonium of the citric acid pushes the ethanoic acid back, so that only one of its molecules in 650 gives a proton away.
:::

::: answer exr:num-own-exponent
0.567 143. The tangent needs three jumps for six digits, and putting back in needs nine rounds for three decimals.
:::

::: solution exr:num-own-exponent
1. The left side $x$ rises and the right side $\mathrm{e}^{-x}$ falls, so they meet at most once. At 0 the left side is smaller (0 against 1), and at 1 it is larger (1 against 0.368). So they meet, between 0 and 1.
2. Take $F = x - \mathrm{e}^{-x}$ with the slope $1 + \mathrm{e}^{-x}$. From 0.5 the height is $-0.1065$ and the slope is 1.6065, so you land at 0.5663. The next landings are 0.567 14 and 0.567 143. Three jumps, six digits.
3. The rounds give 0.6065, 0.5452, 0.5797, 0.5601, 0.5712, 0.5649 and so on. Each error is about 0.57 times the one before, with the other sign, since the slope of $\mathrm{e}^{-x}$ at the root is $-0.567$. An error of 0.067 must become smaller than 0.0005. That takes 9 rounds. Putting back in needs no slope, and it pays for that with rounds.
:::

::: answer exr:num-tank
0.259 is left with steps of 2 minutes. The best answer from the four runs is 0.19.
:::

::: solution exr:num-tank
| time, min | $c$ | $T$, °C | $k$, 1/min | loss in the step |
| --- | --- | --- | --- | --- |
| 0 | 1.000 | 20.0 | 0.050 | 0.100 |
| 2 | 0.900 | 24.0 | 0.066 | 0.119 |
| 4 | 0.781 | 28.8 | 0.092 | 0.143 |
| 6 | 0.638 | 34.5 | 0.136 | 0.174 |
| 8 | 0.464 | 41.4 | 0.221 | 0.205 |
| 10 | 0.259 | 49.6 | | |

About a quarter is left, and in the cool tank it would be 0.607. The four runs 0.259, 0.219, 0.202 and 0.194 differ by 0.040, 0.017 and 0.008. The differences halve, so about 0.008 still follows, and the best answer is 0.19. (Steps of 0.001 minutes give 0.188.)

The first column of numbers hides something odd. The amount that is left gets smaller, and still the loss gets *larger* from step to step. Whoever watches the thermometer sees it rise slowly at first, then faster and faster, and near the end it stops. Nothing new was added, and the tank ran away by its own heat. Engineers fear this curve, because for the first minutes it looks harmless.
:::

## Longer ones

::: answer exr:num-base-one-root
3. pH 9.25. The hydroxide shifts it by less than a thousandth.
:::

::: hint exr:num-base-one-root
Plus are $\ce{H3O+}$ and $\ce{NH4+}$, and minus are $\ce{Cl-}$ and $\ce{OH-}$. The share of the nitrogen that carries the proton is $h/(h + K_\mathrm{a})$. Write it as $1/(1 + K_\mathrm{a}/h)$ to see which way it goes. For a fence choose an $h$ at which one term of the one side is already larger than the whole other side.
:::

::: solution exr:num-base-one-root
1. $h + \dfrac{0.20\,h}{h + K_\mathrm{a}} = 0.10 + \dfrac{K_\mathrm{w}}{h}$, with $K_\mathrm{a} = 10^{-9.25} = 5.62\times10^{-10}$.
2. When $h$ grows, $K_\mathrm{a}/h$ falls, so $1/(1 + K_\mathrm{a}/h)$ rises. The plus side rises, and the minus side falls. There is at most one root. At $h = 10^{-7}$ the ammonium is 0.199 and the minus side is 0.100, so plus is larger. At $h = 10^{-13}$ the hydroxide by itself is 0.1, so the minus side is 0.2, and the plus side is only 0.000 04. The difference changes its sign between pH 7 and pH 13 and makes no jump. So there is exactly one root.
3. The table has the first guesses.

| pH | plus | minus | so the pH is |
| --- | --- | --- | --- |
| 10 | 0.030 | 0.100 | lower |
| 8.5 | 0.170 | 0.100 | higher |
| 9.25 | 0.100 | 0.100 | equal to three digits |

At pH 9.25 the plus side is 0.100 000 and the minus side is 0.100 018. The hydroxide shifts the pH by less than a thousandth. "Equal amounts, so the pH is the $\mathrm{p}K_\mathrm{a}$" is excellent here. It gets poor when both amounts come down to the size of the hydroxide, about $10^{-5}$ mol/L.
:::

::: answer exr:num-how-many-steps
3000 s. At least 1.5 million forward steps, and about 450 backward ones.
:::

::: hint exr:num-how-many-steps
For the time use $\mathrm{e}^{-3} = 0.050$. For the forward steps the limit of @eq:num-stable holds for the *fastest* rate. For the backward steps compute the share of A that is left after 100 steps, and once more after 200.
:::

::: solution exr:num-how-many-steps
$\mathrm{e}^{-3}$ is 0.050, so $kt = 3$ and $t = 3000$ s. The forward step must be shorter than $2/1000 = 0.002$ s. That makes at least 1.5 million steps. You are ready to accept an error of one percent, and it gains you nothing, because the limit is not about errors. Above it the walk explodes.

With 100 backward steps of 30 s one step divides A by 1.03, and $1/1.03^{100} = 0.0520$. With 200 steps of 15 s it is $1/1.015^{200} = 0.0509$. The formula has 0.0498. The errors are 4.5 and 2.2 percent, so they halve, as they should. For one percent you need about 450 steps. Or you take the two runs and carry the difference one more time: $0.0509 - 0.0011 = 0.0498$. That is 300 steps in all.

A backward step costs more. For these two rates it is one division for each substance, so perhaps twice the work of a forward step. For twenty substances whose molecules meet, it means solving twenty equations together, a few times in each step, and this costs far more. Even then, a few hundred steps against 1.5 million is a good trade.
:::

::: answer exr:num-heun-fourth
1. By $x^3/6$. 2. The sum is $(kt)^3\,\mathrm{e}^{-kt}/(6N^2)$, so twice the steps make a quarter of the error.
:::

::: hint exr:num-heun-fourth
The next term of the series is $-x^3/6$. An amount that is wrong by a small piece goes on decaying, and so does the piece. All the pieces arrive at the end with nearly the same size.
:::

::: solution exr:num-heun-fourth
1. $\mathrm{e}^{-x} = 1 - x + \frac{1}{2}x^2 - \frac{1}{6}x^3 + \dots$ The factor of Heun has the first three terms. So one step leaves too much, by about $x^3/6$ of what is there.
2. A piece that is made in one step shrinks in all the later ones, as the substance does. At the end each step has therefore added about $\frac{1}{6}x^3\,\mathrm{e}^{-kt}$. With $N$ steps and $x = kt/N$ the sum is
$$ N \cdot \frac{1}{6}\left(\frac{kt}{N}\right)^3 \mathrm{e}^{-kt} = \frac{(kt)^3}{6N^2}\,\mathrm{e}^{-kt}. $$
$N$ stands squared below the line. Twice as many steps make a quarter of the error.
3. With $kt = 0.9$ the formula is $0.0494/N^2$. For 5, 10 and 20 steps it gives 0.001 98, 0.000 49 and 0.000 123. The true errors are larger by about 15, 7 and 3.5 percent. The estimate gets better as the step gets shorter, which is what "about, for a small $x$" promises.
4. With the true end the method takes away too much, because the curve of the rate hangs below the slanted line. The area between them is about $x^3/12$. But the trial of Heun lands at $1 - x$ and not at $\mathrm{e}^{-x}$, so it lands too low, by about $\frac{1}{2}x^2$. The second rate is too small by this, the mean of the two by half of it, and the loss in the step by $\frac{1}{4}x^3$. Together that is $\frac{1}{12}x^3 - \frac{1}{4}x^3 = -\frac{1}{6}x^3$. The loss is too small, and too much is left, exactly as in part 1.
:::

::: answer exr:num-keeps-the-sum
1. C is there after the first step, and B and C are always equal. 2. The second loss is taken from A. 3. A known case and a second way find it.
:::

::: hint exr:num-keeps-the-sum
Where can C come from in the first step, when B is still empty? Look also at the two columns B and C beside each other.
:::

::: solution exr:num-keeps-the-sum
1. After the first step 0.100 of C is there. But C is made only from B, and at the start of the step there was no B. And B and C are equal in each line. For a chain this can happen at one moment, when the two curves cross, and not all the time.
2. The program takes both losses from the amount of A: $2 \times 0.10 = 0.20$ of A leaves A, and $2 \times 0.05 = 0.10$ *of A* goes on to C. That is not a chain. It is a fork: A turns into B and into C at the same time, with equal rates. The right rule takes the second loss from B.

| time, min | A | B | C |
| --- | --- | --- | --- |
| 2 | 0.800 | 0.200 | 0.000 |
| 4 | 0.640 | 0.340 | 0.020 |
| 6 | 0.512 | 0.434 | 0.054 |

3. The sum does not find it, because what leaves one box always arrives in another. Half the step does not find it either: the program follows its wrong rule better and better. The known case finds it. Begin with everything in B, so 0, 1, 0. Then B must decay with 0.05 per minute, and in this program nothing moves at all. The second way finds it too, if the second person writes the rule from the reaction and not from the first program.
:::
