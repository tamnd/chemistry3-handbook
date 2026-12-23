---
title: Solutions
---

## Check yourself

::: answer chk:what-may-swing
1. B and C. The fuel in A climbs back again and again to nearly its old height, and nothing pays for that. The Gibbs energy in D rises, and this is forbidden in a closed vessel. The hidden substance in B may swing, and the product in C goes up in steps, never down.
2. The colour comes back, and the mixture does not. It has less fuel and more waste than a round ago. The start never returns.
3. A constant gap. The tank gets fresh fuel, so no round has less than the one before.
:::

::: answer chk:a-product-that-helps-itself
1. In flask 1. The pinch moves the steep part to an earlier time. In flask 2 it moves the curve up by the pinch and changes nothing else.
2. A ten-thousandth, $b_0/a_0 = 10^{-4}$. The wait goes with the logarithm, so twice the wait needs the square of the ratio.
3. The formula says "never": $b$ stays zero, and the wait is infinite. In a real flask something else makes a first trace, a slow reaction without help or an impurity. This is why such mixtures start at times that nobody can repeat well.
:::

::: answer chk:two-equations-of-lotka
1. X, at the mark P. The peak of Y comes a part of a round later, at Q. There X falls through the value 1, and it falls fast.
2. It is 1. At P and R the amount of X turns, so $\mathrm{d}x/\mathrm{d}t = x(1-y)$ is zero.
3. Nothing happens, for ever. After a small push the state goes round on a small loop, with a period near 6.28, and it never comes back to rest.
:::

::: answer chk:a-loop-that-all-ways-reach
1. Mixture 2. There the two records have the same height and the same distance after a short time. In mixture 1 each start keeps its own height.
2. It must fall from 60 to about 1. That takes $\ln 60 = 4.1$ units.
3. The period becomes shorter, and nearly by half, because the slow part takes most of it. The jumps stay as they are.
:::

::: answer chk:in-a-dish-and-in-history
1. A with 3: without the dust, the bubbles and the wall the swing stays. B with 1: the fuel only falls. C with 2: two instruments of different kinds do not play the same trick.
2. Behind each wave the liquid is braked for a while. Where two waves meet, each finds braked liquid in front of it, and nothing is left to start.
3. No. Shaking mixes the pattern away and not the fuel. After a while new spots come.
:::

## Problems

::: answer exr:osc-s-or-not
Reaction 1 is autocatalytic, and reaction 2 is of the first order. Only in reaction 1 does the product help itself.
:::

::: solution exr:osc-s-or-not
Call the part $p$. For an autocatalytic step $\ln(p/(1-p))$ is a straight line, and for the first order $\ln(1-p)$ is.

| Time, min | 2 | 4 | 6 | 8 | 10 | 12 |
| --- | --- | --- | --- | --- | --- | --- |
| Reaction 1, $\ln(p/(1-p))$ | −2.72 | −1.51 | −0.31 | 0.89 | 2.09 | 3.29 |
| Reaction 2, $\ln(1-p)$ | −0.30 | −0.60 | −0.90 | −1.20 | −1.50 | −1.80 |

Both rows go in even steps. The slopes are 0.60 per minute, which is $kc_0$, and −0.15 per minute, which is $-k$. Going back to the time zero, reaction 1 starts with −3.9, so with 2 percent of product. If you had only the first two points of reaction 1, you could not decide. The S needs its whole length.
:::

::: answer exr:osc-period-of-a-record
5.99 s; the shortest round takes 5.8 s, the longest 6.4 s; about 100 rounds in ten minutes.
:::

::: solution exr:osc-period-of-a-record
Ten crossings have nine rounds between them: $(655.0-601.1)/9 = 53.9/9 = 5.99$ s. The differences are 5.8, 6.1, 5.9, 5.9, 6.0, 5.9, 6.0, 5.9 and 6.4 s. In 600 s there is room for $600/5.99 = 100$ rounds, if the pace stays. It does not hold fully: the run drifts by about a fifth in a quarter of an hour.
:::

::: answer exr:osc-which-is-dead
B is dead, A has a limit cycle, and C is a loop of Lotka, which you find only on paper.
:::

::: solution exr:osc-which-is-dead
Three drawings with the same first part. A has one or two odd waves after the push and then the old ones, only shifted in time. B is a flat line. C has higher waves to the end. Be careful with "dead": at one $f$ near the lower edge the model of @sec:osc-oregonator can rest or swing, and the push decides. So push B once more, and harder, before you bury it.
:::

::: answer exr:osc-how-many-rounds
A day or two.
:::

::: solution exr:osc-how-many-rounds
Take 40 s for "dozens of seconds" and 3000 for "several thousand". Then $3000 \times 40\ \text{s} = 1.2\times10^5$ s, and a day has $0.86\times10^5$ s. That is 1.4 days. With 20 s and 2000 rounds it is half a day, and with 60 s and 5000 rounds three and a half days. A camera is the better watchman.
:::

::: answer exr:osc-rate-at-the-top
$r_\text{max} = kc_0^2/4$. With both amounts doubled the largest rate is four times as large, and the steepest moment comes in half the time.
:::

::: solution exr:osc-rate-at-the-top
$ab = (\tfrac12c_0+d)(\tfrac12c_0-d) = \tfrac14c_0^2 - d^2$. A square is never negative, so the product is largest for $d = 0$, that is $a = b$. The rate is then $kc_0^2/4$. Doubling both amounts doubles $c_0$ and leaves the ratio $a_0/b_0$. So the largest rate grows by $2^2 = 4$, and $t_\mathrm{s} = \ln(a_0/b_0)/(kc_0)$ becomes half.
:::

::: answer exr:osc-round-by-hand
After between 12 and 13 steps, so about 6.2 units: within three percent of the true value.
:::

::: solution exr:osc-round-by-hand
The points are (1.50, 1.25), (1.31, 1.44), (1.02, 1.45), (0.79, 1.30), (0.67, 1.09), (0.64, 0.89), (0.68, 0.75), (0.77, 0.66), (0.90, 0.63), (1.07, 0.65), (1.26, 0.73), (1.43, 0.89) and (1.51, 1.12). The start had $y = 1$ on the way up. In step 12 $y$ is 0.89 and in step 13 it is 1.12, so it passes 1 about half way: 12.5 steps, or 6.2 units. The computer has 6.38, and we are within 3 percent. The lowest $x$ is 0.64, and the computer finds 0.63.
:::

::: answer exr:osc-small-period
63 s.
:::

::: solution exr:osc-small-period
Write $[\ce{X}] = X_0(1+u)$ and $[\ce{Y}] = Y_0(1+v)$ with $X_0 = k_3/k_2$ and $Y_0 = k_1a/k_2$. The first line of @eq:osc-lotka becomes $\mathrm{d}u/\mathrm{d}t = k_1a\,(1+u) - k_1a\,(1+u)(1+v) = -k_1a\,v$, when $uv$ is left out. The second becomes $\mathrm{d}v/\mathrm{d}t = k_3u$. Take the derivative of the first: $\mathrm{d}^2u/\mathrm{d}t^2 = -k_1a\,k_3\,u$. This is a swing with $\omega = \sqrt{k_1a\,k_3}$ and the period $2\pi/\omega$.

The constant $k_2$ sets how large the amounts at rest are. In parts of these amounts it drops out. With the numbers, $\sqrt{0.20\times0.050} = 0.10$ per second, and the period is 63 s.
:::

::: answer exr:osc-two-loops
Record 1 is loop Q with a period of 8.1, and record 2 is loop P with 6.4.
:::

::: solution exr:osc-two-loops
The highest $x$ of loop Q is 4, and record 1 has peaks at 4. Loop P goes from 0.63 to 1.5, as record 2 does. For the period measure over several rounds: record 1 has peaks at 0 and at 16.1, so 8.05 for one round. Record 2 has them at 0 and 19.1, so 6.4.

The record of $y$ for loop Q has peaks of the same height, 4, because the equations are alike for $x$ and $y$. Each stands a little after the peak of $x$, where $x$ falls through 1. Between the peaks $y$ is close to zero for a long time, and $x$ starts to rise there.
:::

::: answer exr:osc-sixth-run
From 4.6 to 6.8 s. The value 5.0 s says nothing about the drop.
:::

::: solution exr:osc-sixth-run
The mean is 5.66 s and the standard deviation 0.36 s, with four degrees of freedom. A single new run scatters by itself, and the mean of five is uncertain too, so the half width is $2.776\times0.362\times\sqrt{1+1/5} = 1.1$ s. The range is 4.6 to 6.8 s, and 5.0 s lies in it. It is 1.8 standard deviations from the mean, and that happens.

Next: several cells with and several without the drop, on the same day, in an order that a coin decides, with the same amount of plain liquid added to those without. The rounds in one run are many, but they are one run. A thousand rounds of one cell do not replace a second cell.
:::

::: answer exr:osc-wave-against-spreading
0.35 mm in one minute and 1.1 mm in ten. For 5 cm it needs about two weeks.
:::

::: solution exr:osc-wave-against-spreading
$\sqrt{2\times10^{-9}\times60} = 3.5\times10^{-4}$ m, and for 600 s it is $1.1\times10^{-3}$ m. For the 5 cm turn it round: $t = L^2/(2D) = 0.0025/(2\times10^{-9}) = 1.25\times10^6$ s, or 14 days. The wave does the same way in ten minutes.

Spreading gets slower with the distance, because the slope gets flatter. The wave has to spread only over a thin front. There the helper makes itself new, and the next thin front starts at full strength.
:::

::: answer exr:osc-fed-tank
$b = a_0 - \varphi/k$. For $\varphi > ka_0$ all B is washed out.
:::

::: solution exr:osc-fed-tank
B is made by the reaction and carried off by the flow: $\mathrm{d}b/\mathrm{d}t = k\,a\,b - \varphi\,b = b\,(ka-\varphi)$. It is zero when $b = 0$ or when $a = \varphi/k$. In the second case $b = a_0 - \varphi/k$. This is positive only for $\varphi < ka_0$. With a faster flow the B in the tank is carried off faster than it can make itself, and only the empty answer is left.

In a river a tiny plant that doubles in a day stays only where the water needs longer than about a day and a half to pass, because $1/\ln 2 = 1.4$. The kitchen has the same thing: a culture for bread lives if you take out no more than it can grow again.
:::

::: answer exr:osc-how-far-from-rest
9.2 $RT$, or 23 kJ/mol. Between the peak and the low there are 0.74 $RT$, or 1.8 kJ/mol.
:::

::: solution exr:osc-how-far-from-rest
$\Delta\mu = RT\ln(0.01/1.0\times10^{-6}) = RT\ln 10^4 = 9.2\,RT$. With $RT$ = 2.48 kJ/mol this is 22.8 kJ/mol. The wave itself has $\ln(0.021/0.010) = 0.74$, so 1.8 kJ/mol. The swing is a small ripple, high above the ground.
:::

::: answer exr:osc-letter-of-an-editor
There is no single right letter. It should name the doubts, dust or bubbles, the instrument and the second law, and ask for a test of each.
:::

::: solution exr:osc-letter-of-an-editor
One that would do: "Your observation is new to us, and we would like to print it. A reader will think of three things. Does the swing stay when the liquid is filtered and the vessel is changed? Do you see it with a second method, for example an electrode? Does the amount of the starting substance only fall? If you can answer these, no explanation is needed now. Say plainly that you have none. And please describe your work so that another person can repeat it." The point is the sentence in the middle: a true fact may be printed without its reason.
:::

::: hint exr:osc-mean-over-a-loop
Divide the second equation by $y$. The left side is then the derivative of a logarithm. What is its change over a full round?
:::

::: answer exr:osc-mean-over-a-loop
The mean of $x$ is 1, so the mean amount of X is $k_3/k_2$ and does not change. The mean amount of Y grows by ten percent.
:::

::: solution exr:osc-mean-over-a-loop
$\frac{1}{y}\frac{\mathrm{d}y}{\mathrm{d}t} = \frac{\mathrm{d}\ln y}{\mathrm{d}t} = x - 1$. Integrate over one period $T$. After a full round $y$ has its old value, so the left side gives zero: $\int_0^T (x-1)\,\mathrm{d}t = 0$, and the mean of $x$ is 1. The first equation gives the same for $y$.

With the constants the means are the amounts at rest, $k_3/k_2$ for X and $k_1a/k_2$ for Y. More grass for the rabbits gives more *foxes* and not more rabbits. That surprises most people. The rabbits do grow faster, but the foxes eat what is added.
:::

::: hint exr:osc-one-cannot-swing
A swing must pass one and the same value of $x$ on the way up and on the way down.
:::

::: answer exr:osc-one-cannot-swing
At one value of $x$ the rate $F(x)$ has one sign, so $x$ passes it always in the same direction.
:::

::: solution exr:osc-one-cannot-swing
Suppose $x$ goes up and later comes down. Then there is a value $x_1$ that it passes on the way up, with $F(x_1) \ge 0$, and again on the way down, with $F(x_1) \le 0$. Both are possible only for $F(x_1) = 0$. This must hold for each value between the low and the high. But where $F$ is zero, $x$ does not move, so it never passed. That is a contradiction, and $x$ only rises, only falls or stays.

With two hidden substances the rate of $x$ is $F(x, y)$. At the same $x$ the value of $y$ may be different on the way up and on the way down, so the sign may differ. With a delay the rate depends on the $x$ of some time ago, and again the same $x$ can have two rates. So a swing needs a second number that remembers.
:::

::: hint exr:osc-edges-of-f
At rest $z = x$. For $f < 1$ the rest has $x \approx 1-f$, much larger than $q$. For $f > 1$ it is as small as $q$: put $x = q\,s$ and find $s$.
:::

::: answer exr:osc-edges-of-f
For $\varepsilon$ = 0.04 the edges are 0.52 and 2.35. For a tiny $\varepsilon$ they are $\tfrac12$ and $1+\sqrt2$.
:::

::: solution exr:osc-edges-of-f
*The derivative.* $\frac{\partial}{\partial x}\frac{x-q}{x+q} = \frac{2q}{(x+q)^2}$. So the bracket gives $1 - 2x - f z\,\frac{2q}{(x+q)^2}$, with $z = x$ at rest.

*Lower edge.* With $x \gg q$ the rest obeys $x(1-x) = fx$, so $x = 1-f$. The last term is tiny. What stays is $1 - 2(1-f) = 2f-1$, and the condition is $2f - 1 > \varepsilon$. For 0.04 this is $f > 0.52$.

*Upper edge.* Put $x = qs$. Then $x(1-x) \approx x$, and the rest obeys $1 = f\,\frac{s-1}{s+1}$, so $s = \frac{f+1}{f-1}$ and $s+1 = \frac{2f}{f-1}$. The last term is $\frac{2fs}{(s+1)^2} = \frac{2f(f+1)(f-1)}{4f^2} = \frac{f^2-1}{2f}$, and $2x$ is tiny. The condition is $1 - \frac{f^2-1}{2f} > \varepsilon$. For 0.04 it gives $f^2 - 1.92f - 1 < 0$, so $f < 0.96 + \sqrt{0.96^2+1} = 2.35$.

*Compare.* The exact edges for our $q$ are 0.523 and 2.338, within one percent. For $\varepsilon \to 0$ the lower one goes to $\tfrac12$, and the upper one solves $f^2 - 2f - 1 = 0$, so $f = 1+\sqrt2 = 2.41$.
:::

::: hint exr:osc-what-next
Make a table with three rows for the ideas and a column for each thing that you can measure: the temperature, the amount of fuel, a second electrode. Fill in what each idea predicts.
:::

::: answer exr:osc-what-next
A fresh second electrode rules one idea in or out at once. The temperature decides on the second. For the fuel you must follow its amount.
:::

::: solution exr:osc-what-next
| Idea | Thermometer | Fresh electrode beside the old one | Fuel |
| --- | --- | --- | --- |
| The fuel runs out | steady | same peaks as the old one | low |
| The cell cools down | falls | same peaks as the old one | still high |
| The electrode gets dirty | steady | higher peaks than the old one | still high |

A dirty electrode can make the peaks lower, but it cannot make the rounds longer, because the liquid does not know what the electrode does. So the third idea can explain only one half of what you see, and you may already doubt it. If you may choose only one thing, take the temperature: it is cheap, it does not disturb the cell, and it splits the two ideas that are left. If it is steady, the cooling is out, and the fuel is not yet shown to be guilty. "Consistent with" is the word for the report.
:::
