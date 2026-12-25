---
title: Solutions
---

## Check yourself

::: answer chk:flr-cut-at-each-nine
1. The lengths are 13, 10, 9 and 5. The mean is $37/4 = 9.25$ units. Three digits are left over.
2. Two digits of the ten, for example 8 and 9. Then the chance of a link is 0.8.
3. No. The digits do not remember the ones before them.
4. Nobody. One chain can have any length, and only the mean of many can be tested.
:::

::: answer chk:flr-the-chance-of-x
1. A, with $p = 0.9$: each share is 0.9 times the one before. In B the first step is a factor of 0.5 and the next one 0.67. In C the shares do not fall.
2. At $p = 0.5$, because then $1 - p = 0.5$.
3. $0.99^{100} = 0.366$.
4. There are 23 steps between the two, so $p^{23} = 0.1$ and $p = 0.905$.
:::

::: answer chk:flr-the-same-in-grams
1. The tops are near 20, 40 and 100 units. So the conversions are 95, 97.5 and 99 percent.
2. The ratio of the two shares is $(1-p)x$, and this is 1 at $x = X_\mathrm{n}$.
3. $1 - 0.98^{10} = 0.183$, so 18 percent of the chains.
4. One half of the *molecules* are single units then. But they hold only one quarter of the mass, so one quarter of the monomer is left.
:::

::: answer chk:flr-two-averages-one-number
1. D. Its Đ is 1.96, and a mean of 25 belongs to $p = 0.96$. E is too narrow, with 1.04, and F is too wide, with 3.2.
2. 200 and 399 units, and Đ is 1.995.
3. Seven, because the exponents of the two sides add up to 6 in seven ways.
4. The number average. Each chain counts once.
:::

::: answer chk:flr-when-chance-is-not-alone
1. L is the Flory crowd. K is narrower, and M is a mixture. K could come from chains that all started together.
2. Not in general. Đ is one ratio, and many curves share it.
3. The number average stays, because no molecule comes or goes. The mass average rises until Đ is nearly 2.
4. About 20,000 g/mol, one half of the top.
:::

::: answer chk:flr-one-probability
1. Narrower. The long chains would wait, and the short ones would catch up.
2. The end of a flexible chain can move without the rest of the chain. So its small space is the same for each length.
:::

## Short ones

::: solution exr:flr-shares-at-90
| Units | Share of the chains | Share of the mass |
| --- | --- | --- |
| 1 | 0.100 | 0.010 |
| 5 | 0.066 | 0.033 |
| 10 | 0.039 | 0.039 |
| 20 | 0.014 | 0.027 |
| 40 | 0.0016 | 0.0066 |

They are equal at 10 units, the number average, because the factor $(1-p)x$ is 1 there. Longer than 40 units are $0.9^{40} = 0.015$ of the chains.
:::

::: solution exr:flr-find-p
The share falls from 0.04 at one unit to 0.004 at about 57 units, so a factor of ten takes 56 units. Then $\log_{10}p = -1/56$ and $p = 0.96$ (@fig:flr-answer-find-p). The test: $1 - p = 0.04$ is the share at $x = 1$. The averages are 25 and 49 units.

::: figure fig:flr-answer-find-p {fig=m1-05-answer-find-p width=1}
The line of the problem with its step of a factor of ten. Computed.
:::
:::

::: solution exr:flr-monomer-left
$1 - p = 1/150$, so about 7 of 1000 molecules are single units. Of the mass it is $(1/150)^2 = 4.4\times10^{-5}$, and that is 44 mg in 1 kg. The second number tells how much can be washed out of a finished piece. The first one sounds large and says nothing about grams.
:::

::: solution exr:flr-which-is-which
The two curves that start at their top count chains. Of these, the one that starts higher and falls faster is $p = 0.95$. This is a, and c is the other one, for 0.98. The two hills weigh the chains. The hill with the top near 20 units is b, for $p = 0.95$. The low hill with the top near 50 units is d, for 0.98.

In your drawing most bars must be shorter than the mean, and one or two are far longer. The longest bar holds the most mass.
:::

## Two ideas in each

::: solution exr:flr-two-shares
$1 - p = 1/40$, and its square is $1/1600$. So both numbers say $p = 0.975$. The averages are 40 and 79 units, and Đ is 1.975.

One part in 400 of the mass would be four times too much for the law. Then there would be another source of single units, for example monomer that never took part, or a chain that loses units at its end.
:::

::: solution exr:flr-washed-crowd
The chains with more than 4 units stay: $0.9^4 = 0.656$ of all chains. They hold $0.9^4(1 + 4\times0.1) = 0.919$ of the mass.

*The mean.* Take a chain that has passed its fourth unit. From there on the digits start afresh, and the rest has a mean of 10 units. So the mean is $4 + 10 = 14$.

$\text{Đ} = 20.4/14 = 1.46$. The rest falls by the factor 0.9 from unit to unit, as the law wants. But it starts at five units and not at one. So it is not a Flory crowd, and no $p$ gives both 14 and 1.46.
:::

::: solution exr:flr-mix-of-two
One gram of each has $1/50$ and $1/200$ chains in the same unit of count. So $X_\mathrm{n} = 2/(1/50 + 1/200) = 80$. The mass average is the mean of 99 and 399, that is 249. Then $\text{Đ} = 3.11$.

The friend sees one hill, because each hill is wide by itself, and a factor of 4 is not enough to part them. Only a shoulder on the right side is left. But Đ is far above 2. So it is not one Flory crowd. The number does not say that there are two.
:::

::: solution exr:flr-protein-beside-nylon
The protein has 124 for both averages, Đ = 1, and all its chains have 124 units. The nylon has $p = 1 - 1/124 = 0.992$, a mass average of 247 and Đ = 1.99. The share with exactly 124 units is $0.992^{123}\times0.0081 = 0.003$, three chains of a thousand. The protein is better for such crystals. The cell reads the length and the order of the units from a plan, link by link. In the flask nobody counts.
:::

::: solution exr:flr-sheet-of-a-friend
The scatter is $\sqrt{90} = 9.5$, and 71 is 29 below 100. That is three times the scatter, and chance does so on about one page of a thousand. A slip is more likely. She may have missed nines, for example at the end of a row, or she took some of them for a 4. Count the nines of the page again before you doubt the law.
:::

::: solution exr:flr-two-halves
The number average is $2m$. The marked unit sits in a half whose mean length is the mass average of a half, $2m - 1$. The other half was joined without looking, so it has the mean $m$. Together $3m - 1$, and $\text{Đ} = (3m - 1)/2m$, which is 1.5 for large $m$.
:::

## Longer ones

::: hint exr:flr-staircase
How many ways are there to write $x - 1$ as a sum of three numbers from 0 on? Try $x = 1$, 2 and 3 first, and look for 1, 3 and 6.
:::

::: solution exr:flr-staircase
A box has the volume $p^{i+j+k}$, with $i$, $j$ and $k$ from 0 on. The sum $i + j + k = x - 1$ can be made in $x(x+1)/2$ ways: for $k = 0$ there are $x$ ways, for $k = 1$ there are $x - 1$, and so on down to 1. The cube has the volume $1/(1-p)^3$.

Since $x(x+1) - x = x^2$,
$$ \sum_x x^2p^{x-1} = \frac{2}{(1-p)^3} - \frac{1}{(1-p)^2} = \frac{1+p}{(1-p)^3}. $$
For $p = 0.9$ this is $1.9/0.001 = 1900$. The mass average is the sum of $x\,w_x$, so multiply by $(1-p)^2$: this is @eq:flr-mass-average.
:::

::: hint exr:flr-top-by-slope
Write $p^{x-1}$ as $\mathrm{e}^{(x-1)\ln p}$ and set the slope to zero. For long chains use $-\ln p \approx (1-p) + (1-p)^2/2$.
:::

::: solution exr:flr-top-by-slope
The logarithm of $x\,p^{x-1}$ is $\ln x + (x-1)\ln p$. Its slope is $1/x + \ln p$, and this is zero at $x = -1/\ln p$. The values are 9.49, 49.50 and 199.50, between the two equal neighbours of the example.

For small $u = 1 - p$ we have $-\ln p \approx u + u^2/2$. So $-1/\ln p \approx (1/u)(1 - u/2) = X_\mathrm{n} - \frac12$.

On the logarithmic axis the height is $x\,w_x$, with $2\ln x$ in the place of $\ln x$. The slope $2/x + \ln p$ is zero at $-2/\ln p$.
:::

::: hint exr:flr-above-a-thousand
The mass of one gram divided by the mean mass of a chain gives the amount of chains. Then @eq:flr-longer gives the share that is longer.
:::

::: solution exr:flr-above-a-thousand
The mean is 100 units, or 11,316 g/mol. So one gram has $6.022\times10^{23}/11{,}316 = 5.3\times10^{19}$ chains. Longer than 1000 units is $0.99^{1000} = 4.3\times10^{-5}$ of them, and this is $2.3\times10^{15}$ chains. Their share of the mass is $4.3\times10^{-5}\times(1 + 10) = 4.7\times10^{-4}$, or 0.5 mg. A chain of ten times the mean is rare, and still there are more of them in a gram than people on a hundred thousand Earths.

*Test.* For $x = 1$ the formula says $p(2 - p) = 1 - (1-p)^2$. This is one minus the share of the single units.
:::

::: hint exr:flr-two-bottles
Equal masses mean equal numbers of units. So the chains of a sample are as many as its units, divided by its mean length.
:::

::: solution exr:flr-two-bottles
At the start $X_\mathrm{n} = 2/(1/80 + 1/120) = 96$. The mass average is the mean of 159 and 239, that is 199, and Đ is 2.07. The exchange changes neither the number of units nor the number of chains. So the number average stays at 96. The mass average goes to $2\times96 - 1 = 191$. The better sentence is: "The number average does not change, and the mass average falls a little, until the mixture is one Flory crowd." If the chains became much shorter, something else would have cut them, for example water.
:::

::: hint exr:flr-half-above-hundred
The most mass is near the number average. Try a mean of 50 units, and then a larger one.
:::

::: solution exr:flr-half-above-hundred
Trial: $p = 0.98$ gives 0.40, and $p = 0.99$ gives 0.73. With 0.985 we have 0.55, with 0.983 it is 0.49, and with 0.9834 it is 0.50. The averages are 60 and 120 units. The number average is a matter of all molecules, and the many short ones pull it down. They do not weigh much.
:::

::: hint exr:flr-how-many-digits
The mean of $n$ chains scatters by about the mean divided by $\sqrt n$. One chain needs ten digits.
:::

::: solution exr:flr-how-many-digits
The scatter of a mean of $n$ chains is about $1/\sqrt n$ of it. For 0.05 this needs $n = 400$ chains, and with the exact scatter of the lengths 360. That is about 4000 digits, four sheets like that of the lab. By hand it takes half an hour. For 0.5 percent it is a hundred times as much, 40,000 chains and 400,000 digits. A milligram of this nylon has $5\times10^{16}$ chains. Its mean scatters by 4 parts in a billion.
:::
