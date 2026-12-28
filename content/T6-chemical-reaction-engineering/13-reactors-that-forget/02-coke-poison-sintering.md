---
title: Coke, poison, sintering
---

A catalyst comes out of an unchanged reaction unchanged. So the textbooks say, and for one reaction it is true. But the grain sits in a hot stream for years. *What can happen to a place on a metal in that time?* It can be covered, it can be taken, or it can disappear. These are the three deaths.

## Coke: buried {#sec:fgt-coke}

Many reactions of carbon compounds have a small side road. Here and there a molecule loses too much hydrogen. It joins with its neighbours, loses more, and at last a black solid lies on the grain, rich in carbon. This is *coke*. It is nothing foreign. *It is made by the reaction itself, on the same places that do the work.*

::: figure fig:fgt-coke {fig=t6-13-coke width=1}
A pore with metal on its walls, fresh, after some time, and late. At first single places are covered. Later the mouth is closed, and the places behind it are healthy but cut off. A drawing, not to scale.
:::

Coke harms in two ways (@fig:fgt-coke). At first it covers places. Later it stops up the mouth of a pore. Then all places behind the plug are lost at one stroke, although nothing sits on them.

How fast this goes is a matter of the reaction. In the cracking of oil it takes about a minute. In the reactors that make petrol burn better, the review of Argyle and Bartholomew gives 0.01 to 0.5 years [@argyle2015].

And coke can be taken away. It burns. With a gas that has a little oxygen, the plant turns the coke into carbon dioxide, and the places are free again. But burning gives heat, and it happens where the metal is. If too much oxygen comes at once, the grain gets hotter than it ever was at work. Then the cure brings the third death, and this one has no cure. So a plant begins with little oxygen, and it watches the temperature in the bed.

## Poison: taken {#sec:fgt-poison}

The second death comes from outside, with the feed.

::: definition def:fgt-catalyst-poison (Catalyst poison) {lean="none: a definition"}
A **catalyst poison** is a substance that holds on to the working places of a catalyst so strongly that the reacting molecules cannot take them. It needs only traces, because it stays while the feed passes by.
:::

::: figure fig:fgt-poison {fig=t6-13-poison width=1}
A surface with ten working places. On the left molecules come, react and leave. On the right six of the places hold an atom of sulfur, and it does not leave.
:::

The word has nothing to do with poison for people. Some poisons of catalysts harm us too, and others do not. Each metal has its own list (@sec:hab-poisons).

The best studied case is sulfur on nickel. At 450 °C a gas with 1 to 10 molecules of hydrogen sulfide in a *thousand million* is enough to cover half of the surface. With a hundred times as much nearly all of it is covered [@argyle2015]. And it practically never comes off. So a plant with nickel has to clean its gas to less than 0.1 in a million, if the catalyst is to live for one or two years.

Everybody could see another case at the petrol station. Lead compounds were once added to petrol. When cars got a catalyst in the exhaust, the lead covered it and ruined it [@wikipediacatalystpoisoning2026]. *So the cars with a catalyst needed petrol without lead.* The lead also harmed children, and that story stands in Volume E2.

How can so little do so much? Count.

A cubic metre of gas at 1 bar and 450 °C has 17 mol of molecules in it. If one in ten million is a poison, that is $1.7\times10^{-6}$ mol, next to nothing. But the bed sees 1,000 m³ in each hour, day and night. In a year this makes 15 mol, and each molecule of it stays. If the bed has 30 mol of working places, half of them are taken. *The feed passes, and the poison collects.* (Flow and places are invented.)

## Sintering: melted together {#sec:fgt-sintering}

The third death needs no other substance. It needs heat and time.

The metal sits on the grain as tiny pieces, a few millionths of a millimetre across. Small pieces have much surface. They also have a reason to become large, for an atom at a surface is held by fewer neighbours. When it is warm enough, the atoms begin to move. Then two pieces that touch become one, and single atoms wander from the small pieces to the large ones [@yin2021]. This is *sintering*.

::: figure fig:fgt-sintering {fig=t6-13-sintering width=1}
Twenty-seven small balls of metal and the one ball that has the same metal in it. It is three times as wide, and it has a third of the surface.
:::

@fig:fgt-sintering shows the price. Twenty-seven balls of 2 nm have the same metal as one of 6 nm. The surface falls to a third. *Not one atom was lost, and two thirds of the work is gone.*

When is it warm enough? An old rule of thumb uses half of the melting temperature, in kelvin. From there on the atoms inside a solid move noticeably. At the surface they already move from about a third on.

| metal | melts at | half of it | in °C |
| :--- | --: | --: | --: |
| copper | 1,356 K | 678 K | 405 |
| nickel | 1,725 K | 863 K | 590 |
| iron | 1,808 K | 904 K | 631 |
| platinum | 2,028 K | 1,014 K | 741 |

<!-- chb:allow H003 one table: melting temperatures as they stand in the review -->

(Melting temperatures as in the review [@argyle2015].) So a catalyst with copper can stand less heat than one with platinum. Small pieces move earlier than the rule says.

What helps? *Distance.* A group in China put platinum pieces on carbon, close together in one sample and far apart in another. Both worked for 500 minutes at 500 °C in the same reaction. The close ones lost 43 percent of their activity, the far ones less than 7 percent. About 30 nm of space between the pieces was enough to keep them apart, even at 900 °C [@yin2021]. The grain that carries the metal has a second duty here. It holds the pieces away from each other.

## Where did it die? {#sec:fgt-where}

A poison that sticks at once has a special way of killing. It takes the first places it meets. Those are at the entrance of the bed. When they are full, it goes on to the next ones.

::: figure fig:fgt-poison-front {fig=t6-13-poison-front width=1}
A bed with a sticky poison in the feed, on four days. The dead part grows from the entrance. Below stands the conversion. A model: $k\tau$ = 3.0 at the start, and the bed is full of poison after 400 days.
:::

So there is no evenly tired bed. There is a dead part and a fresh part, with a *front* between them (@fig:fgt-poison-front). The work is done by what is left. If the bed is full after 400 days, a share of $1 - t/400$ is alive at time $t$, and $X = 1 - e^{-3.0(1 - t/400)}$. This gives 0.950 at the start, then 0.895 on day 100, 0.777 on day 200 and 0.528 on day 300. On day 400 it is zero.

Compare it with the curve of a bed that fades everywhere. That one fell fast and then ever slower. This one falls slowly and then ever faster. *A plant with a poison front looks healthy until shortly before the end.*

You can even predict the day. One needs two numbers: how much poison a kilogram of grains can hold, and how much comes in each day. A bed of 1,000 kg that can hold 20 g on each kilogram has room for 20 kg. If 50 g come each day, it lasts for 400 days. (Invented numbers.)

The same picture repeats in each single bead. If the poison is caught at once, the outer shell of the bead dies first. Then the reacting gas must first wander through a dead layer. When the reaction is fast, this costs far more than the share of the places. Say the shell takes a tenth of the depth. In a slow reaction, one tenth of the work is lost. In a fast one, with a Thiele modulus of 10, it is one half: before, the reach was a tenth of the depth, and now a dead layer as thick as the reach lies in front of it. You compute this in @exr:fgt-dead-shell.

::: figure fig:fgt-profile-tells {fig=t6-13-profile-tells width=1}
Three beds, each cut into ten pieces after a year, and the activity of each piece. The gas flows from left to right. Model curves with invented numbers.
:::

This is why an engineer who opens a dead bed takes grains from many heights (@fig:fgt-profile-tells). The *pattern* names the murderer.

- Worst at the entrance, with a sharp edge: something in the feed is caught there. *Poison.*
- Worst at the hottest place: *sintering*. In a tube that gives off heat, this is near the hot spot in the bed (@def:bds-hot-spot).
- Coke is found where its parent is. If the feed makes it, there is most at the entrance. If the product makes it, there is most at the exit.

And back to the eggshell. In @sec:pel-eggshell we put the metal only in the outer skin of the bead, because the inside had nothing to do. If the feed brings a poison, the skin dies first. Then it is better to hide the metal a little deeper, like the yolk of an egg. The empty shell in front catches the poison. *You pay with a longer way, and you buy years.*

## A full bed hides its death {#sec:fgt-hidden}

In 2026 a group in Korea and Japan ran a bed for 200 hours in which carbon dioxide and hydrogen become longer molecules. At the exit hardly anything changed. If they had looked only there, they would have written "stable for 200 hours".

But they also ran beds with less catalyst, down to a tenth, and so they saw what each slice does. In 200 hours the share of the first tenth in the conversion fell from 46 to 20 percent. The share of the lower half rose from 7 to 23 percent [@yoon2026]. *The front was dying, and the back did its work.* This is the reserve of @ex:fgt-a-hundred-days, seen in a real bed.

## Three deaths, side by side {#sec:fgt-side-by-side}

| | coke | poison | sintering |
| :--- | :--- | :--- | :--- |
| what happens to a place | covered, or cut off | taken | gone |
| where it comes from | the reaction itself | traces in the feed | heat |
| how fast | seconds to a year | months, or one bad day | years, faster when hot |
| can it be cured? | yes, by burning | seldom | hardly |
| what prevents it | another feed, more hydrogen, other pores | cleaning the feed | lower temperature, distance |

There are smaller deaths too. Grains rub each other to dust, steam changes the solid that carries the metal, and rust from the pipes settles on the bed. The review counts six ways in all [@argyle2015].

::: figure fig:fgt-check-which-death {fig=t6-13-check-which-death width=1}
Conversion of three plants, U, V and W, over a year. All are invented, and one of them had a visit in the middle of the year.
:::

::: check chk:coke-poison-sintering
1. Look at @fig:fgt-check-which-death. In plant V somebody passed a gas with a little air through the bed for two days. Which death did it have? Say why the other two do not fit.
2. Eight balls of metal become one. By what factor does the diameter grow, and what share of the surface is left?
3. One bed is dead at the entrance and healthy at the exit. A second one is a little tired everywhere. Both give 90 percent today. Which one do you worry about?
:::
