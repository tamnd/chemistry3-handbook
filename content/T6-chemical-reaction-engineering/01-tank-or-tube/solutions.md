---
title: Answers
---

## The questions of the sections

::: answer chk:three-vessels
1. A, the bucket, is a tank for water. B, the yogurt, is a batch. C, the buns, is a tube. D, the party, is a tank for people. E, the queue, is a tube. F, the washing machine, is a batch.
2. Both have the same chance. The stirrer does not know who came in first.
3. No. A molecule that is mixed forward gets out early, and one that is mixed back gets out late. The mean stays, and the times spread. Chapter 8 is about this.
:::

::: answer chk:the-balance-of-a
1. It is highest at P, in the feed pipe. At Q, R, S and T it is the same, and this is the lowest value.
2. The conversion stays, because $c_0$ is not in @eq:tnk-tank-first. Twice as many moles react.
3. It gives $0.9/0.1 = 9$ chances. For 95 percent it needs $0.95/0.05 = 19$, more than twice as many.
:::

::: answer chk:slices-of-a-tube
1. 60 L, because 30 minutes at 2 L/min bring 60 L.
2. In the first half chance 39 react, from 100 down to 61. Between one chance and two only 23 do, from 37 down to 14.
3. $k\tau$ becomes half as large, and the conversion gets lower. Still more product is made in an hour. With $k\tau = 2$ at first, one litre of feed gives 0.632 in place of 0.865, but there are twice as many litres: 1.26 against 0.865.
:::

::: answer chk:two-areas
1. For Q they are equal. For R the tank is smaller, because the curve lies above the rectangle.
2. The rectangle is 0.5 wide and 2 high, so it is one chance.
3. Nearly. For 99 percent it needs 99 chances and for 99.9 percent 999, so 10.1 times as many. Ten times the volume gives 990 chances and 99.90 percent.
:::

::: answer chk:when-the-tank-wins
1. The bottom of the valley is lower and further to the left, at 3.6 and 0.44. The block gets narrower and lower, and its area falls from 1.96 to 1.60.
2. The tube does nothing, for ever, because without B the rate is zero in each slice. The tank keeps its own B, and it can go on for as long as it makes B faster than the stream carries it out.
3. Up to about 50 percent. From 50 to 84 percent one tank still beats one tube, but a tank with a tube behind it beats both.
:::

::: answer chk:more-molecules-less-time
1. 0.2. Of a hundred molecules 20 are A, and they become 40. The volume grows from 100 to 120.
2. The volume flow is half as large, and the space time is twice as long. This is one reason why plants press their gases together.
3. The row with the ten products. 100 kg in a year is a few batches, and the works makes something else in between.
:::

## First steps

::: answer exr:tnk-one-and-four
*(a)* 0.50 and 0.632. *(b)* 0.80 and 0.982. *(c)* 0.040 and 0.0037 mol/L. *(d)* By a factor of 11.
:::

::: solution exr:tnk-one-and-four
*(a)* and *(b)* @eq:tnk-tank-first gives $1/2$ and $4/5$. @eq:tnk-tube-first gives $1-\mathrm{e}^{-1} = 0.632$ and $1-\mathrm{e}^{-4} = 0.982$.

*(c)* What is left is one fifth of 0.20 mol/L in the tank, 0.040. In the tube it is $0.0183\times0.20 = \qty{0.0037}{mol/L}$.

*(d)* $0.200/0.0183 = 11$.

*Look back.* 80 and 98 percent look like neighbours. What is left over does not.
:::

::: answer exr:tnk-batch-for-a-tube
*(a)* 36 L. *(b)* No. For first order it needs 70 L. *(c)* Temperature, light, and what else is in the water. *(d)* The time becomes 48 minutes, and much less dye is left.
:::

::: solution exr:tnk-batch-for-a-tube
*(a)* 12 minutes at 3 L/min bring 36 L.

*(b)* The 12 minutes belong to a mixture that begins rich and gets thin. A tank is thin all the time. For first order $kt = \ln(1/0.3) = 1.20$, so $k = \qty{0.100}{min^{-1}}$. A tank needs $0.7/0.3 = 2.33$ chances. This takes 23 minutes and 70 L.

*(c)* The temperature, the light at each place, and what else is in the water. For an order other than one also the concentration of the dye in the feed.

*(d)* The volume is four times as large, so each slice stays for 48 minutes. For first order $0.3^4 = 0.008$ of the dye is left. But light gets less far into a wide tube, so *(c)* is broken, and the true number is larger.

*Look back.* A time from a flask is worth something only together with the list of *(c)*.
:::

::: answer exr:tnk-units
*(a)* mol/(L min), 1/min and L/(mol min). *(b)* See the solution. *(c)* Nothing is wrong, but the concentration of the feed is missing.
:::

::: solution exr:tnk-units
*(a)* The rate is always in mol/(L min). Divide by nothing, by mol/L or by (mol/L)$^2$.

*(b)* $r_0 = kc_0^{\,n}$, so $\mathrm{Da} = \tau kc_0^{\,n}/c_0 = kc_0^{\,n-1}\tau$. The unit of $k$ is (mol/L)$^{1-n}$/min. The factor $c_0^{\,n-1}$ takes the first part away, and $\tau$ the minutes.

*(c)* For second order $k\tau$ has the unit L/mol, so the line is fine. With 1 mol/L in the feed $\mathrm{Da} = 3$. With 0.01 mol/L it is only 0.03, and hardly anything reacts.

*Look back.* A number with a unit is a question that waits for one more number.
:::

::: answer exr:tnk-read-the-chances
*Curve:* 1.5 and 0.9, and the gap is widest near 2.5. *Symbols:* 1.50 and 0.916. *Particles:* five filled circles for the tank and four for the tube.
:::

::: solution exr:tnk-read-the-chances
*Curve.* At 2.5 chances the tube has 92 percent and the tank 71. The gap is 20 points.

*Symbols.* $0.6/0.4 = 1.50$ and $\ln(1/0.4) = 0.916$. The gap is $\frac{1}{1+k\tau} - \mathrm{e}^{-k\tau}$. Its slope is zero where $\mathrm{e}^{-k\tau} = 1/(1+k\tau)^2$. At 2.5 both sides are 0.082.

*Particles.* The tank leaves 5.0 of ten, and the tube 3.7. You cannot draw 0.7 of a circle, so draw four, or draw a hundred circles.

*Look back.* With few chances and with many, the two vessels are close to each other. They differ most in the middle.
:::

## Two ideas at once

::: answer exr:tnk-second-order-at-eighty
*(a)* 200 L and 40 L. *(b)* 100 L and 20 L, and 1.28 mol in a minute in place of 0.64. *(c)* To 61 percent.
:::

::: solution exr:tnk-second-order-at-eighty
*(a)* $kc_0 = 0.50\times0.40 = \qty{0.20}{min^{-1}}$. From @ex:tnk-second-order the tank needs $0.8/0.2^2 = 20$ and the tube $0.8/0.2 = 4$. So $\tau$ is 100 and 20 minutes, and at 2.0 L/min this is 200 and 40 L.

*(b)* $kc_0$ is twice as large, so both volumes are halved. The feed brings $2.0\times0.80 = 1.60$ mol in a minute, and 80 percent of it are 1.28 mol.

*(c)* Now $\mathrm{Da} = 4$ in a tank, so $X/(1-X)^2 = 4$. This is $4X^2 - 9X + 4 = 0$, and the root below 1 is $(9-\sqrt{17})/8 = 0.61$.

*Look back.* At first order the feed did not matter at all. Here it is the cheapest way to a smaller vessel.
:::

::: answer exr:tnk-three-curves
*(a)* P is the order one half, Q one, R two. *(b)* 0.95, 1.5 and 3.75. *(c)* 0.74, 0.92 and 1.5. *(d)* For P. *(e)* At $\tau = 2c_0/r_0$. The tank never does.
:::

::: solution exr:tnk-three-curves
*(a)* In units of the start the curve is $(1-X)^{-n}$. At 50 percent this is 1.4, 2 and 4 for the three orders. One look at 50 percent is enough.

*(b)* At 60 percent the curves stand at 1.58, 2.5 and 6.25. Each one times 0.6 gives the rectangle.

*(c)* $2(1-\sqrt{0.4}) = 0.74$, then $\ln 2.5 = 0.92$, then $0.6/0.4 = 1.5$. The tank is 1.3, 1.6 and 2.5 times as large as the tube.

*(d)* A reaction of low order hardly feels that the mixture gets thin. What the tank wastes is richness, and P does not live from it.

*(e)* For $X = 1$ the area of the tube is 2. For the tank it is $X/\sqrt{1-X}$, and this grows without limit when $X$ comes near to 1.

*Look back.* The area under a curve can be finite although the curve goes up without limit. The rectangle cannot.
:::

::: answer exr:tnk-five-slices
*Symbols:* $\bigl(-1+\sqrt{1+1.6s}\bigr)/0.8$. *Curve:* the ends are 0.277 and 0.378, and the true one is 0.333. *Particles:* 40, 54, 63, 68 and 72. *(d)* The gap between the two ends is 0.10, nearly a third of the answer.
:::

::: solution exr:tnk-five-slices
*Symbols.* With the rate at the end, $s' = s - 0.4s'^2$, so $0.4s'^2 + s' - s = 0$.

*Curve.*

| slice | 0 | 1 | 2 | 3 | 4 | 5 |
| :-- | --: | --: | --: | --: | --: | --: |
| rate of the start | 1 | 0.600 | 0.456 | 0.373 | 0.317 | 0.277 |
| rate of the end | 1 | 0.766 | 0.615 | 0.510 | 0.435 | 0.378 |
| true | 1 | 0.714 | 0.556 | 0.455 | 0.385 | 0.333 |

*Particles.* The single slices change 40, 14, 8, 6 and 4 molecules. With first order the same slices would change 40, 24, 14, 9 and 5. Here a molecule must find a partner, and the partners get fewer too.

*(d)* The mean of the two ends is 0.327, close to the truth, because the two faults have opposite signs.

*Look back.* You do not need the true curve to know how good you are. The gap tells you.
:::

::: answer exr:tnk-washing-up
*(a)* 3.3 h. *(b)* 1.43 times. *(c)* It needs 2.7 times less. *(d)* 1.02 times: a slow reaction does not feel the washing. *(e)* At 68 percent.
:::

::: solution exr:tnk-washing-up
*(a)* $t = \ln 10/k = 2.30$ h, and one hour more is 3.30 h.

*(b)* In 3.30 h the batch does the work of 2.30 h. So it must be $3.30/2.30 = 1.43$ times as large as the tube.

*(c)* The stirred tank needs 9 chances, so 9.0 h. The batch with its washing needs 3.30 h. $9.0/3.30 = 2.7$.

*(d)* Now $t = 46.1$ h, and $47.1/46.1 = 1.02$. A rule: *a batch is good for slow reactions, because the time of the washing is then small beside the time of the reaction.*

*(e)* We need $X/(1-X) = \ln\bigl(1/(1-X)\bigr) + 1$. Try 0.68: 2.13 and 2.14. Below it the tank is smaller, above it the batch.

*Look back.* Nothing in this problem is chemistry, and it still decides which vessel is bought.
:::

::: answer exr:tnk-lake-that-clears
*(a)* 186 and 63 km³. *(b)* 64 and 99.2 percent. *(c)* 0.6 percent. *(d)* In Lake Erie. *(e)* See the solution.
:::

::: solution exr:tnk-lake-that-clears
*(a)* $484/2.6 = 186$ and $12{,}100/191 = 63$ km³ in a year. The larger lake has the smaller stream.

*(b)* $k = \ln 2 = \qty{0.693}{a^{-1}}$. For Lake Erie $k\tau = 1.80$ and $X = 1.80/2.80 = 0.64$. For Lake Superior $k\tau = 132$ and $X = 0.992$.

*(c)* $k\tau = 0.693\times3/365 = 0.0057$. A tube and a tank both give 0.57 percent.

*(d)* As a tube Lake Erie would reach 84 percent. In the river there are too few chances, and both curves of @fig:tnk-tank-and-tube still run together. In Lake Superior nearly all of the dye is gone in either case. If you ask what is *left*, Lake Superior has 0.8 percent as a tank and nothing as a tube.

*(e)* The lake is not mixed. In summer the warm water swims on the cold, and one end of the lake does not know the other. And $k$ is not one number: it is cold and dark for half of the year, and deep water is dark all the time.

*Look back.* An ideal tank with a wrong $k$ and an ideal tank with bad mixing are two different faults. Nobody can tell them apart from one number at the outlet.
:::

::: answer exr:tnk-stir-harder
*(a)* (1) wrong, (2) wrong, (3) right, (4) half right, (5) right as advice. *(b)* For one that is badly mixed. *(c)* 96 percent.
:::

::: solution exr:tnk-stir-harder
*(a)* (1) is wrong. A tank that is perfectly mixed stops at 80 percent, too, if it gives 4 chances. There is no lazy corner in it, and some molecules leave early. (2) is wrong for this tank, because the stirrer is not in $k\tau$. (3) is right. (4) is half right. A tank of twice the size has 8 chances and reaches 89 percent. For 90 it needs 9 chances, 2.25 times the size. (5) is right, and it is the best sentence of the page.

*(b)* If the tank has a dead corner (@sec:tim-dead-corner), a part of the volume does not take part. A better stirrer gives this volume back.

*(c)* Each tank lets one fifth pass. $1 - 0.2\times0.2 = 0.96$.

*Look back.* Twice the volume in one piece gives 89 percent, and in two pieces 96. Chapter 3 goes on from here.
:::

## An evening each

::: hint exr:tnk-order-zero
The rate does not depend on $X$. What is the area under a level line?
:::

::: answer exr:tnk-order-zero
*Symbols:* $\tau = c_0X/k$ for both. *Curve:* a level line. At $X = 1$ it goes straight up. *Particles:* all ten places are busy in any case. *(d)* In the tube nothing happens in the second half. In the tank there is no A, and it works at half the rate. *(e)* Places stay empty, and the tank feels it first.
:::

::: solution exr:tnk-order-zero
*Symbols.* In the tank $\tau = c_0X/r = c_0X/k$. In the tube $\tau = c_0\int_0^X\mathrm{d}X/k = c_0X/k$. The number that counts is $\mathrm{Da} = k\tau/c_0$, and $X = \mathrm{Da}$ up to 1.

*Curve.* The rectangle and the area under a level line are the same thing. At $X = 1$ the A is gone, the rate falls to zero, and $c_0/r$ jumps up without limit.

*Particles.* Each place takes the next molecule as soon as it is free. It does not feel whether a thousand wait or five hundred. So mixing does not hurt.

*(d)* The A in the tube is used up in the middle. Behind this point clean water runs through a sleeping tube. In the tank there is no A at all, and whatever comes in is used at once. All A of the feed react, so the tank does on average half of what it could do.

*(e)* With 5 A for 10 places at least half of the places wait, and now the rate follows the number of A. The whole tank sits in the thin mixture of the outlet, so the whole tank gets slow. In the tube this happens only in the last slices.

*Look back.* "Order zero" is a promise with an end. At the end the tube is better again.
:::

::: hint exr:tnk-best-cut
The product of two numbers with a fixed sum is largest when they are equal.
:::

::: answer exr:tnk-best-cut
*(b)* At $X = \frac{1-2b}{2(1-b)}$. *(c)* 0.495 and 0.444. *(d)* From $b = 0.5$ on. *(e)* 3.91 against 4.51, so 13 percent. With $b = 0.01$ it is 39 percent.
:::

::: solution exr:tnk-best-cut
*(a)* $c_0 = (1-b)C$ and $c_\mathrm{A} = (1-b)(1-X)C$. What A loses, B wins, so $c_\mathrm{B} = C - c_\mathrm{A} = \bigl(b + (1-b)X\bigr)C$. Put both into $c_0/r$, and $(1-b)$ cancels.

*(b)* The bottom of $1/r$ is the top of $c_\mathrm{A}c_\mathrm{B}$. The sum of the two is always $C$, so the product is largest when both are $C/2$. Then $(1-b)(1-X) = 1/2$, and $X = 1 - \frac{1}{2(1-b)}$. This is the same as the formula above.

*(c)* 0.495 for $b = 0.01$, the black mark in @fig:tnk-place-the-cut. 0.444 for $b = 0.1$, the lowest point of curve 2.

*(d)* For $b = 0.5$ the bottom is at $X = 0$. The curve only rises, and one tube is best. In words: you bring the helpers with the feed, so nobody has to wait for them. A recycle can do this.

*(e)* The tank needs $0.444\times3.60 = 1.60$, the tube behind it 2.31. Together 3.91, and one tube by itself needs 4.51. For $b = 0.01$ the numbers are 4.17 and 6.80.

*Look back.* The poorer the feed is in helpers, the more the tank is worth.
:::

::: hint exr:tnk-negative-order
Write $c_0/r$ as a function of $X$ first. It is a straight line that falls.
:::

::: answer exr:tnk-negative-order
*(a)* The tank. *(b)* Above 50 percent a higher conversion needs *less* volume. *(c)* 0.3 and 0.7. *(d)* It turns at $Kc = 1$.
:::

::: solution exr:tnk-negative-order
*(a)* $c_0/r = c_0c/k = (c_0^2/k)(1-X)$. The tank needs $X$ times this. The tube needs the area under the straight line, $X - X^2/2$. The difference is $X^2/2$, so the tank is always smaller.

*(b)* $X(1-X)$ climbs to 0.25 at $X = 0.5$ and then falls. A smaller tank for a higher conversion looks like a mistake, and it is none. If A is nearly gone, the reaction is so fast that a small tank is enough to keep it so.

*(c)* $X(1-X) = 0.21$ gives 0.3 and 0.7. The same tank with the same feed can stand in two ways, and the equation does not say in which one you will find it. Chapter 5 is about such tanks. But 0.7 is outside of what was measured, so do not trust it.

*(d)* For $c \to 0$ the law gives a rate without limit, and with no A nothing can react. With $Kc \gg 1$ we have $r \approx kc/(Kc)^2 = k/(K^2c)$, the order minus one. The slope of $c/(1+Kc)^2$ is zero where $1 + Kc = 2Kc$, so $Kc = 1$. In @fig:tnk-slowed-by-itself this is at 80 percent.

*Look back.* A law from 0 to 60 percent is a law from 0 to 60 percent.
:::

::: hint exr:tnk-half-inert
For *(b)*, the feed with the inert gas has twice the volume flow for the same moles of A. And $k\tau$ has the volume flow in it.
:::

::: answer exr:tnk-half-inert
*(a)* $\varepsilon_V = 0.5$. Tube 1.07 and 3.00, tank 1.95 and 13.1. *(b)* No. *(c)* 1.60 and 4.95. *(d)* The lengths are as 3.7 to 2.3 to 1.6.
:::

::: solution exr:tnk-half-inert
*(a)* Two volumes, one of A and one inert, become three, so $\varepsilon_V = 0.5$. For 60 percent the tube needs $1.5\times0.916 - 0.3 = 1.07$ and the tank $0.6\times1.3/0.4 = 1.95$. For 90 percent they need $1.5\times2.303 - 0.45 = 3.00$ and $0.9\times1.45/0.1 = 13.1$.

*(b)* Pure A needs 3.71 chances in a tube for 90 percent, and the mixture only 3.00. But the mixture has twice the volume flow for the same moles of A. So the volume goes as 3.71 to $2\times3.00 = 6.01$. The inert gas makes the vessel larger. It must have other merits, or it costs money.

*(c)* $0.5\times2.303 + 0.45 = 1.60$ and $0.9\times0.55/0.1 = 4.95$.

*(d)* The pipe in the middle, 2.3, is what water would need. For the gas that doubles it is too short, and 79 percent come out in place of 90. For the gas that shrinks it is longer than needed, and 97 percent come out. One error is a complaint, and the other one is money.

*Look back.* Ask of each gas reaction first: do the molecules get more or fewer?
:::

::: hint exr:tnk-three-users
Ask each of them: how pure, how much, how many products, and does the rate fall or rise?
:::

::: answer exr:tnk-three-users
*(a)* A tube for the waterworks, a batch for the soap maker, a stirred tank for the farm. *(b)* 21 times. *(c)* Hardly anything. *(d)* See the solution.
:::

::: solution exr:tnk-three-users
*(a)* *Waterworks:* the curve of first order rises, and 99 percent are wanted, so a tube or a long channel. Without the curve: the stream never stops, and one product is all they make. *Soap maker:* for a falling rate a batch is as good as a tube. Without the curve: twelve soaps in one tube would mean washing the tube each day. *Farm:* the rate rises first, because the microbes make their own helpers, so the valley asks for a tank. Without the curve: mud blocks a tube, and a stirrer keeps it moving. A long, slow vessel behind the tank finishes the rest.

*(b)* 99 chances against 4.61, so 21 times.

*(c)* The slices come in with hardly any microbes, and each slice must wait for its own. The microbes of the older slices do not help it.

*(d)* Some that count. *Waterworks:* does the colour come from one substance or from many, some fast and some slow? *Soap maker:* does the soap give much heat when it is made? *Farm:* how fast do the microbes double, and how fast does the mud run through?

*Look back.* There is no list of right answers here. There is a list of good questions, and Chapter 14 makes a whole plant from them.
:::
