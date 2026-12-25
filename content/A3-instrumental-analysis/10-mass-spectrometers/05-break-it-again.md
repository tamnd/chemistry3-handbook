---
title: Break It Again
---

## Choose, break, choose {#sec:msp-three-sets}

Put three sets of rods one behind the other. The first set lets only one $m/z$ pass, say 195. In the second set there is a little gas, on purpose. It has only a swinging voltage, so it guides all ions and sorts none (@sec:msp-tip). Here the ions hit molecules of the gas and break. The third set is a choice again: it lets only one of the pieces pass, say 138.

::: figure fig:msp-three-sets-of-rods {fig=a3-10-three-sets-of-rods width=1}
Choose, break, choose. The first set lets 195 pass, whatever its name. In the middle the ions break on molecules of a gas. The last set lets only the piece with 138 pass.
:::

The gas in the middle is nitrogen, argon or helium, at about a tenth of a pascal [@wikipediaquadrupole2026]. Look back at @fig:msp-mean-way-against-pressure. There the mean way is a few centimetres. So in a cell of 10 or 20 cm each ion is hit a few times, and in the sets before and after it nearly none.

What comes out when caffeine is broken? Three records show it, with a soft, a middle and a strong push into the gas.

::: figure fig:msp-caffeine-breaks {fig=a3-10-caffeine-breaks width=1}
The ion of caffeine with its proton at three energies of the collision (nominal 30, 60 and 90 percent). Measured: Eawag, records EA030303, EA030305 and EA030307 of MassBank, CC BY; we drew the bars again from the lists. The tallest bar of each record is set to 100.
:::

At the soft push most ions stay whole. At the middle one 138.07 is the tallest bar. At the strong one 195 is gone, and small pieces grow. This is how you choose: a middle push for the pair 195 and 138, and a stronger one if you want the smaller pieces too.

::: example ex:msp-two-steps (What has left?)
In the middle record there are 195.0877, 138.0662 and 110.0712. Which atoms have left in each step?

*The first step.* $195.0877 - 138.0662 = 57.0215$. The parts $\ce{C2H3NO}$ make $24 + 3.0235 + 14.0031 + 15.9949 = 57.0215$. All four decimals fit.

*The second step.* $138.0662 - 110.0712 = 27.9950$. The formula $\ce{CO}$ has 27.9949. The two others of @sec:frg-28 with 28 are $\ce{C2H4}$ with 28.0313 and $\ce{N2}$ with 28.0061. They are out.

*What does this say?* The masses tell what has left. That 110 came from 138, and not directly from 195, is a guess here. To test it, one has to choose 138 in the first set and look if 110 comes out.
:::

::: figure fig:msp-pieces-of-caffeine {fig=a3-10-pieces-of-caffeine width=1}
Caffeine and the parts that fit the losses. The marked part of the ring has the atoms of the first loss, and next to it stands the CO of the second one. The masses give the atoms; which of the atoms of the ring they are does not follow from them.
:::

## A pair of masses {#sec:msp-pair}

Now both choices stay fixed: 195 in the first set, 138 in the last one. The detector sees only ions that had 195 *and* gave a piece of 138. The two numbers together are called a pair. (In the laboratory they say *transition*.)

What happens to the signal? It gets smaller. Not each ion breaks in this way, and some are lost in the cell. But the ground gets smaller far more. In a tea there are hundreds of substances, and some have an ion at 195. Few of them also have a piece at 138.

::: figure fig:msp-quiet-ground {fig=a3-10-quiet-ground width=1}
One tea, two ways to look, a model. Above one mass is watched, and below a pair of masses. The peak of the pair is five times smaller, and its ground trembles fifty times less.
:::

Chapter 3 taught you which number counts. With one mass the peak has a height of 10,000 and the ground trembles by 250. This is 40 to 1. With the pair it is 2,000 to 5, or 400 to 1. A smaller signal has made a better measurement. *You can win by throwing away.*

And a second pair makes it still harder for a wrong substance. Caffeine also gives 195 and 110. In the middle record the bar at 110 has 11 percent of the bar at 138, and with the same settings pure caffeine gives the same ratio again. If a sample shows both pairs, at the right time and in the right ratio, then something that is not caffeine must have the mass of caffeine, two of its pieces, their ratio and its way through the column.

Such a substance could exist. We have no proof that it does not. But you can say what it would have to be, and this is much more than "the instrument says caffeine".

## A twin with heavy atoms {#sec:msp-twin}

One trouble is left, and it is a mean one. Put the same amount of caffeine into pure water and into a tea. The signal of the tea can be only half as large. Nothing is wrong with the rods. The trouble is in the spray. In each drop there is only a certain charge and a certain surface. When many other substances want both, caffeine gets less of them, and fewer of its ions leave the drop.

You know this under the name matrix effect (@def:cal-matrix-effect), and you know one help: adding known portions. For this source there is a better one. Take caffeine in which three carbon atoms are ¹³C. It is the same molecule for the column and for the drop. It leaves the column at the same time, and it is swallowed in the same way. But it is 3.010 u heavier, and the rods can tell the two apart.

::: figure fig:msp-twin-with-heavy-atoms {fig=a3-10-twin-with-heavy-atoms width=1}
Caffeine and its twin. In the twin the carbon atoms of the three methyl groups are ¹³C (marked). With a proton they have 195.0877 and 198.0977.
:::

Add a known amount of the twin to each sample *before* anything else is done. Then look at the ratio of the two signals, and no longer at one signal.

::: figure fig:msp-signal-swallowed {fig=a3-10-signal-swallowed width=1}
The same amount of caffeine in water and in a tea, a model. Both signals fall to 40 percent in the tea. The ratio stays.
:::

::: example ex:msp-ratio-to-the-twin (Reading a swallowed signal)
A model: each sample gets 0.80 mg/L of the twin. In water with 1.00 mg/L of caffeine the two signals are 10,000 and 8,000. In a thinned tea they are 4,600 and 3,200. How much caffeine is in it?

*First the scale.* In water the ratio of the signals is $10{,}000/8{,}000 = 1.25$, and the ratio of the amounts is $1.00/0.80 = 1.25$. So both molecules give the same signal for the same amount.

*Then the tea.* $4600/3200 = 1.44$, and $1.44 \times 0.80 = 1.15$ mg/L.

*Without the twin* you would read $4600/10{,}000 = 0.46$ mg/L, and you would never know.
:::

::: check chk:msp-pair
Use @fig:msp-check-what-a-pair-proves. For each of the four sentences say if it is right, if it goes too far, or if it is wrong.
:::

::: figure fig:msp-check-what-a-pair-proves {fig=a3-10-check-what-a-pair-proves width=1}
For @chk:msp-pair. Four sentences from a laboratory report.
:::

**If it were not there.** The twin needs a question of its own. A bottle of "heavy" caffeine always holds a little of the light one. So a sample of water with the twin and nothing else gives a small signal at 195 and 138. It is a blank, and it belongs to the plan. And the other way round: could a piece of the heavy hill come from caffeine itself? In natural caffeine a few atoms are heavy: one ¹³C or ¹⁵N, now and then an ¹⁸O. Molecules that are heavier by three units in all are rare, about 6 for each 10,000 light ones. So 195 hardly disturbs 198. With one unit it would be 10 for each 100. This is why the twin has *three* heavy atoms and not one.
