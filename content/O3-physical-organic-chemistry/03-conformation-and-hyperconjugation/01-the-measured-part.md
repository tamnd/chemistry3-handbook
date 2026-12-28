---
title: The Measured Part
---

Before two people can quarrel about the reason for a number, they need the number. So we begin with the part that nobody disputes. It is worth the time, because later we will want to know exactly where the dispute starts.

::: figure fig:eth-three-views {fig=o3-03-three-views-ethane width=1}
Ethane in three views: what you would see, a model of the molecule on its way over the top, and the curve of the energy. The curve has the height 12.5 kJ/mol.
:::

We call the two shapes the *gap form* and the form *on top*. Other books say *staggered* and *eclipsed*. The curve of @fig:eth-three-views is the one of @sec:trn-ethane, and you can read it in two ways. It tells you where the molecules *are*, and it tells you how often they *go*.

## Where they are {#sec:eth-where}

Three valleys and three tops share the full circle. If the energy had no say, each angle would be as likely as any other. But a molecule at the top needs 12.5 kJ/mol more than one in the valley, and so for each molecule at the exact angle of the valley there are only

$$ \mathrm{e}^{-\qty{12.5}{}/\qty{2.48}{}} = \qty{0.0065}{} $$

at the exact angle of the top. Between them the share changes smoothly.

::: figure fig:eth-shares {fig=o3-03-ethane-shares-by-angle width=1}
One thousand molecules of ethane at 298 K, sorted by their angle. Each dot is one molecule. The dots are drawn by a program with the shares of the curve, and not measured one by one.
:::

Count in @fig:eth-shares. About 860 of 1000 molecules are within 20° of a valley. Only 4 or 5 are within 10° of a top. In a world without the hill it would be 167.

So "ethane is staggered" is a short way to say something longer. No molecule of ethane keeps still at 60°. They rock to and fro in their valley, and 10° or 20° are nothing special. The staggered form is a middle, not a pose.

## How often they go {#sec:eth-speed}

You know a formula for the speed over a hill (@law:pas-eyring). The factor in front of it, $k_\mathrm{B}T/h$, is $6.2 \times 10^{12}$ in one second at room temperature. For ethane this is almost all we need.

::: example ex:eth-share-and-speed (From 12.5 kJ/mol to a share and a speed)
*The hill of ethane is 12.5 kJ/mol. How rare is the top at 298 K, how many passages are there in one second, and how many at 100 K? Take the hill for the whole price, with no share of entropy.*

*Solution.* The factor at 298 K is $\mathrm{e}^{-12.5/2.479} = 0.00646$. The speed is

$$ k = \frac{k_\mathrm{B}T}{h}\,\mathrm{e}^{-E/RT} = \qty{6.21}{} \times 10^{12} \times \qty{0.00646}{} = \qty{4.0}{} \times 10^{10} \text{ in one second.} $$

One passage takes on average $1/k = 25$ ps. At 100 K $RT$ is 0.831 kJ/mol. The factor falls to $3.0 \times 10^{-7}$ and the speed to $6.2 \times 10^{5}$ in one second.

*Check.* The third line of the prediction was right: forty thousand million. The result is rough, for two reasons. The molecule has two ways out of each valley, one to each side, and we counted one. And our formula says nothing about how wide the valley is. A factor of two would not surprise anyone, a factor of a hundred would.
:::

Look at the cold end again. If a molecule has only the energy that belongs to −173 °C, it still passes six hundred thousand times in one second. "Frozen" would be the wrong word. For one passage a second you have to go down to about 55 K.

::: figure fig:eth-speed {fig=o3-03-speed-of-turning width=1}
Passages in one second against the temperature, for a hill of 12.5 kJ/mol. One step upwards is a factor of a hundred. The curve is computed with the formula of @ex:eth-share-and-speed.
:::

This is why nobody can put ethane into two bottles, one with the staggered molecules and one with the rest. By the time you have read this sentence, each of them has changed its place some hundred thousand million times.

## How do you measure a hill that nobody stands on? {#sec:eth-found}

Almost nobody is on the top. No photograph shows it, no thermometer touches it. The first good evidence came from a place where you may not have looked: from heat.

Entropy counts the ways that a substance has open to it (@law:prt-entropy). You can *measure* it: cool a substance as far as you can, warm it up again step by step, and write down how much heat goes in at each temperature (@law:low-third-law). And you can *compute* it for a gas, if you know the mass, the shape and the vibrations of a molecule. Both numbers must agree.

For ethane they did not. The sum took for granted that the two halves turn freely against each other, like a wheel on a good axle. It gives 213.7 J/(K mol) for the gas at 184.1 K, almost its boiling point. The heat gave 207.4, with an error of 0.6 [@chao1973]. About 6 J/(K mol) were missing. Somewhere the real molecule had fewer ways than the sum believed.

::: figure fig:eth-found {fig=o3-03-how-the-barrier-was-found width=1}
The entropy of ethane gas at 184.1 K, computed for five heights of the hill. The band is the measured value with its error [@chao1973]. A free turn is ruled out. A hill of about 12 kJ/mol agrees with the band.
:::

Where had the ways gone? Put a hill into the turn, and the halves can no longer stand at every angle. They are caught in the valleys and rock there. This costs entropy, and the higher the hill, the more. In @fig:eth-found you see five sums, made with a program of this book. Only hills between about 9.5 and 12.8 kJ/mol reach the band.

Now you see what kind of evidence this is. The heat does not *show* a hill. It rules out all molecules without one. In 1937 J. D. Kemp and Kenneth Pitzer reported 3.15 kcal/mol, that is 13.2 kJ/mol, and Pitzer was still a student at the time [@chao1973; @wikipediapitzer2026]. The value before them, of 1932, was 1.5 kJ/mol, and many people took the turn for free.

Light came later and did better. A twisted molecule rocks with a certain frequency, and from the steps between its levels one can compute the height of the hill. In 1968 a value of 12.25 with an error of 0.10 kJ/mol was reported in this way, and in 1973 a report that weighed all of them took 12.4 [@chao1973]. Our 12.5 is the round number of the textbooks.

::: remark rem:eth-two-ways (Two roads to one number)
Heat and light have nothing in common that could make the same error in both. When such different roads meet, a number may be believed. Keep this in mind for the second half of the chapter, where many roads *start* from the same place.
:::

## A test for the price list {#sec:eth-propane}

In @sec:trn-prices you made a price list: 4.17 kJ/mol for a pair of hydrogen atoms that hide each other, and 5.9 for a methyl group that hides a hydrogen atom. The list foretold a hill for propane, a gas that catches fire extremely easily [@pubchem2026]. Two pairs of the first kind and one of the second make $2 \times 4.17 + 5.9 = 14.3$ kJ/mol. We left the test for later. Here it is.

::: figure fig:eth-years {fig=o3-03-barriers-through-the-years width=1}
The hills of ethane and propane that chemists reported from 1932 to 1970, all in one report [@chao1973]. The two empty points are computed from electrons and not measured. An arrow means "at least this much". The lines are the values that the report took.
:::

Leave out one value that is only "more than" and one that was computed. Eleven values for propane remain, from 12.3 to 15.4 kJ/mol. The report takes 13.8. Our 14.3 lies inside the crowd, half a unit too high. The list has passed a test that it could have failed.

But see how far the points of @fig:eth-years lie apart! Two values of one year, 1970, differ by 3 kJ/mol. So the honest sentence is: the price list agrees with propane *within the spread of the measurements*. A better list would not be noticed here.

## Before you go on {#sec:eth-check-one}

::: figure fig:eth-check-share {fig=o3-03-check-share-on-top width=1}
Three gases at 298 K, two hundred molecules each, sorted by the angle between their two halves. The hills are 0, 4.5 and 12.5 kJ/mol high, but not in this order.
:::

::: check chk:eth-share
1. Which strip of @fig:eth-check-share belongs to which hill?
2. How would the strip of the highest hill look at 100 K?
3. A friend says: "In the strip without a hill the molecules stand still at every angle." What is wrong?
4. How would the entropy that you measure change if somebody could lower the hill of ethane to zero?
:::

So this is the measured part. There is a hill, it is 12.5 kJ/mol high, and it has three tops in one turn. From here on we ask *why*, and the ground gets softer.
