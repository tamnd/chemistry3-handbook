---
title: Solutions
---

## Check yourself

::: answer chk:stg-count-the-molecules
1. There are 24 units in 8 molecules, so 16 links have formed. Then $p = 16/24 = 0.67$, and the mean length is $24/8 = 3$.
2. 1000 free ends belong to 500 chains. The mean is 2, and $p = 0.5$.
3. Neither. Each of the two events makes one molecule less, so the mean changes by the same amount.
4. An ethanol molecule has one end. The chain that takes it is closed on this side for good. In the end each such guest costs one more chain (@sec:stg-stopper).
:::

::: answer chk:stg-the-last-percent
1. R has 10 percent of free ends, so 10 units and 90 percent. S has 2 percent, so 50 units and 98 percent. T has 0.25 percent, so 400 units and 99.75 percent.
2. From 98 to 99 percent the length doubles, from 50 to 100. From 50 to 51 it grows from 2 to 2.04, by a factor of 1.02.
3. $0.05^2 = 0.0025$, one unit of 400.
4. Two hours again. Both times the mean grows by 20 units.
:::

::: answer chk:stg-one-end-too-many
1. In X all free ends are filled, so there was too much acid. In Y all of them are open, so there was too much amine. In Z the guests sit at the ends.
2. $1.97/0.03 = 66$ units at most. By the rule $0.010 + 0.015 = 0.025$ and the mean is 40. The full equation says the same.
3. No. The length has stopped, so one sort of ends is used up, or the water is no longer leaving. Time does not repair either of them.
4. The salt makes the numbers of the ends equal. Whether they react is another matter: the water must still leave, and the last ends must still meet.
:::

::: answer chk:stg-water-must-leave
1. $\sqrt K = 8$, so $K = 64$.
2. It doubles nearly, because $w \approx K/X_\mathrm{n}^2$.
3. The first water is easy, and it takes you to a few units. The length is decided by the last trace, and this trace must come out of a thick melt.
4. Shorter. The water that was there pushes the equilibrium back to the free ends.
:::

::: answer chk:stg-the-man-with-two-ends
1. The way for the water. He took the last traces out with a still at low pressure.
2. Two alcohol ends can join when a diol leaves, and the diol goes into the vapour. Two acid ends do not join in this way, and terephthalic acid does not leave the melt so easily. So the trick does not work with the acid.
3. $8335/91.07 = 91.5$ units, and $1000/91.5 = 10.9$ links are missing.
4. The free ends of the first batch, L, go to zero as one divided by the time: this is the straight line of length. M stops at a small number of free ends, and all of them are of one sort: a slip. N stops much earlier, at many ends: a closed vessel.
:::

## Short ones

::: solution exr:stg-length-from-p
$1/0.030 = 33$, $1/0.015 = 67$ and $1/0.0025 = 400$ units. Of 1000 units 30, 15 and 2.5 chains are left. The PET has $400\times96.09 = 38{,}400$ g/mol.
:::

::: solution exr:stg-crowd-at-80
There are 40 units in 8 chains. So 32 links have formed, $p = 32/40 = 0.80$, and the mean is 5 units. That is what $1/(1 - 0.80)$ says, too. @fig:stg-answer-crowd-at-80 has the chains sorted by length. The most frequent length is 1, and the longest chain has 13 units. None of the three numbers tells the whole story. If only one is allowed, take the mean, and say that it is a mean.

::: figure fig:stg-answer-crowd-at-80 {fig=m1-04-answer-crowd-at-80 width=1}
The crowd of the problem, sorted. The dashed line is the mean of 5 units. Simulated.
:::
:::

::: solution exr:stg-unit-from-two
The link is −CO−NH−. The OH comes from the acid and one H from the amine. The repeat unit is −NH(CH₂)₄NH−CO(CH₂)₄CO− between two brackets. Its molar mass is $88.15 + 146.14 - 2\times18.015 = 198.26$ g/mol. It holds two units, so $M_0 = 99.13$ g/mol. The diamine has four carbon atoms and the acid has six, with the two of its acid groups. This is nylon 4,6.
:::

::: solution exr:stg-water-of-a-kilogram
One kilogram is $1000/99.13 = \qty{10.09}{mol}$ of units, and each unit has lost one water. That is $10.09\times18.015 = \qty{182}{g}$. So 1182 g of monomers go in. A chain of 100 units has 99 links and not 100. So the water of 1 kg can still grow by at most one percent, about 2 g.
:::

## Two ideas in each

::: solution exr:stg-slip-and-conversion
| $p$ | $s = 0.98$ | $s = 0.99$ |
| --- | --- | --- |
| 0.98 | 33 | 40 |
| 0.99 | 50 | 67 |
| 0.995 | 66 | 100 |
| 1 | 99 | 199 |

From 33 units the better conversion leads to 66 and the better balance to 40. The conversion is worth more. In chains for each unit: at the start 0.020 come from the free ends and 0.010 from the slip, so the free ends are the larger part. At $p = 0.995$ the parts are 0.005 and 0.010. Now the slip is the larger part. The conversion 0.9975 brings 80 units, and the balance 0.99 brings 100.
:::

::: solution exr:stg-two-recipes
A table from the picture, in units:

| Time, h | G | H |
| --- | --- | --- |
| 6 | 16 | 23 |
| 12 | 31 | 37 |
| 24 | 61 | 47 |

G is a straight line from 1 on, so its ends are equal, and the mean grows by 2.5 units in each hour. H starts faster and bends. It goes to a ceiling near 50. From $(1+s)/(1-s) = 50$ follows $s = 49/51 = 0.96$: four percent of one sort have no partner.

Free ends for 100 units are $200/X_\mathrm{n}$: for G 12.5, 6.5 and 3.3, for H 8.7, 5.4 and 4.3. On a logarithmic scale G keeps falling, and H becomes flat.

After 6 hours H is the better one, with 23 units against 16. After 24 hours it is G. A quick start says nothing about the end.
:::

::: solution exr:stg-a-stopper
As many chains as guests: from $(1000 + N')/N' = 80$ follows $N' = 1000/79 = 12.7$ guests. One kilogram of units is $1000/113.16 = \qty{8.84}{mol}$. So it needs $8.84\times0.0127 = \qty{0.112}{mol}$ of guests, and that is 6.7 g of ethanoic acid.

The monomers bring 4 guests for 1000 units by themselves. With 16.7 guests the mean is $1016.7/16.7 = 61$ units, a quarter less than wanted.
:::

::: solution exr:stg-length-that-stops
$1 + \sqrt K = 12$, so $K = 121$.

With $w_0$ molecules of water for each unit at the start, the water is $p + w_0$ at equilibrium:
$$ K = \frac{p\,(p + w_0)}{(1-p)^2}. $$
For $w_0 = 0$ this is @eq:stg-closed. With $K = 121$ and $w_0 = 1$ it becomes $120p^2 - 243p + 121 = 0$. The solution below 1 is $p = 0.883$, and the mean length is 8.5 units. The water has cost more than a quarter of the length.
:::

::: solution exr:stg-name-the-moves
First comes the addition: the oxygen with the minus charge attacks the carbon atom of the last C=O of the left chain. The two electrons of the C=O go to its oxygen. Now this carbon has four partners. Then comes the leaving: the C=O forms again, and the end with the two carbon atoms goes out as $\ce{HOCH2CH2O-}$. It takes a proton and is ethane-1,2-diol.

In the second step the attacker itself can leave again. Then nothing has changed. The attack can also go to a C=O in the middle of the other chain. Then a long piece leaves, and two chains have exchanged their tails. The number of molecules stays the same, and so does the mean length.
:::

::: solution exr:stg-twice-the-time
The mean grows by 39 units in 3 hours, 13 in each hour. After 6 hours it is $1 + 78 = 79$. For 200 it needs $199/13 = 15.3$ hours.

At 40 units 25 of 1000 ends are free, and at 79 units 12.7. So 975 ends react in the first 3 hours and 12 in the next 3.

To the buyer: "These 12 ends made the chains twice as long. You do not buy reacted ends, you buy long chains."
:::

::: solution exr:stg-another-catalyst
| Time, h | Units | Missing links for 1000 units |
| --- | --- | --- |
| 0 | 81.4 | 12.3 |
| 1 | 105.6 | 9.5 |
| 2 | 128.1 | 7.8 |
| 3.5 | 135.9 | 7.4 |
| 5 | 139.9 | 7.1 |

At the start this batch has the longer chains, 81 units against 57. At the end the batch of the lab has them, 144 against 140. The two last masses, 13,103 and 12,737 g/mol, are neighbours on the ladder of the readings. In five hours the batch of the lab closed $17.7 - 7.0 = 10.7$ links for 1000 units, and this one 5.1.

The numbers do not settle the question. The two batches started with different lengths, so one of them had more free ends to work with. A fair test starts both from the same sample, or compares them at the same length.
:::

## Longer ones

::: hint exr:stg-two-sorts
All pieces together are $n_\mathrm{A} + n_\mathrm{B}$. How many ends does the scarce sort have, and how many links do they make at the conversion $p$?
:::

::: solution exr:stg-two-sorts
*Pieces and links.* At the start there are $n_\mathrm{A} + n_\mathrm{B}$ molecules. The scarce sort has $2n_\mathrm{A}$ ends, and a share $p$ has reacted, so there are $2n_\mathrm{A}p$ links. Each link takes one molecule away:
$$ X_\mathrm{n} = \frac{n_\mathrm{A} + n_\mathrm{B}}{n_\mathrm{A} + n_\mathrm{B} - 2n_\mathrm{A}p}. $$
Divide above and below by $n_\mathrm{B}$ and write $s = n_\mathrm{A}/n_\mathrm{B}$. This is @eq:stg-balance.

*At the end.* For $p = 1$ there are $n_\mathrm{B} - n_\mathrm{A}$ molecules. Each open chain has an amine at both ends, and acid and amine take turns in it. So it holds one amine molecule more than acid molecules. Count over all chains: the difference $n_\mathrm{B} - n_\mathrm{A}$ is one for each chain, as it must be.

*Always shorter.* From @eq:stg-add, $1/X_\mathrm{n} = 1 - p\cdot2s/(1+s)$. For $s < 1$ we have $2s < 1 + s$, so $2s/(1+s) < 1$. Then $1/X_\mathrm{n}$ is larger than $1 - p$, and the mean is shorter than $1/(1-p)$ for each $p > 0$.
:::

::: hint exr:stg-vacuum-and-thin
Start with @eq:stg-water-left. A time that grows with the square of the thickness turns a factor of 1000 into a factor of a million.
:::

::: solution exr:stg-vacuum-and-thin
*The water.* $w = 4/(150\times149) = 1.79\times10^{-4}$ for each unit. One kilogram has 10.41 mol of units, so 1.86 mmol or 34 mg of water may stay.

*The way.* From 1 mm to 2 m the thickness grows 2000 times, and the time four million times. What takes a second in the film takes 46 days in the tank.

*For the one who pays.* In the first part most of the water leaves by itself as bubbles of steam. A plain tank is enough. In the last part the water is a trace. It does not boil, it must creep to a surface, and the surface must be near. The discs lift thin films of melt again and again. The pump takes the water away from the surface, so that it does not go back in.

*With $K = 400$* a hundred times more water may stay, 3.4 g in each kilogram. The plant would need less of a pump and less surface. This is one reason why a nylon is less trouble than a polyester at this point.
:::

::: hint exr:stg-ends-in-a-jacket
Halving the mean length means twice as many chains. Each opened link makes one chain more.
:::

::: solution exr:stg-ends-in-a-jacket
*Chains.* $400/19{,}200 = \qty{0.0208}{mol}$, or $1.25\times10^{22}$ chains with $2.5\times10^{22}$ ends.

*Links.* $400/96.09 = \qty{4.16}{mol}$ of units, or $2.5\times10^{24}$. The number of links is nearly the same.

*The line.* $2.5\times10^{24}\times0.5\times10^{-9} = 1.25\times10^{15}$ m. That is about 8000 times the way to the Sun, an eighth of a light year.

*Halving.* The number of chains must double, so $1.25\times10^{22}$ links must open. That is one link of 200, or 0.5 percent. A polymer can lose its good properties while 99.5 percent of its links are still whole.
:::

::: hint exr:stg-old-bottles
Count chains and units for 1000 units of the old PET. One molecule of diol makes one chain more and one unit more.
:::

::: solution exr:stg-old-bottles
For 1000 units there are 5 chains at the start. With $a$ molecules of diol there are $5 + a$ chains and $1000 + a$ units.

| Diol for 1000 units | Chains | Mean length |
| --- | --- | --- |
| 0 | 5 | 200 |
| 5 | 10 | 101 |
| 10 | 15 | 67 |
| 20 | 25 | 41 |
| 50 | 55 | 19 |

The number of chains is a straight line. The mean length falls steeply and then slowly, like one divided by something.

*The way back.* All new ends are alcohols of the diol. Two of them can join when one diol leaves (@fig:stg-two-diol-ends). So the diol must be pumped out again, all that was put in. Then the mean is 200 again.

*Cleaning.* A melt of short chains is thin. It runs through a fine filter, and dirt stays behind. A melt of 200 units is too thick for that.
:::

::: hint exr:stg-why-the-salt
In the worst case one weighing is too high and the other one is too low. An amine that has gone into the air leaves acid ends without partners.
:::

::: solution exr:stg-why-the-salt
*Weighing.* In the worst case $s = 0.995/1.005 = 0.990$. The ceiling is $1.990/0.010 = 199$ units, and at $p = 0.995$ the mean is 100. Half of what the conversion would allow is lost.

*The salt.* It has equal ends as long as it stays whole. If some diamine goes into the air, acid ends are too many. The chains of the product then have acid at both sides more often. A titration of the acid ends and of the amine ends shows it: the two numbers are no longer equal. The factory can add a little more diamine at the start, as much as it knows to lose.

*The letter* can say: the two monomers count each other, because a salt has no charge. A crystal leaves dirt outside, and dirt with one end is a stopper. The powder can be stored and weighed as one thing. The slip on the balance is gone before the heat begins. And what is left to do is the work on the last percent and on the water.
:::
