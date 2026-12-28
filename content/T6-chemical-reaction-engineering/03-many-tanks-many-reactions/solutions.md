---
title: Solutions
---

## Check yourself

::: answer chk:sel-row
1. The factors are $1/2.5 = 0.4$ and $1/1.5 = 0.667$. Their product is 0.267 in both orders, so both rows convert 73 percent. Two equal tanks reach 75 percent. Equal is best for first order, but the difference is small.
2. All four tanks have the same factor $f$, and $f^4 = 0.10$. After two tanks it is $f^2 = \sqrt{0.10} = 0.32$.
3. It goes down, because the rich part is now thinned by the poor one. With a reaction that makes its own helper it can go up, for the first tank was starving and now gets helper from the second one.
:::

::: answer chk:sel-loop
1. Q has no loop, P has the loop of 3, and R has the loop of 30. The start of the curve tells it at once. Without a loop it starts at 1. With $R_\mathrm{b} = 3$ it starts at 0.46, and with 30 near 0.35. The slope along the tube gets flatter with each step, because the liquid runs faster and each litre changes less in one passage.
2. Between two (0.750) and three (0.784), nearer to three.
3. Ask what is in the pipe that goes back. If it is the whole outlet, then the conversion of a normal reaction goes down. If B was taken out first, he may be right.
:::

::: answer chk:sel-side-by-side
1. A tube or a batch. Second order wants A high, and this favours B. The higher level makes the reaction faster as well, so the volume is smaller. Here both wishes point the same way.
2. At a quarter of the feed, where $k_2c = k_1$. The level itself, $k_1/k_2$, does not move. With half the feed concentration it is at one half of the feed.
3. Between 0.35 for the tube and 0.71 for one tank. A computer gives 0.42.
:::

::: answer chk:sel-in-a-row
1. Pair Q belongs to moment 1, before the top: much B is made and little is used. In pair R both bars are equal, so it is moment 2, the top. In pair P more is used than made, and this is moment 3. C is made fastest at the top of B, for its rate is $k_2c_\mathrm{B}$.
2. The tube at 0.99, and the tank at 0.91. The table in @sec:sel-tank-for-b has them.
3. The best time is halved. The best yield stays the same, because it depends only on the ratio.
:::

::: answer chk:sel-slow
1. D must be scarce, because two D make the unwanted C. A does not react with itself here, and much A only makes the wanted reaction faster.
2. Both are about halved. The level follows the feed rate, and the lost share follows the level.
3. D that has not reacted. Without the stirrer it lies in the vessel in streaks, and nearly an hour of feed is waiting there. This is why the feed must stop by itself when the stirrer stops, and why the plant does not lean on this one rule (Section 6.6).
:::

::: answer chk:sel-price
1. More work in the box that takes B out, and more flow through the tube, 2.08 mol in place of 1.29 for each mole of B.
2. Down. A cheap box makes it easy to send A back, so you stop earlier and spoil less.
3. The 0.19 mol of C that the first plant makes. It is an income now and no waste. If C pays well enough, the first plant wins.
:::

## First steps

::: solution exr:sel-three-equal
*(a)* Each tank has one chance and leaves one half: 0.50, 0.25 and 0.125.

*(b)* The row converts 0.875. One tank gives $3/4 = 0.75$, and the tube $1 - \mathrm{e}^{-3} = 0.950$.

*(c)* The row must leave 0.05, so each tank leaves $0.05^{1/3} = 0.368$. This is $1/0.368 - 1 = 1.71$ chances for each and 5.1 in all. The tube needs $\ln 20 = 3.0$.

*(d)* The fourth tank halves once more: 0.0625 is left, and $X = 0.94$. The volume has grown by a third.
:::

::: solution exr:sel-best-time-half
*(a)* $t_\mathrm{top} = \ln(0.5)/(0.10 - 0.20) = 6.9$ minutes.

*(b)* A: $\mathrm{e}^{-1.386} = 0.25$. B: $2^{0.10/(0.10 - 0.20)} = 2^{-1} = 0.50$. C: 0.25. The check: $0.20 \times 0.25 = 0.10 \times 0.50$.

*(c)* At 14 minutes A is 0.061, B is 0.372 and C is 0.568. Seven more minutes cost a quarter of the B.

*(d)* $\tau = 1/\sqrt{0.20 \times 0.10} = 7.1$ minutes. B is $1/(1 + \sqrt{0.5})^2 = 0.343$.
:::

::: solution exr:sel-same-order
*(a)* It is 0.75 in all three. At each level of A three of four molecules go to B.

*(b)* It changes nothing in the selectivity. And for the same conversion the tank needs more volume, so for the same volume he gets less B.

*(c)* Colder. The step with the larger activation energy loses more when it gets colder, and this is C. You pay with speed: both steps get slower, and the vessel must be larger.

*(d)* A catalyst that helps only one of the two steps, or another solvent.
:::

::: solution exr:sel-read-the-hill
*(a)* The top is near 15 minutes, with a share of 0.54.

*(b)* A is about 0.22 there. By @eq:sel-top $k_2/k_1 = c_\mathrm{A}/c_\mathrm{B} = 0.22/0.54 = 0.4$.

*(c)* A has fallen to one half after 7 minutes, so $k_1 = 0.693/6.9 = 0.10$ per minute, and $k_2$ is 0.04 per minute. The check: $\ln(0.4)/(0.04 - 0.10) = 15.3$ minutes.

*(d)* From about 10 to about 23 minutes. The top is flat, so the customer leaves you thirteen minutes.
:::

## A little more

::: solution exr:sel-small-or-large-first
*(a)* The two unequal rows leave $\tfrac13 \times \tfrac15 = 0.067$, whatever comes first, and convert 0.933. The equal row leaves $\tfrac14 \times \tfrac14 = 0.0625$ and converts 0.938.

*(b)* The balance of a tank is $s_\mathrm{in} - s = Ks^2$. So $Ks^2 + s - s_\mathrm{in} = 0$, and the positive root is the one given.

*(c)* Small first: 0.500, then 0.250, and $X = 0.750$. Large first: 0.390, then 0.258, and $X = 0.742$. Equal: 0.434, then 0.249, and $X = 0.751$. So two equal tanks are best here, small first comes right behind, and all three lie within one point of conversion. Take the row that costs least.

*(d)* $s = (-1 + \sqrt{25}\,)/12 = 0.333$, so $X = 0.667$. The wall was worth 8 points.
:::

::: solution exr:sel-half-way
*(a)* $B = (0.5^{0.5} - 0.5)/0.5 = 0.414$, and $S = 0.414/0.5 = 0.83$.

*(b)* Half conversion needs $k_1\tau = 1$. So $B = 1/(2 \times 1.5) = 0.333$, and $S = 0.67$.

*(c)* For the ratio 0.5 the tank loses 0.081 of B. For the ratio 0.1 the tube has 0.481 and the tank $1/(2 \times 1.1) = 0.455$, so it loses 0.027. The slower the second step, the less a spread of times can hurt.

*(d)* It goes to 1 in both. Without B nothing can spoil B, so the first molecules of B are all safe.
:::

::: solution exr:sel-loop-of-five
*(a)* $1 - X = 1/(6\,\mathrm{e}^{0.5} - 5) = 0.204$, so $X = 0.796$. The tube gives 0.950 and the tank 0.750.

*(b)* At the door it is $(1 + 5 \times 0.204)/6 = 0.337$. One passage has $3/6 = 0.5$ chances and leaves $\mathrm{e}^{-0.5} = 0.607$ of it. $0.337 \times 0.607 = 0.204$, and this is the outlet.

*(c)* We need $6\,\mathrm{e}^{x} - 5 = 20$, so $x = \ln(25/6) = 1.427$ for one passage, and $k\tau = 6x = 8.6$. The tube without a loop needs 3.0.

*(d)* *To see:* the tube is pale red from the door to the end, and it gets only a little paler on the way. *The molecule:* it goes round several times, and each time it may react or leave. Some leave after one round and some after ten. *The term:* the factor $1 + R_\mathrm{b}$ makes the feed thin and the passage short, and the $-R_\mathrm{b}$ is what has come back.
:::

::: solution exr:sel-toast-with-spread
*(a)* The mean is $(0.762 + 0.766)/2 = 0.764$. The loss is 0.010.

*(b)* $(0.669 + 0.733)/2 = 0.701$. The loss is 0.073.

*(c)* The factor is 7, and $2.5^2 = 6.25$. Near the top the loss grows about with the square of the spread. This is so at every flat top.

*(d)* A quarter of (a), so 0.0025. This is nearest to the first picture, where all stay equally long. A small spread costs next to nothing, and a large one costs much.
:::

::: solution exr:sel-c-sells-too
*(a)* $0.774 + 0.148/3 = 0.823$.

*(b)* At 95 percent it is $0.768 + 0.182/3 = 0.829$, and at 99 percent $0.690 + 0.300/3 = 0.790$. The stop at 95 percent is the best of the three. A buyer for C moves the best stop to a higher conversion, for the last A is still worth something as C.

*(c)* Then it does not matter which of the two you make, and you go on until A is gone.

*(d)* Then you stop before the top. Each mole of C costs you twice: it was B once, and now you pay for it.
:::

::: solution exr:sel-ninety-nine
*(a)* The conversion is given. The sentence claims something about the yield.

*(b)* If there is only one reaction, each mole of A that reacts is a mole of product. Then 99 is better than 95.

*(c)* The pair of this chapter: at 92 percent the tube has 0.774 of B, and at 99 percent 0.690. The works makes a tenth less from each tonne.

*(d)* It must have given the reaction more time or a higher temperature, for example with a second tube. A faster flow through the same tube lowers the conversion.

*(e)* The yield or the selectivity before the change, and the same number after it.
:::

## Find the way yourself

::: hint exr:sel-tank-as-good
Put $k_1\tau = 1/\sqrt\rho$ into the conversion of a tank. For (c) write the best yield of the tube as a power of e.
:::

::: solution exr:sel-tank-as-good
*(a)* With $k_1\tau = 1/\sqrt\rho$ the conversion is $X = k_1\tau/(1 + k_1\tau) = 1/(1 + \sqrt\rho)$. The selectivity is $1/(1 + k_2\tau) = 1/(1 + \sqrt\rho)$, because $k_2\tau = \sqrt\rho$. B is their product, so it is the square. In the square of Volume T1 (@fig:rxb-x-s-y-square) it is a square inside the square.

*(b)* $1/(1 + \sqrt\rho)^2 \approx 1 - 2\sqrt\rho$ for small $\rho$.

*(c)* $\rho^{\rho/(1 - \rho)} = \mathrm{e}^{\rho\ln\rho/(1 - \rho)} \approx 1 - \rho\ln(1/\rho)$.

*(d)* $2\sqrt\rho = 0.02$ gives $\rho = 0.0001$. The second step must be ten thousand times slower. The tube then loses 0.0009, a twentieth of that.

*(e)* The tube needs $\ln(1/0.39) = 0.94$ chances. The tank needs $1/\sqrt{0.1} = 3.16$. So the tube makes the same B with less than a third of the volume, and it uses 61 mol of A in place of 76.
:::

::: hint exr:sel-best-with-way-back
Count for one mole of B. For (b) write $(1 - X)^\rho$ as a series up to $X^2$. For (c) leave out the product of two small terms.
:::

::: solution exr:sel-best-with-way-back
*(a)* One mole of B needs $1/S$ mol of A that reacts, and this much must be bought. To let $1/S$ mol react, $1/(XS)$ mol must run through the tube and then through the box. The cost is $1/S + q/(XS)$.

*(b)* $(1 - X)^\rho \approx 1 - \rho X - \tfrac12\rho(1 - \rho)X^2$. Take $1 - X$ away and divide by $1 - \rho$: B is about $X - \tfrac12\rho X^2$. Divide by $X$.

*(c)* The cost is about $(1 + \rho X/2)(1 + q/X) \approx 1 + \rho X/2 + q/X$. It is smallest where both terms are equal, at $X = \sqrt{2q/\rho}$. The cost there is $1 + \sqrt{2\rho q}$.

*(d)* For $q = 0.001$ the formula gives 0.141, near to 0.129. For $q = 0.05$ it gives 1.0, and the exact value is 0.56. The series holds only for small $X$. Near full conversion the selectivity falls much faster than the straight line of (b).
:::

::: hint exr:sel-three-in-a-row
For the tank, each step multiplies by the same factor. Look for it in the balances of B and of C.
:::

::: solution exr:sel-three-in-a-row
*(a)* The slope of $x\,\mathrm{e}^{-x}$ is $\mathrm{e}^{-x} - x\,\mathrm{e}^{-x}$, and this is A minus B. The slope of $\tfrac12x^2\,\mathrm{e}^{-x}$ is $x\,\mathrm{e}^{-x} - \tfrac12x^2\,\mathrm{e}^{-x}$, and this is B minus C. At the start only A is there. So all balances hold.

*(b)* At the top C equals B, so $\tfrac12x^2 = x$ and $x = 2$. Then A is 0.135, B is 0.271, C is 0.271 and D is 0.323.

*(c)* In a tank A is $1/(1 + x)$. Each further step multiplies by $x/(1 + x)$. So C is $x^2/(1 + x)^3$, and its best value is $4/27 = 0.148$ at $x = 2$.

*(d)* A falls from 1. B has its top at $x = 1$. C begins flat and has its top at 2, where it crosses B. D comes last and goes to 1. The line of twelve has about 2 A, 3 B, 3 C and 4 D.

*(e)* The molecules start together, but each reacts at its own random moment. After two steps their moments are spread more widely, so fewer of them are in the middle at the same time.
:::

::: hint exr:sel-slow-partner
While D is used as fast as it comes, the feed rate equals the wanted rate, nearly.
:::

::: solution exr:sel-slow-partner
*(a)* $f = k\,c_\mathrm{A}c_\mathrm{D}$, so $c_\mathrm{D} = f/(k\,c_\mathrm{A})$.

*(b)* The loss is $k'c_\mathrm{D}^2$. Divide it by the feed $f$ and put in (a): $k'f/(k^2c_\mathrm{A}^2)$.

*(c)* The feed is $1/t_\mathrm{f}$ mol/L per minute. The loss is $4 \times 0.5/t_\mathrm{f}$, so it is 2 minutes divided by $t_\mathrm{f}$. For 50 minutes it is 0.04 and for 100 minutes 0.02. The program has 0.035 and 0.02. The formula is a little too high, because it forgets that lost D does not use up A.

*(d)* 200 minutes. A program gives 0.0096 for this feed.

*(e)* The level would have to be ten times as high, from 0.1 to 0.2 mol/L. And (b) would give a loss of $100 \times 0.04 = 4$, which is 400 percent. This cannot be, so the formula has left the region where it holds. D is not used up as it comes any more, and most of it is lost to C. The pump runs as on every other day, and nobody sees a thing.
:::

::: hint exr:sel-how-a-cell-stops
Ask what stays the same in a living cell from one hour to the next.
:::

::: solution exr:sel-how-a-cell-stops
*(a)* A stop is an end. The cell needs its product today and tomorrow, so it cannot run the road once and empty the vessel.

*(b)* The level. It is like a stirred tank at rest, where the levels stand still although everything flows. And it is like slow feeding, for the first step lets in only as much as is used. But here the product itself sets the pace, and in the vessel of @fig:sel-slow-feed a pump does it.

*(c)* Take the product away before the next step can reach it. In this chapter the box of the second plant does this (@fig:sel-two-plants). Another way is to keep the partner of the second step scarce.

*(d)* It would have to measure the level of the product all the time, fast enough, and then change the feed. Engineers call this a control loop.
:::

::: hint exr:sel-fit-the-ratio
$-\ln(c_\mathrm{A})/t$ gives $k_1$ from each reading. Ask what an error of 0.005 does to each of them.
:::

::: solution exr:sel-fit-the-ratio
*(a)* The six readings give 0.051, 0.050, 0.049, 0.049, 0.047 and 0.051 per minute, so $k_1 = 0.050$. The first four are good. At 90 minutes A is 0.01 with an error of 0.005, and this is hardly a reading.

*(b)* The top lies between 30 and 45 minutes, for B is the same at both. A is between 0.23 and 0.11 there, about 0.16. So the ratio is about $0.16/0.63 = 0.25$.

*(c)* The formula gives 0.669 for 0.20, 0.630 for 0.25 and 0.597 for 0.30. The highest reading is 0.62, and the top is a little higher, so 0.25 fits.

*(d)* $k_2 = 0.0125$ per minute. The best time is $\ln(0.25)/(0.0125 - 0.050) = 37$ minutes.

*(e)* It gives 0.0104. There is still some A at 60 minutes, and it makes new B while the old B is used. Only when A is gone, the slope is $k_2$.
:::
