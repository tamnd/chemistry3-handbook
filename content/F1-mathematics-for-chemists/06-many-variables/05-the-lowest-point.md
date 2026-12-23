---
title: The lowest point
---

You walk over a hilly field in thick fog. You look for the lowest place, but you see only your own shoes. What can your feet tell you? They feel the slope ahead and the slope to the side. If one of the two is not zero, there is a lower place beside you, so you go on. When both are zero, you stop.

## Two slopes, both zero {#sec:var-flat-point}

Cut the field through the lowest point. The cut is a curve with one input, and it is lowest at the same place. For such a curve @thm:slo-flat of Chapter 4 already knows the answer.

::: theorem thm:var-flat-point (The lowest point is flat both ways) {lean="none: a rule of calculus that the library Mathlib has, and the proofs of this volume use it"}
A quantity $f$ depends on $x$ and $y$. It has its smallest value at a point inside its range, and it has both partial derivatives there. Then both are zero:
$$ \left(\frac{\partial f}{\partial x}\right)_y = 0, \qquad \left(\frac{\partial f}{\partial y}\right)_x = 0. $$ {#eq:var-flat-point}
The same holds for the largest value.
:::

::: proof
Hold $y$ at its value in the lowest point, and let only $x$ change. This is a curve with one input. No point of it lies lower than ours, for no point of the whole surface does. By @thm:slo-flat its slope there is zero. Then hold $x$ and do the same with $y$.
:::

And the directions between ahead and aside? If there is a flat tile, its height is made of the two slopes only, as in @eq:var-total. With two zeros it lies level in every direction, so two slopes are enough.

But the rule goes only one way, like the old one. A level tile can lie at the bottom of a bowl or on a hilltop. With two inputs there is a third place, which no curve has. Look at the right picture of @fig:var-flat-points before you read on. What is it?

::: figure fig:var-flat-points {fig=f1-06-flat-points width=1}
Three places where both slopes are zero. The two lines on each surface are the cuts through the point.
:::

## The best line again {#sec:var-best-line}

In Chapter 9 of F3 there are five points and a line that should fit them best (@sec:fit-by-hand). The points are the vitamin C clock: $x$ is the mass of vitamin C in milligrams, and $y$ the time in seconds until the blue comes [@kerr2019, Table 1]. The best line has the smallest sum of squares. F3 finds it by completing squares, without any slope, and shows that there is only one. Now do it with your feet.

First you have to turn your head round. In this field $x$ and $y$ are no directions. They are ten fixed numbers from a notebook. The directions are $A$ and $B$, the constant and the slope of the line. Each place in the field is one line, and the height of the field is its sum of squares:
$$ Q(A, B) = \sum_i (y_i - A - Bx_i)^2. $$ {#eq:var-sum}

::: derivation der:var-least-squares (The two conditions for the best line)
1. Hold $B$ and take the slope with $A$. By @eq:slo-chain each square gives twice its bracket times the slope of the bracket, and the bracket falls by 1 when $A$ grows by 1:
$$ \left(\frac{\partial Q}{\partial A}\right)_B = -2\sum_i (y_i - A - Bx_i). $$
2. Hold $A$ and take the slope with $B$. Now the bracket falls by $x_i$:
$$ \left(\frac{\partial Q}{\partial B}\right)_A = -2\sum_i x_i\,(y_i - A - Bx_i). $$
3. At the lowest point both are zero. Put the sums in order, with $N$ for the number of points:
$$ \begin{aligned} N A + B\sum_i x_i &= \sum_i y_i, \\ A\sum_i x_i + B\sum_i x_i^2 &= \sum_i x_i y_i. \end{aligned} $$ {#eq:var-normal}
:::

::: lean der:var-least-squares
**A computer checked this.** Lean checked that a line satisfies @eq:var-normal exactly when no other line has a smaller sum of squares. So the flat point of this surface is always its lowest point. When the points do not all stand at the same $x$, there is one such line and no second one. Whether a straight line is the right picture for the data is a question that the proof does not answer.
:::

The first condition says that the distances of the points from the line add up to zero. The second says the same after each distance has been multiplied by its $x$, as in @fig:var-balance. Squares have gone in, and two equations of the simplest kind have come out. This is one good reason to square the distances. With fourth powers you would get cubes, and the two equations would be much harder to solve.

::: figure fig:var-balance {fig=f1-06-balance width=1}
The two conditions for the clock. Left: how far each point lies above or below the best line. Right: the same numbers, each multiplied by its $x$. In both graphs the bars add up to zero. Data: [@kerr2019, Table 1], rounded.
:::

::: example ex:var-line (Two equations for the clock)
For the five points $\sum x_i = 459$, $\sum y_i = 626$, $\sum x_i^2 = 51{,}999$ and $\sum x_i y_i = 71{,}704$. The two conditions are
$$ \begin{aligned} 5A + 459B &= 626, \\ 459A + 51999B &= \qty{71704}{}. \end{aligned} $$
Multiply the first by $459/5 = 91.8$. It becomes $459A + 42{,}136.2B = 57{,}466.8$. Take this from the second, and $A$ is gone:
$$ \qty{9862.8}{}\,B = \qty{14237.2}{}, \qquad B = \qty{1.4435}{s/mg}. $$
The first condition then gives $A = (626 - 459 \times 1.4435)/5 = \qty{-7.3}{s}$. It is the line of F3, and even the numbers 9862.8 and 14,237.2 are those of its table.
:::

## A valley that lies aslant {#sec:var-aslant}

Now try the walk itself. Start with the line $y = 1.4x$, so $A = 0$ and $B = 1.4$. Your feet say
$$ \left(\frac{\partial Q}{\partial A}\right)_B = 2(5 \times 0 + 459 \times \qty{1.4}{} - 626) = \qty{33.2}{s}, \qquad \left(\frac{\partial Q}{\partial B}\right)_A = 2(\qty{51999}{} \times \qty{1.4}{} - \qty{71704}{}) = \qty{2189}{mg.s}. $$

Do not compare the two numbers, for their units are not the same. But both are positive. The field rises when $A$ grows, and it rises when $B$ grows. So you should make $A$ smaller and $B$ smaller. Yet the best $B$ is 1.4435, and that is *larger* than 1.4. Do your feet lie? Look at the left map of @fig:var-valley-maps.

::: figure fig:var-valley-maps {fig=f1-06-valley-maps width=1}
The same sums of squares on two maps, with lines of equal sum. The walker changes one number until it is flat, and then the other one. Left: with the constant $A$, the height of the line at $x = 0$. Right: with the height $C$ at the mean of the $x$. Data: [@kerr2019, Table 1], rounded.
:::

They do not. The slope with $B$ tells you what to do with $B$ *while $A$ is held*. But the valley is long, narrow, and lies aslant. A walker who changes only one number at a time comes down fast to the bed of the valley and then creeps along it with tiny steps. The walker on the left map started at $A = 38$ s and $B = 1.4$. After seven rounds his sum of squares is still 127 s² above the best one.

This is not only about lines. In @fig:var-one-at-a-time a chemist holds the time at one hour and finds that 65 °C is best. Then she holds 65 °C and finds that two hours are best. She has tested both, so she stops. But 65 °C was the best temperature *for one hour*. For two hours it is 57.5 °C, and the top lies farther on. She has to go round again, or change both together.

::: figure fig:var-one-at-a-time {fig=f1-06-one-at-a-time width=0.8}
Lines of equal yield, in percent, in a model with made-up numbers. One round of tests ends beside the top.
:::

The cure for the line is a better pair of inputs. Give the height $C$ of the line at the mean of the $x$, 91.8 mg, in place of the height at $x = 0$. F3 does this too. Then
$$ \left(\frac{\partial Q}{\partial C}\right)_B = 10\,(C - \qty{125.2}{}), \qquad \left(\frac{\partial Q}{\partial B}\right)_C = \qty{19725.6}{}\,(B - \qty{1.4435}{}). $$

In the first there is no $B$, and in the second there is no $C$. Each foot now tells you its own number, and two steps are enough. @fig:var-bowl shows the field over $C$ and $B$.

::: figure fig:var-bowl {fig=f1-06-bowl width=0.72 interactive=walk-the-bowl}
The sum of squares over all lines near the best one. The two cuts go through the line with $C = \qty{125.2}{s}$ and $B = \qty{1.4435}{s/mg}$. There the sum is 223 s², and nowhere is it less.
:::

## Bowl or pass? {#sec:var-pass}

The third place in @fig:var-flat-points is a pass, as in the mountains. Along the road it is the highest point, and from one hillside to the other it is the lowest. Your feet feel two zeros and cannot tell it from the bottom of a bowl. How do you know where you are?

Look at how the slopes change, the curvatures of Chapter 4. Near a flat point, take $h$ and $k$ for the two small steps. A smooth surface looks there like
$$ f = f_0 + \tfrac{1}{2}\left(a h^2 + 2b\,hk + c k^2\right). $$ {#eq:var-near-flat}
The numbers $a$ and $c$ are the curvatures of the two cuts. The number $b$ is the mixed one of @thm:var-schwarz. It says how much the slope ahead changes when you step aside.

::: theorem thm:var-bowl-or-pass (Bowl or pass) {lean="none: the proof completes a square, which needs no help"}
Let $a > 0$ in @eq:var-near-flat. If $ac > b^2$, the flat point is the bottom of a bowl. If $ac < b^2$, it is a pass.
:::

::: proof
Complete the square with $h$:
$$ a h^2 + 2b\,hk + c k^2 = a\left(h + \frac{b}{a}k\right)^2 + \frac{ac - b^2}{a}\,k^2. $$
If $ac > b^2$, both parts are positive or zero, and they are zero together only for $h = k = 0$. So every step goes up. If $ac < b^2$, the step $k = 0$ goes up, but on the way $h = -bk/a$ the first part is zero and the second is negative. This way goes down.
:::

If $a < 0$, turn the surface upside down. Then $ac > b^2$ gives the top of a hill, and $ac < b^2$ is a pass again. If $ac = b^2$, these three numbers do not decide, and you have to look at the surface itself.

For the sum of squares over $A$ and $B$, step 1 gives $a = 2N = 10$. The others are $c = 2 \times 51{,}999 = 103{,}998$ and $b = 2 \times 459 = 918$. So $ac = 1.040 \times 10^6$ and $b^2 = 0.843 \times 10^6$. It is a bowl, but $b^2$ is not much smaller, and this is the narrow valley. With $C$ in place of $A$ the mixed number is zero.

There is a trap in it. You may think that it is enough if both cuts bend up. Take $f = x^2 + y^2 - 3xy$. With $y = 0$ it is $x^2$, and with $x = 0$ it is $y^2$, two good valleys. But go along the diagonal, $x = y$, and $f = -x^2$. You fall. Here $a = c = 2$ and $b = -3$, so $ac = 4$ is less than $b^2 = 9$ (@fig:var-trap).

::: figure fig:var-trap {fig=f1-06-trap width=1}
The surface $f = x^2 + y^2 - 3xy$. Left: its map, with lines of equal height. Right: the height along the green ways and along the red-brown one.
:::

Chemistry has its own field in the fog. Move the atoms a little, and their energy changes. A molecule sits in a hollow. A reaction is a way from one hollow into another, and of all ways the lowest one goes over a pass, as in @fig:var-saddle. The top of the hill in Chapter 7 of P2 is the height of this pass. Chemists who compute reactions look for exactly such a point: all slopes zero, down along one way and up along all the others.

::: figure fig:var-saddle {fig=f1-06-saddle width=0.75}
Two hollows and a pass, on a model surface without a scale. Along the green way the pass is the highest point. Along the violet cut it is the lowest.
:::

::: check chk:the-lowest-point
1. Find the point where both slopes of $f = x^2 + y^2 - 4x + 2y$ are zero. Is it a bowl or a pass?
2. The same question for $f = xy$. Which way goes down?
3. In the first condition of @eq:var-normal, what do you get for the line if you know that $B = 0$? What does it mean?
4. A colleague has the best yield at 60 °C when he waits 2 h, and at 60 °C no other time is better than 2 h. Has he found the best yield?
5. The lowest pressure in your table of the gas in @sec:a-surface-and-its-cuts stands in a corner. Are both slopes zero there? Does this break @thm:var-flat-point?
:::
