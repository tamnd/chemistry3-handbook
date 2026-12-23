---
title: Mean and spread
---

Manchester, 1910. A person sits in the dark behind a microscope and looks at a small screen. Now and then a point of the screen flashes. Each flash is one alpha particle from a source of polonium, as you saw in @sec:the-small-heavy-centre. At each flash the person closes an electric circuit by hand, and this makes a mark on a moving tape. Later the tape is cut into lengths of 7.5 seconds, and the marks are counted. @fig:cha-flashes shows the first three minutes of an example in the paper [@rutherford1910, p. 700].

::: figure fig:cha-flashes {fig=f1-11-flashes width=1}
The flashes in 24 intervals of 7.5 s, one minute in each row. The dots are only stacked: when a flash came *within* its interval is not printed.
:::

Seven flashes, and soon after it none at all. Is the source sick? Did the person fall asleep? Or is this what a healthy source looks like?

Ernest Rutherford and Hans Geiger wanted to know. If each atom decays on its own, chance must rule the counts, and then the counts must obey its laws. For this we need two numbers. One says where the counts lie, and the other says how far they stray.

## What do you expect of 100 coins? {#sec:cha-hundred-coins}

Take out the paper with your prediction. You threw 100 coins ten times, and you wrote down how often you see exactly 50 heads.

A coin is a place with two results, like a bromine atom. So the heads follow the binomial distribution with $N = 100$ and $p = \tfrac12$. @eq:cha-binomial gives $P(50) = 0.080$, the red bar in @fig:cha-hundred-coins. That is 0.8 of ten throws. Was your number larger? In 44 of 100 such series the result 50 does not come even once.

::: figure fig:cha-hundred-coins {fig=f1-11-hundred-coins width=0.9}
The chances for the heads of 100 coins. The most likely number, 50, comes in 8 % of the throws. The dark bars from 45 to 55 have 73 % together.
:::

Still, 50 is not a bad answer to "how many?". It is the middle, and nothing strays far from it. Nobody sees 20 heads. In 96.5 % of the throws the number is from 40 to 60. So the honest answer has two parts: *about 50, give or take 5*.

The first part is easy. If a share $p$ of all places has the property, then $N$ places have on average

$$ \bar k = N\,p. $$ {#eq:cha-mean}

This is the [mean]{.idx} of the count. It need not be a whole number. Four bromine atoms have on average $4 \times 0.4935 = 1.97$ heavy ones, and no molecule has 1.97.

The second part takes more work.

## One place first {#sec:cha-one-place}

You know from @def:sca-standard-deviation how to measure a spread. Take the distance of each result from the mean, square it, take the mean of the squares, and then the root. There the list of results was a sample, and one reading was lost on the way. Here we know all chances, so nothing is lost. We write $\sigma$ for this spread, and $s$ stays for a sample.

::: derivation der:cha-spread (The spread of a count)
Start with a single place, as in @fig:cha-one-place. Its count is 1 with the chance $p$, and 0 with the chance $1-p$. The mean is $p$.

1. The count 1 lies $1-p$ above the mean, and the count 0 lies $p$ below it.
2. Square both, and weigh each with its chance:
$$ \sigma_1^2 = p\,(1-p)^2 + (1-p)\,p^2 = p\,(1-p)\,\bigl[(1-p) + p\bigr] = p\,(1-p). $$
3. Now take $N$ places. The count is the sum of $N$ single counts, and none of them knows of the others. Then the squares of the spreads add, as you saw in @der:sca-sum:
$$ \sigma^2 = N\,p\,(1-p). $$

*Test it with two coins.* The number of heads is 0, 1 and 2 with the chances ¼, ½ and ¼. The squares of the distances from 1 are 1, 0 and 1. Their mean is ½, and the formula gives $2 \times \tfrac12 \times \tfrac12 = \tfrac12$.
:::

$$ \sigma = \sqrt{N\,p\,(1-p)} $$ {#eq:cha-spread}

::: figure fig:cha-one-place {fig=f1-11-one-place width=1}
A single place. (a) Three of four times the count is 0, and once it is 1, so the mean is ¼. The two areas are equal, and this is what makes it the mean. (b) The square of the spread is largest for a fair coin. If the result is sure, there is no spread.
:::

::: example ex:cha-coins (Twenty coins)
You throw 20 coins. The mean is 10, and
$$ \sigma = \sqrt{20 \times \tfrac12 \times \tfrac12} = \sqrt5 = \qty{2.2}{}. $$
Expect about 10, give or take 2. Add up the bars of @eq:cha-binomial to see what this is worth. From 8 to 12 heads come in 73.7 % of the throws. Five or fewer, or fifteen or more, come in 4.1 %.

@fig:cha-twenty-coins compares the bars with 100 throws that a computer simulated. They do not agree bar by bar. Why should they? Each bar is a count too, and it has its own spread.
:::

::: figure fig:cha-twenty-coins {fig=f1-11-twenty-coins width=1}
Twenty coins. Bars: the exact chances, as expected throws of 100. Dots: the heads in 100 throws, simulated with the seed 7. The band is one $\sigma$ to each side of the mean.
:::

For 100 coins $\sigma$ is 5. Look at what happened between 20 coins and 100. The number of coins grew by a factor of five, and the spread only by $\sqrt5$. The next section lives on this.

## Rare things at many places {#sec:cha-rare}

A source of polonium has many millions of atoms, and in 7.5 seconds about four of them send a particle to the screen. Here $N$ is huge and $p$ is tiny. You know neither of them well. Must you?

If $p$ is small, $1-p$ is nearly 1. Then @eq:cha-spread becomes

$$ \sigma = \sqrt{N\,p} = \sqrt{\bar k}. $$ {#eq:cha-root}

*The spread of a count of rare events is the root of the count.* You need not know how many atoms there are. @fig:cha-small-chance shows it. With the mean fixed at 4, the bars settle into one shape when the places become many.

::: figure fig:cha-small-chance {fig=f1-11-small-chance width=1}
Three ways to have a mean of 4. Eight coins cannot give more than 8. For 40 places the bars are close to those for places without end.
:::

What is this last shape? It follows from one idea: compare each bar with its left neighbour.

::: derivation der:cha-rare (The law for rare events)
Divide $P(k)$ of @eq:cha-binomial by $P(k-1)$. Nearly all factors cancel:
$$ \frac{P(k)}{P(k-1)} = \frac{N-k+1}{k}\,\frac{p}{1-p}. $$
Let $N$ grow and $p$ shrink, so that $Np = \bar k$ stays the same. Then $N-k+1$ is as good as $N$, and $1-p$ is as good as 1. The ratio becomes
$$ \frac{P(k)}{P(k-1)} = \frac{\bar k}{k}. $$
So from a single number $\bar k$ you can write down all bars, if you have the first. This one is $P(0) = (1-p)^N$. For a small $p$, $1-p$ is $\mathrm{e}^{-p}$ by @eq:lgs-small-x, so $P(0) = \mathrm{e}^{-pN} = \mathrm{e}^{-\bar k}$. One after the other,
$$ P(k) = \frac{\bar k^{\,k}}{k!}\,\mathrm{e}^{-\bar k}. $$ {#eq:cha-poisson}
:::

::: lean der:cha-spread
**A computer checked this.** Lean added over all counts from 0 to $N$, each with its chance from @eq:cha-binomial. It checked that the mean is $Np$ and that the mean of the squared distances is $Np(1-p)$, for any number of places and any chance. For @der:cha-rare it let $N$ grow and $p$ shrink so that $Np$ comes to a fixed mean. Then the chance of each count comes to @eq:cha-poisson. This is a statement about a limit. It does not say how good the short law is for a given $N$.
:::

This is the [distribution of Poisson]{.idx}. The ratio tells you its form without any computing. As long as $k$ is smaller than the mean, each bar is higher than the one before. Beyond the mean they fall, and faster and faster.

## The verdict on the tape {#sec:cha-intervals}

::: experiment xp:cha-rutherford-geiger (2608 intervals of 7.5 seconds)
Rutherford and Geiger counted 10,097 flashes in 2608 intervals, in five days. The polonium lost some of its strength each day, and they moved it a little closer to the screen to make up for it. The mean is $10{,}097/2608 = 3.87$ flashes in each interval [@rutherford1910, p. 701]. @fig:cha-flash-counts draws the table.

| Flashes | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | more |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| Intervals, counted | 57 | 203 | 383 | 525 | 532 | 408 | 273 | 139 | 45 | 27 | 10 | 6 |
| Intervals, @eq:cha-poisson | 54 | 210 | 407 | 525 | 508 | 394 | 254 | 141 | 68 | 29 | 11 | 6 |

The spread of the counts is 1.92. The root of the mean is 1.97.
:::

::: figure fig:cha-flash-counts {fig=f1-11-flash-counts width=1}
How often an interval had each number of flashes. Bars: counted by Rutherford and Geiger. Dots: @eq:cha-poisson with the mean 3.87, and nothing else put in.
:::

One number went in, and all the dots of @fig:cha-flash-counts came out. An interval without a flash is expected once in 48, and in the 24 intervals of @fig:cha-flashes there is one. The source is healthy. Each atom decays on its own, and the others do not hear of it.

Is the agreement too rough? At 8 flashes 68 intervals were expected, and 45 were found. But 68 is a count of rare events itself, with a spread of $\sqrt{68} = 8$. A gap of nearly three spreads is rare. The authors name one main source of error: a flash can be missed. The other bars miss by about their own root or by less.

::: pitfall pit:cha-root (The root of what?)
A counter shows 3100 flashes in 100 minutes. That is 31 per minute. Is the spread $\sqrt{31} = 5.6$ per minute?

No. The rule is about the number that you *counted*, and you counted 3100. Its root is 56. So you know the number as $3100 \pm 56$, and the rate as $31.0 \pm 0.6$ per minute. If you had stopped after one minute, 5.6 would be right. The other 99 minutes were not for nothing.

Never take the root of a rate, of a percentage or of a mass. Go back to the count first.
:::

## The cell with 29 ions {#sec:cha-cell}

Now back to the bacterium. What can we say about an ion that nobody has seen? We can build a model, and say what it leaves out.

::: model mod:cha-cell (Free ions in a cell)
The cell is full of groups that can hold an $\ce{H+}$ ion, on proteins and on small molecules. Each group that holds one lets go of it for a short time and then catches one again. We assume three things:

- the groups that hold an ion are many;
- each of them has its ion free with the same small chance $p$;
- no group knows of the others.
:::

::: example ex:cha-bacterium (How far does 29 stray?)
Say that groups with 10 mmol/L hold an ion. In 1.5 fL there are $0.010\ \mathrm{mol/L} \times 1.5\times10^{-15}\ \mathrm{L} \times \const[4]{N_A} = 9\times10^6$ of them. The mean number of free ions is 28.6, so one group in 320,000 has let go at any moment. That is rare enough for @eq:cha-root:
$$ \sigma = \sqrt{\qty{28.6}{}} = \qty{5.3}{}. $$
Did we need the 10 mmol/L? No. With 1 or 100 mmol/L the root is the same.

A picture of the cell shows 29 ions, give or take 5. In 94 % of the pictures the number is from 20 to 40, as @fig:cha-cell-counts shows. @fig:cha-snapshots has six of them.
:::

::: figure fig:cha-cell-counts {fig=f1-11-cell-counts width=1}
The chances for the number of free ions when the mean is 28.6. The dark bars from 20 to 40 have 94 % together. Even so, 29 itself comes only in one picture of 14.
:::

::: figure fig:cha-snapshots {fig=f1-11-snapshots width=1}
Six pictures of the same cell, simulated with the seed 2. The number of free ions is drawn from @eq:cha-poisson, and the places are chosen by chance.
:::

The second vote was right. The third one was wrong, although it sounded wise. You would find an empty cell less than once in $10^{12}$ pictures, and one with some hundreds never.

And the fourth vote, "a pH is not a count of ions"? There is much in it. You can put 23 or 34 ions into the formula for the pH and get 7.59 and 7.42, and @fig:cha-ph-snapshots shows fifty such numbers. But no indicator and no enzyme takes a picture. A meter reads many cells for a long time, and it sees the mean. So the pH of 7.5 is a statement about the *mean*, and as such it has a good meaning in a cell of 1.5 fL. It says how often an enzyme meets a free ion in the long run. It does not say how many ions there are now. @fig:cha-cell-three-views keeps the two apart.

::: figure fig:cha-ph-snapshots {fig=f1-11-ph-snapshots width=1}
Fifty pictures one after the other, each turned into a pH, simulated with the seed 11. (a) In 1.5 fL, with 29 ions on average. (b) In a volume 100 times as large, with 2860.
:::

::: figure fig:cha-cell-three-views {fig=f1-11-cell-three-views width=1}
The same pH three times. A broth with bacteria in it has a steady pH, because it is large. In one cell the free ions come and go. The symbols keep the mean and the spread.
:::

How good is the model? The ions have a charge, and one that is set free makes it a little easier or harder for the next. This we left out. In pure water the third assumption fails completely: a free $\ce{H+}$ always comes together with an $\ce{OH-}$, and the count strays less, by its root divided by $\sqrt2$. And above all, nobody has counted the ions in a cell. The law itself was tested on things that can be counted, such as flashes of polonium, or grains in a drop of water. In @fig:ato-lab-fifty-looks you see Perrin's grains follow the same law.

::: check chk:mean-and-spread
1. A pinch holds 400 bromine atoms. How many ⁸¹Br atoms do you expect, and how far does the number stray?
2. You count 900 drops of rain on a tray in a minute. How well do you know the number? How long must you count to know the rate to 1 %?
3. A friend shows you ten throws of 100 coins: 50, 49, 51, 50, 50, 51, 49, 50, 50, 50. What do you say to him?
4. In a minute of the tape with a mean of 31 flashes there are 42. Is this a reason to look for a fault?
5. A larger cell has 4.4 fL and the pH 7.0. How many free ions does it have, and what is $\sigma$? Compare the *share* $\sigma/\bar k$ with that of the small cell.
:::

The last question has a hint in it. The larger cell has more ions, and its count strays further, but it is the calmer one. If this goes on, a drop of water must be calm beyond all measure. How calm, and at what size does it begin?
