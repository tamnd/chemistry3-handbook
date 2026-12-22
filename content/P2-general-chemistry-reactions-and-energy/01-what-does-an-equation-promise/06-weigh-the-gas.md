---
title: Weigh a gas that you cannot see
---

**Not yet tested by a person.** We planned this lab with the equation, with a table of data and with a small program. Nobody has put these cups on a scale yet, so each reading that we print here is simulated.

## The question

At the start of this chapter you made a prediction. You take twice as much soda and the same acid. Does the scale go down twice as much? Now the glass answers.

Write it down once more before you start: with 5 g of acid, the loss stops growing at ______ g of soda, because ______.

::: lab lab:eqp-lost-mass (The lost mass) {kind=home kit=kitchen,pharmacy,measuring adult=true materials="baking-soda 36 g, citric-acid 30 g 5 %, water, safety-glasses 2 pieces, pocket-scale 1 piece"}

You fill six cups, one after the other. Each has the same acid, and each gets another amount of soda. For each one you write down the mass before and the mass after.

::: safety {ghs=GHS07}

- **Wear:** safety glasses for everybody at the table, from the first bag to the last rinse. The powder of citric acid and the drops from the foam sting in the eye. That is what the exclamation mark (GHS07) on the acid says.
- **Keep every cup open.** Never do this in a bottle, a jar with a lid or a bag. One cup makes up to 2 litres of gas, and a closed vessel can burst.
- **Do not put your face over the cup.** The gas stings in the nose. Open a window.
- **Not for food.** Nobody drinks what is in the cups. Wash the spoon and the cups before they go back to the kitchen.
- **The scale:** some pocket scales have a button battery in them, and a small child who swallows a button battery can be badly hurt within two hours [@poisoncontrolbattery2026]. So the lid of the battery stays closed, and after the lab the scale goes where no small child can reach it. If a child has swallowed one, call the emergency number at once, and do not make the child vomit.
- **Throw away:** pour each cup down the sink with water. Wipe up powder with a wet cloth.
- **In an eye:** rinse at once with running water, for at least 15 to 20 minutes, and take out contact lenses. Then call the poison centre [@poisoncontrol2026].
- **Under 14 years:** an adult stays at the table.
- **If something goes wrong, call the poison centre or the emergency number of your country.** Write the number here before you start: ______

:::

**On the table.** @fig:eqp-lab-setup has the things and their amounts. Take baking soda and not baking powder. The scale is a pocket scale that shows 0.01 g and carries 150 g, so a cup of glass is too heavy for it. Take a wide, light plastic cup of half a litre, and a light plate of plastic or card. You also need six pieces of paper and a card to wave with.

::: figure fig:eqp-lab-setup {fig=p2-01-lab-setup width=1}
Everything for the six cups, on one scale. The cup and the paper with the soda stand on the same plate, so the scale weighs both before and both after.
:::

**First, a cup with no soda.** Put 5.00 g of citric acid and 100 mL of water into the cup, stir until it is clear, and set it on the scale. Read the mass, wait 5 minutes and read again. The difference is water that went into the air. You take it off all your results. Then use the same cup as cup 1.

**One cup.**

1. Weigh 5.00 g of citric acid into the cup. Add 100 mL of water and stir until it is clear.
2. Fold a paper in the middle and weigh the soda on it. Write down the mass to 0.01 g. It need not be a round number.
3. Put the plate on the scale, and the cup and the paper on the plate. Nothing may touch the table or a wall. Write down the mass at the *start*. Let the phone film the number from now on.
4. Tip the soda into the cup in small portions, over half a minute. Wait when the foam comes past the middle of the cup. Lay the paper back on the plate, with the grains that stick to it.
5. When the foam is gone, lift the cup, swirl it for 10 seconds and put it back. Then wave the card over it for 10 seconds, and do not touch it.
6. Read the mass at the *end*, 5 minutes after the first portion. Read it again a minute later. If it still falls by more than 0.02 g, wait longer.

| Cup | Soda, g | Start, g | End, g | Loss, g | Promise, g | Your loss, g |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2.03 | 124.57 | 123.60 | 0.97 | 1.06 | |
| 2 | 3.98 | 126.74 | 124.75 | 1.99 | 2.09 | |
| 3 | 6.05 | 127.70 | 124.68 | 3.02 | 3.17 | |
| 4 | 8.01 | 129.56 | 126.30 | 3.26 | 3.44 | |
| 5 | 9.97 | 132.81 | 129.57 | 3.24 | 3.44 | |
| 6 | 6.02 | 128.21 | 125.20 | 3.01 | 3.15 | |

Start, end and loss are simulated. The program took the promise, kept 0.15 g of the gas in the water and added a random scatter of 0.04 g. Cup 6 repeats cup 3, and it tells you how large your own scatter is.

:::

## Why you wave the card {#sec:eqp-wave}

The foam is gone and the cup looks empty above the water. It is not. Carbon dioxide is heavier than air and stays in the cup like water in a bowl. The 0.4 L above the liquid weigh 0.24 g more than the air that was there before, and the scale shows it (@fig:eqp-lab-invisible-gas).

::: figure fig:eqp-lab-invisible-gas {fig=p2-01-lab-invisible-gas width=1}
Computed for a cup with 0.4 L above the water, at 25 °C and 1 bar. The scale weighs the gas until you wave it out.
:::

So read the number once before you wave and once after. You then have the mass of an invisible gas on your own kitchen table. It is not the whole mass of the gas in the cup, only what it weighs *more* than air.

## What you see, what the particles do, what the symbols say

**You see:** foam that climbs and falls, and a number that goes down. In cups 4 and 5 the foam does not last longer than in cup 3, and white powder can stay at the bottom until you swirl.

**The particles:** each citric acid can give three hydrogen ions. Each unit of baking soda takes one and becomes water and carbon dioxide. In the first cups the soda runs out and acid is left. In cups 4 and 5 it is the other way round, and more soda finds no more acid.

**The symbols:** you know them from @sec:one-number-runs-it. The loss is the mass of $\ce{CO2}$ at the largest $\xi$:
$$ \text{loss} = 3\,\xi_\mathrm{max}\,M(\mathrm{CO_2}), \qquad \xi_\mathrm{max} = \text{the smaller of } \tfrac{1}{3}\,n(\text{soda}) \text{ and } n(\text{acid}) $$ {#eq:eqp-lab-loss}

While the soda is the short one, 1 g of it takes 0.524 g out of the cup. With 5.00 g of acid the promise bends at 6.56 g of soda, and from there on it stays at 3.44 g.

## The analysis

1. **The graph.** Draw the promise first. Then put your six points on it, as in @fig:eqp-lab-loss-against-soda. Is there a bend? Where?
2. **The gap.** For each cup compute the loss less the promise, and plot it against the soda. Give the mean of the gaps and their scatter.
3. **Count the coefficient.** Fit a line to the cups 1, 2, 3 and 6. Take the mean of the cups 4 and 5. Where the line reaches this mean, soda and acid run out together. Divide the moles of soda there by the moles of acid. What do you get?

::: figure fig:eqp-lab-loss-against-soda {fig=p2-01-lab-loss-against-soda width=1}
The promise, and six simulated cups. The two dashed lines show what the cups would do if one unit of citric acid took two or four units of soda.
:::

**What the simulated set gives.** All the points lie under the promise, by 0.14 g on average, and each one is within 10 percent of it. The line of the first cups has the slope 0.51. It reaches the level of 3.25 g at 6.5 g of soda. That is 2.97 units of soda for one unit of acid. We made 4000 more sets with the same scatter, and this number spread by 0.04. So your cups can count the 3 of the equation, with a scale and a spoon.

**What your data rule out.** With a coefficient of 2 the loss would stop at 2.29 g, and with 4 it would go on to 4.58 g. A scatter of 0.04 g does not reach so far. What your data cannot show is that the third hydrogen ion of the acid goes over completely. Near the bend a part of the last ones stays on the acid, and by our estimate your cup 3 can lie up to 0.2 g lower than the others for this reason. Our small program leaves this out. Chapter 8 shows why.

**The gap is not a failure.** @fig:eqp-lab-residuals shows it large. A litre of water at 25 °C holds 0.034 mol of $\ce{CO2}$ when the gas above it is pure and has 1 bar; this follows from the Gibbs energies in a table [@wagman1968]. For 100 mL that is 0.15 g. If this is the reason for the gap, it must be the same in all cups, with much soda or with little. If your soda is not pure, the gap must grow with the soda.

::: figure fig:eqp-lab-residuals {fig=p2-01-lab-residuals width=1}
The loss less the promise, with bars of 0.04 g. Simulated.
:::

In our set the gap does seem to grow, from 0.09 g to 0.20 g. Would you believe it? The program put no such growth in. Six points with this scatter can look like a slope by chance. Only more cups can tell, and the cheapest one is a second cup with 10 g.

**Errors that a repeat does not show.** A scale that reads one percent low does so in each cup. Drops that jump out of the cup make each loss too large. Water goes into the air in each cup, and only the cup with no soda shows how much. Which of these can hide a part of the gap?

## It did not work?

These are the causes that we expect. No reader has sent a result yet.

- **The number goes on falling.** Powder lies at the bottom: swirl again. Or the scale drifts: put a coin on it and look after 5 minutes.
- **The loss stops at 3.1 g and not at 3.4 g.** Read the bag of the acid. "Monohydrate" means that each unit of citric acid carries one unit of water, $\ce{C6H8O7 * H2O}$. Then 5.00 g hold less acid, the level is 3.14 g, and the bend comes at 6.0 g of soda. Your scale has read the label for you.
- **The loss is much too small in all cups.** You may have baking powder. It has soda, but also starch and an acid of its own.

## Change one thing

- Take 2.5 g of acid. Draw the new promise before you do the cup.
- Take warm water of 40 °C. Does less gas stay behind? Water goes into the air faster too, so do the cup with no soda again.
- Read the film of cup 2 and of cup 5 every 10 seconds and draw both curves. Do they get to the end at the same time? What did you do differently with your hand?
