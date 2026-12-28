---
title: Again and Again
---

A bottle that you can bring back ten times is worth ten bottles. Everybody knows this. But hardly anybody knows how much an eleventh time is worth, or where the bottle is lost in the end. For a solvent both can be computed, and the result is a small surprise.

## Ten turns for one kilogram {#sec:svt-ten-turns}

A solvent leaves a process as it came, only dirty. So one can clean it and use it again. Chemists have done this for profit since the late 1930s, long before anybody spoke of green chemistry [@aboagye2021]. Most of the time they boil the liquid away from the dirt and catch the vapour. T1 has the word for the way back, a recycle (@def:rec-recycle).

::: definition def:svt-solvent-recovery (Solvent recovery) {lean="none: a definition, with nothing to prove"}
**Solvent recovery** is the way in which a used solvent is cleaned and goes into the next batch. The share that comes back is
$$ r = \frac{\text{solvent that is ready for the next batch}}{\text{solvent that went into this batch}}. $$ {#eq:svt-share-back}
The rest, $1 - r$, is lost and must be bought.
:::

::: figure fig:svt-ten-turns {fig=t3-04-ten-turns width=1}
One kilogram at 90 percent. In each turn a tenth of what is left goes on the heap. After ten turns a third of it still works.
:::

Follow one kilogram. In the first turn all of it works. In the second turn 0.9 kg of it work, in the third 0.81 kg. It gets less and less, but it never quite ends. How much work does it do in all?

::: theorem thm:svt-turns (Turns of a solvent) {lean="none: the sum of a geometric series, shown in the text"}
When the share $r$ comes back each time and is as good as new, one kilogram of solvent does the work of
$$ N = 1 + r + r^2 + r^3 + \ldots = \frac{1}{1 - r} $$ {#eq:svt-turns}
kilograms, until nothing is left of it.
:::

There is a way to see this without a series. Look at a plant that runs quietly from month to month. In each turn it has $m$ kilograms in its vessels. In each turn it loses $(1 - r)m$, and it buys exactly this much. So for each kilogram that it *buys*, $1/(1-r)$ kilograms *work*. Two ways, one result.

::: example ex:svt-turns (From two turns to a hundred)
How often does a kilogram work at 50, 80, 90, 95 and 99 percent?

*The sum.* $1/0.50 = 2$. Then $1/0.20 = 5$, $1/0.10 = 10$, $1/0.05 = 20$ and $1/0.01 = 100$.

*Look back.* Going from 50 to 80 percent, a step of 30 points, gives three more turns. Going from 95 to 99, a step of 4 points, gives 80 more. The curve looks flat for a long time and then goes up like a wall.
:::

::: figure fig:svt-turns-against-return {fig=t3-04-svt-turns-against-return width=1 interactive=svt-turns-against-return}
Turns against the share that comes back. On the screen you move the share and see the turns and the purchase.
:::

The theorem has a condition, and it is easy to read over it: *as good as new*. Real solvents pick up things that no still takes out. If the liquid gets a little worse each time, one must throw it away earlier, and the number of turns is smaller. You compute this in @exr:svt-quality-falls.

## Look at the loss {#sec:svt-look-at-the-loss}

Now to your guess. The return went from 90 to 95 percent. That sounds like 5 percent. But the plant does not buy what comes back. It buys what is *lost*, and the loss went from 10 to 5.

So the purchase falls to one half.

::: figure fig:svt-purchase {fig=t3-04-purchase-halves width=1}
What a plant must buy when 100 kg go into each batch. A step of five points at the top halves the bar.
:::

This is the main idea of the section, and it works for many other things: *when you save, look at what is left to lose, and not at what you already have.* A power station and a bank account follow the same rule.

It also tells you something about words. "We recycle 90 percent" and "we recycle 95 percent" sound nearly the same. In lorries that come to the gate, one is twice the other. How far can one get? In one published case the first laboratory road to a medicine took 1300 litres of solvent for one kilogram. The road of the plant takes 7 litres, with the solvent brought back [@welton2015]. Two things did this together, less liquid in each step and more of it coming back.

## Where the tenth is lost {#sec:svt-where-lost}

Nobody loses a tenth on purpose. It goes in small portions, at different doors.

::: figure fig:svt-where-it-goes {fig=t3-04-where-it-goes width=1}
An invented loop with 100 kg in each turn. Ten kilograms leave through four doors, and each door needs another repair.
:::

- **Into the air:** every time a vessel is opened, vapour leaves. These grams are breathed by people, so they count twice, once in this account and once in Chapter 2.
- **With the product:** the last wet film on the crystals is hard to win back. It goes when the product is dried.
- **With the waste water:** ethanol and acetone mix with water in any ratio. Whoever washes a wet product with water makes a mixture, and it costs much heat to take it apart again. For some pairs a simple still cannot do it at all (@def:dst-azeotrope).
- **In the bottom of the still:** the dirt must stay behind in something, and this something is solvent.

The last point has a lesson in it. The dirt needs a way *out*. A plant that brings back 100 percent of its solvent also brings back 100 percent of what is dissolved in it. T1 calls the way out a purge (@def:rec-purge). So the last percent is not always laziness. It can be the drain of the whole loop.

And a blend? It dissolved our solid so well in @sec:svt-blend. But two liquids do not leave the loop in equal shares. The lighter one flies off faster, and after some turns the mixture in the tank is a different one. Then somebody must measure it and add the part that is missing. This is why plants like to work with one liquid, even if a blend would be better in the flask.

## Heat for each turn {#sec:svt-heat-for-a-turn}

"Recovered" does not mean "for nothing". To bring a liquid back by boiling, one must boil it. How much heat is this?

::: figure fig:svt-heat-to-boil {fig=t3-04-heat-to-boil width=1}
Heat to turn one kilogram of six liquids into vapour at their boiling points. Water needs more than twice as much as the next one.
:::

Six liquids, and water stands out like a tower. Its molecules hold each other by hydrogen bonds, and it has many molecules in one kilogram. This is the third number of the map again (@ex:svt-heat-and-place), now as a bill. Ethanol takes 0.84 MJ, which is 37 percent of the 2.26 MJ of water.

These numbers are the smallest part of the truth. A real still heats the liquid first, sends a part of it back down the column, and loses heat through its walls. It takes more, often some times more. On the other side it can use the heat of the vapour again. Chapter 6 opens this account.

## Burn it or bring it back? {#sec:svt-burn-or-back}

A used solvent also has a heat of burning. So a firm has two ways. It can burn the old liquid, use the heat, and buy new. Or it can bring the old one back and buy only what is missing. Which way needs less energy?

::: figure fig:svt-burn-or-back {fig=t3-04-burn-or-bring-back width=1}
One used kilogram and two ways, for two invented solvents. For A it is better to bring it back, for B it is better to burn it.
:::

::: example ex:svt-burn-or-back (Two solvents, two answers)
Solvent A costs 60 MJ to make and gives 20 MJ when it burns. A still brings 95 percent back and takes 5 MJ. Solvent B costs 15 MJ to make and gives 10 MJ. It is hard to separate: the still takes 12 MJ and brings only 90 percent back. All numbers are for one kilogram, and all are invented.

*Solvent A.* Burn and buy new: $60 - 20 = 40$ MJ. Bring back: $5 + 0.05 \times 60 = 8$ MJ. Bringing it back wins by far.

*Solvent B.* Burn and buy new: $15 - 10 = 5$ MJ. Bring back: $12 + 0.10 \times 15 = 13.5$ MJ. Here the fire wins.

*Look back.* The answer hangs on the energy that is hidden in a *new* kilogram. A review comes to the same rule from real plants: when making the solvent is a small burden, burning it with use of the heat may be best, and when it is a large one, bringing it back is usually best [@welton2015]. Our account counts energy only. The carbon dioxide of the fire stands in Chapter 10, and there the line of the account must be drawn anew.
:::

::: figure fig:svt-check-loop {fig=t3-04-check-loop-account width=1}
The account of one month in an invented plant. One number is missing.
:::

::: check chk:svt-loop (Check yourself)
1. In @fig:svt-check-loop, how much solvent left through the door with the question mark? Which door would you look at first, and why?
2. What is the share that comes back in this plant, and how many turns does a kilogram do?
3. The plant closes one door completely, the one of the air. How much less must it buy?
4. A salesman offers a machine that brings the return from 98 to 99 percent. "Only one percent," says the director. What do you answer?
:::
