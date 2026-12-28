---
title: A tank with cells
---

A catalyst that dies is bad enough. Now take one that *grows*. A yeast cell eats sugar, and it makes alcohol, or a vitamin, or a protein. It also makes a second yeast cell. So the catalyst is a product of the reaction. Where it stays, there will be more of it. Where it is carried off, there is less.

## A tank that never gets old {#sec:fgt-never-old}

Let cells grow in a closed vessel. They double and double, until the food is gone or the vessel is full of waste. After a day or two all is over. Whoever wants to study growing cells must begin again each week.

In 1950 Aaron Novick and Leo Szilard described a way out, in a paper of two pages [@wikipediachemostat2026]. Let fresh food run in all the time, and let as much run out.

::: definition def:fgt-chemostat (Chemostat) {lean="none: a definition"}
A **chemostat** is a stirred tank with growing cells. Fresh food flows in, and the mixture of liquid and cells flows out equally fast. The flow divided by the volume of the liquid is the *dilution rate*:
$$ D_\mathrm{dil} = \frac{q}{V} = \frac{1}{\tau} . $$
It says which part of the content is replaced in one hour, and its unit is 1/h.
:::

::: figure fig:fgt-tank-of-cells {fig=t6-13-tank-of-cells width=1}
A chemostat as a model, not to scale. Food flows in, cells and leftover food flow out. The two processes that decide are drawn at the side: growth adds cells, and the outflow takes them away.
:::

It is the good old stirred tank, and $D_\mathrm{dil}$ is the space time upside down. Why a new name? Because people who grow cells think of growth, and growth is measured in 1/h, too. The two numbers want to be compared.

## Growing against being carried off {#sec:fgt-stay-or-go}

*Predict first.* You had a question on the opening page. Cells double in an hour and a half, and a third of the tank is replaced in each hour.

Cells that double in 1.5 h have a growth rate of $\mu = \ln 2/1.5 = 0.46$ 1/h. The outflow takes $0.33$ 1/h. Growth is ahead, so the cells stay. In fact they become more and more. But this cannot go on for ever, and what stops it is the food. More cells eat more, the food gets scarce, and they grow more slowly. When $\mu$ has fallen to 0.33, their number stays the same.

So the second answer was right, "they grow faster than they are carried off". And the third one describes what happens in the end, though at another number than at the start.

*This is the whole idea of the chemostat.* Write the account of the cells, with $c_\mathrm{X}$ for grams of cells in a litre. Growth brings $\mu\,c_\mathrm{X}$, the outflow takes $D_\mathrm{dil}\,c_\mathrm{X}$, and the feed brings none:
$$ \frac{\mathrm{d}c_\mathrm{X}}{\mathrm{d}t} = (\mu - D_\mathrm{dil})\,c_\mathrm{X} . $$ {#eq:fgt-cells}

In a steady tank the left side is zero. Either there are no cells, or
$$ \mu = D_\mathrm{dil} . $$ {#eq:fgt-growth-is-flow}

Read this slowly, for it is odd. *The cells grow as fast as the tap tells them to.* You do not ask them how fast they like to grow. You set the flow. If they grow faster than that, they become more, eat the food down and slow down. If they grow more slowly, some are carried off, there is more food for the rest, and they speed up. The tank finds its balance by itself.

What it needs is a law that ties growth to food.

::: figure fig:fgt-growth-and-dilution {fig=t6-13-growth-and-dilution width=1}
The growth rate against the food that is left in the tank. The level line is the dilution rate. Where the two meet the tank is steady. For a line above the curve there is no meeting point.
:::

With little food, growth goes in step with the food. With much food it runs into a ceiling, because the cell cannot work any faster. A simple curve that does this is
$$ \mu = \frac{\mu_\mathrm{max}\,c_\mathrm{S}}{K_\mathrm{S} + c_\mathrm{S}} , $$ {#eq:fgt-monod}
with $c_\mathrm{S}$ for the food, $\mu_\mathrm{max}$ for the ceiling and $K_\mathrm{S}$ for the food at half of the ceiling. It carries the name of Monod. Its form is that of an enzyme that gets full (@def:hid-saturation). But here it is a curve that fits, and it does not follow from a mechanism [@wikipediamonodequation2026].

## What is left, and how many are there? {#sec:fgt-steady-cells}

::: derivation der:fgt-steady-cells (Food and cells in the steady tank) {lean="none: a balance over a tank with a fitted growth curve"}
*What we want.* The food $c_\mathrm{S}$ and the cells $c_\mathrm{X}$ for a given flow.

*The food.* In the steady tank $\mu = D_\mathrm{dil}$. Put this into @eq:fgt-monod and solve for the food:
$$ c_\mathrm{S} = \frac{K_\mathrm{S}\,D_\mathrm{dil}}{\mu_\mathrm{max} - D_\mathrm{dil}} . $$ {#eq:fgt-food}

*The cells.* The food that disappeared became cells. From each gram of it come $Y_\mathrm{X}$ grams of cells, the *yield*. With $c_\mathrm{F}$ in the feed,
$$ c_\mathrm{X} = Y_\mathrm{X}\,(c_\mathrm{F} - c_\mathrm{S}) . $$ {#eq:fgt-crowd}

*Test the ends.* For a tiny flow $c_\mathrm{S}$ goes to zero, and all food becomes cells. When $D_\mathrm{dil}$ comes close to $\mu_\mathrm{max}$, the food rises without limit. But it cannot rise above $c_\mathrm{F}$. When it gets there, $c_\mathrm{X} = 0$, and the formula ends. $\square$
:::

There is a surprise in @eq:fgt-food. The richness of the feed, $c_\mathrm{F}$, is not in it. Feed the tank with soup twice as rich, and the food left over is the same as before. There are twice as many cells to eat it.

::: definition def:fgt-washout (Washout) {lean="none: a definition"}
**Washout** is the state of a flowing tank from which all cells have been carried off. It comes when the dilution rate is higher than the growth rate that the feed allows, that is above
$$ D_\mathrm{last} = \frac{\mu_\mathrm{max}\,c_\mathrm{F}}{K_\mathrm{S} + c_\mathrm{F}} . $$ {#eq:fgt-last-flow}
:::

::: example ex:fgt-last-flow (The last flow)
*The question.* Our invented cells have $\mu_\mathrm{max} = \qty{0.50}{h^{-1}}$ and $K_\mathrm{S} = \qty{0.10}{g/L}$. The feed has 10 g/L of food, and half of what is eaten becomes cells. At which flow is the tank washed out? What does it hold at 0.30 and at 0.45 1/h?

*The last flow.* $D_\mathrm{last} = 0.50\times10/10.1 = \qty{0.495}{h^{-1}}$.

*At 0.30 1/h.* $c_\mathrm{S} = 0.10\times0.30/0.20 = \qty{0.15}{g/L}$, and $c_\mathrm{X} = 0.5\times(10 - 0.15) = \qty{4.93}{g/L}$.

*At 0.45 1/h.* $c_\mathrm{S} = 0.10\times0.45/0.05 = \qty{0.90}{g/L}$, and $c_\mathrm{X} = \qty{4.55}{g/L}$.

*Look back.* From 0.30 to 0.45 the flow has grown by half, and one sees hardly a difference: 4.93 or 4.55. The next tenth is the end of the tank. *There is no warning in the number of cells.* The leftover food gives one, for it rose sixfold.
:::

::: figure fig:fgt-cells-against-flow {fig=t6-13-cells-against-flow width=1}
Cells and leftover food in the steady tank, against the dilution rate. The curve of the cells is flat for a long way, and then it falls off a cliff at 0.495 1/h. A model with invented numbers.
:::

## Turn up the flow {#sec:fgt-turn-up}

What does the fall look like in time? Let the tank run at 0.45 1/h with its 4.55 g/L of cells. Now turn the tap to 0.55.

::: figure fig:fgt-turn-up-the-flow {fig=t6-13-turn-up-the-flow width=1 interactive=fgt-turn-up-the-flow}
The cells in the tank after the flow was turned up, for three new flows. On screen a slider sets the new flow, from 0.30 to 0.90 1/h. The model has the numbers of @ex:fgt-last-flow.
:::

After 8 hours 2.6 g/L are left, after a day 1.0, after two days 0.28 and after four days 0.02 (@fig:fgt-turn-up-the-flow). It goes slowly, because the cells still grow at nearly 0.5 1/h, and the flow takes only a little more than that. The difference, about 0.05 1/h, is what empties the tank. With 0.60 instead of 0.55 it goes about twice as fast.

This makes washout a mean fault. The change was made on Monday, and the tank is empty on Friday. By then nobody remembers who touched the tap.

And turning it back does not help at once. A tank with no cell in it stays empty. The state without cells is steady at each flow, since cells come only from cells. *The same tank, the same tap, and two answers.* You know this from the hot tank of @sec:hys-three-crossings. Here the way back leads only over new cells from outside.

## The most stands at the edge {#sec:fgt-edge}

Which flow gives the most cells in an hour? Each litre of tank gives $D_\mathrm{dil}\,c_\mathrm{X}$.

::: figure fig:fgt-most-stands-at-the-edge {fig=t6-13-most-stands-at-the-edge width=1}
Cells made in each hour and litre of tank, against the dilution rate. The top is at 0.450 1/h, and the end is at 0.495. A model.
:::

| $D_\mathrm{dil}$, 1/h | $c_\mathrm{S}$, g/L | $c_\mathrm{X}$, g/L | made, g/(L h) |
| --: | --: | --: | --: |
| 0.10 | 0.03 | 4.99 | 0.50 |
| 0.20 | 0.07 | 4.97 | 0.99 |
| 0.30 | 0.15 | 4.93 | 1.48 |
| 0.40 | 0.40 | 4.80 | 1.92 |
| 0.45 | 0.90 | 4.55 | 2.05 |
| 0.48 | 2.40 | 3.80 | 1.82 |
| 0.49 | 4.90 | 2.55 | 1.25 |

As long as the number of cells hardly changes, twice the flow gives twice the product. So the output climbs in a straight line. It climbs almost up to the cliff, and there it breaks off (@fig:fgt-most-stands-at-the-edge). *The best point lies nine percent below the point where all is lost.*

Nobody runs a tank there. A pump that delivers a tenth more, a night that is a little cold for the cells, and the tank is empty by the end of the week. At 0.40 you get 94 percent of the best output, and the flow could still rise by nearly a quarter before the tank is lost. It is the same lesson as with the hot tank in Chapter 5: *the richest place is beside the edge, so give a little away.*

## Air and heat {#sec:fgt-air-and-heat}

The food is not the only thing that must reach the cells. Many of them burn it, and for this they need oxygen. In @sec:bub-tender-cells you saw that one litre of water holds hardly any.

Take our 4.55 g/L of cells, and let them breathe as fast as growing yeast did in a study, 256 mg of oxygen for each gram and hour [@kirk2013]. A litre of the tank then uses 0.32 mg in each *second*. The water holds about 8 mg, enough for 25 seconds. So air must be blown in all the time. To keep 2 mg/L in the water, $k_\mathrm{m}a$ has to be at least $0.32/(8.3 - 2) = \qty{0.05}{s^{-1}}$. *Often it is this number, and not the food, that says how many cells a litre can carry.*

What burns gives heat. For sugar it is about 470 kJ for each mole of oxygen (from the heat of @sec:gib-muscle). Our litre gives off nearly 5 W. In a bottle of one litre that is nothing, for the air of the room takes it away. In a tank of 100 m³ it is 470 kW. The volume grew by a hundred thousand, and the wall only by about two thousand. Each square metre of it would have to carry some 4 kW. So a large tank with cells has cooling pipes inside. *A small vessel worries about food, and a large one about air and heat.*

## Two more things a flowing tank can do {#sec:fgt-two-more}

*It keeps the cells back.* If a filter holds the cells and lets the liquid pass, or if they sit on grains, then they are no longer carried off. The flow can go far above $D_\mathrm{last}$. Works that clean waste water do it in this way. They let the cells settle, and they put a part of them back.

*It chooses.* Suppose a second kind of cell falls into the tank. Which one stays? The one that can still grow with the food that the other one leaves. After a while the first kind has too little to keep up with the flow, and it is washed out. So a chemostat that runs for months is a race without a finish line. Biologists use it to watch evolution. A plant fears it, because the winner is seldom the one that makes the product.

::: figure fig:fgt-check-stay-or-go {fig=t6-13-check-stay-or-go width=1}
Three tanks with the numbers of their cells and of their feed. All are invented.
:::

::: check chk:a-tank-with-cells
1. In which of the three tanks of @fig:fgt-check-stay-or-go do the cells stay? One of them looks safe and is not.
2. The cells of a steady tank double every 3 hours. How large is the dilution rate?
3. You make the feed twice as rich. What happens to the number of cells, and what happens to the leftover food?
:::
