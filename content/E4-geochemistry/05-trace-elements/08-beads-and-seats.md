---
title: Guests and seats
---

**Not yet tested by a person.** We planned this game on paper and played it with a small program. Nobody has cut the slips yet, and no person with training in safety has reviewed the page.

## The question {#sec:ppm-game-question}

One atom decides by chance. It knows no formula and no coefficient. How can a rule come out when twenty of them choose, one after the other? You need only paper for this game, and nothing is heated or mixed.

A rock has forty squares, and all have the same mass. A part of the rock is melted. In a square of melt there is always a place for a guest. In the crystals only every fourth square has a seat, so $D = 1/4$. Each place is one slip of paper.

Before you begin, write down your guess. A tenth of the rock is melted, and twenty guests look for a place. How many of them end up in the melt? My guess: ______

::: lab lab:ppm-beads-and-seats (Twenty guests look for a place) {kind=activity kit=kitchen,models adult=true materials="paper 2 pieces, scissors 1 piece"}

**Before you start.** This takes about 40 minutes. You need two sheets of paper, blunt scissors and a pencil. Small slips can choke a small child, so no child under six years and no animal is in the room until all slips are put away. An adult cuts for a child. Cut at a table, sitting, and put the scissors away before the first draw.

**Help.** Call the emergency number at once when somebody chokes or cannot breathe. Write the number here before you begin: ____________.

1. Fold each sheet in half four times, open it, and cut along the folds. This makes 32 slips of the same size. Put three of them away. Write *melt* on 20 slips and *seat* on 9. Nobody may see from the back what stands on a slip.
2. **A tenth is melted.** Four squares are melt, and 36 are crystal. A quarter of 36 is 9. So take 4 slips *melt* and 9 slips *seat*. Mix them face down on the table.
3. The first guest draws one slip. Make a stroke in the table below, under *melt* or under *seat*. Put the slip back, face down, and mix again. The guests are a trace, so they never fill the seats.
4. Do this for twenty guests, and count.
5. **A fifth is melted.** Now 8 slips *melt* and 8 slips *seat*. Twenty guests again.
6. **Half is melted.** Now 20 slips *melt* and 5 slips *seat*. Twenty guests again.
7. Play all three once more. The second round is as good as the first, and the two will not be equal.
8. Count the slips. Are there 32, with the three that you put away? Then clean up. The slips go into the waste paper.

| Melted share | Slips *melt* | Slips *seat* | Guests in the melt, round 1 | Round 2 |
| :--- | ---: | ---: | ----------- | ----------- |
| 0.1 | 4 | 9 | | |
| 0.2 | 8 | 8 | | |
| 0.5 | 20 | 5 | | |

:::

::: figure fig:ppm-lab-guests {fig=e4-05-lab-guests-and-seats width=1}
The rock with a tenth of melt. Four squares are melt, and each has a place. Of the 36 crystal squares only nine have a seat. A guest takes one of these thirteen places by chance.
:::

## From counts to a formula {#sec:ppm-game-formula}

With 4 slips *melt* among 13, a guest gets into the melt with a chance of $4/13 = 0.31$. Of twenty guests this is 6 on the average. With 8 of 16 it is 10, and with 20 of 25 it is 16.

Now ask how *rich* the melt is. At a tenth of melt, 6.2 of 20 guests are 31 percent of the trace, in 10 percent of the rock. So the melt is 3.1 times as rich as the rock. @eq:ppm-batch says
$$ \frac{C}{C_0} = \frac{1}{\qty{0.25}{} + \qty{0.1}{}\times\qty{0.75}{}} = \qty{3.1}{} . $$
The same number. For the other two it is 2.5 and 1.6. The slips *are* the formula: the melt has $F$ places, the crystals have $D(1-F)$ places, and the melt gets its part $F/(F + D(1-F))$ of the guests.

| Melted share | Guests in the melt, mean | Usual scatter | How much richer | One simulated game |
| :--- | ---: | ---: | ---: | :--- |
| 0.1 | 6.2 | ± 2.1 | 3.1 | 6, 8, 12, 6, 5 |
| 0.2 | 10 | ± 2.2 | 2.5 | 9, 10, 11, 6, 5 |
| 0.5 | 16 | ± 1.8 | 1.6 | 15, 14, 12, 19, 18 |

Table: What to expect. The last column has five rounds of twenty guests each, simulated with a fixed start of the dice of the computer.

Look at the last column. One round with a tenth of melt gave 12 guests, twice the mean. With twenty guests such things happen. In one gram of basalt there are $10^{17}$ cerium atoms, and there the scatter is far too small to see. *A coefficient is the mean of a huge game.*

## Where the game lies {#sec:ppm-game-limits}

Here a guest draws once and stays. In a real rock an ion leaves its seat again and again, and the shares are what remains when as many come as go. The game also has only one kind of seat, and either a guest fits or it does not. A real seat may fit a little, and this makes $D$ a number between.

Try your own rule. Nine guests of twenty may be europium. For them, half of the crystal squares have a seat. Which mineral have you put into the rock?
