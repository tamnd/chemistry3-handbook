---
title: A tray is not a stage
---

On paper vapour and liquid stay together until they agree. On a real tray a bubble needs less than a second to climb through a few centimetres of liquid. Is that enough?

## Inside one floor {#sec:dst-real-tray}

::: figure fig:dst-real-tray {fig=t2-09-real-tray width=1}
One tray, cut open. Liquid comes down the channel on the left, runs across the plate and falls over the small wall on the right. Vapour comes through the holes and makes a layer of froth. A few drops fly up. The drawing has no scale.
:::

Look at @fig:dst-real-tray. The vapour that comes from below is broken into bubbles. Molecules of B go from the bubble into the liquid, and molecules of A go the other way. That takes time, because they must walk (@sec:eqs-how-long). When the bubble breaks at the surface, it has come a part of the way. It is richer than below, and not as rich as the curve allows.

So a tray does less than a stage. We give the part a number.

::: definition def:dst-stage-efficiency (Stage efficiency) {lean="none: a ratio of two counts"}
The **stage efficiency** of a part of a column is the number of equilibrium stages that this part is worth, divided by the number of trays that stand in it.
:::

One can also ask a single tray: how much of the way to the curve did the vapour go? This is the *efficiency of one tray*. If the vapour comes with $y_{n+1}$, leaves with $y_n$, and the curve asks for $y_n^*$, it is $(y_n - y_{n+1})/(y_n^* - y_{n+1})$. On the diagram the steps then stop before they reach the curve (@fig:dst-real-steps).

::: figure fig:dst-real-steps {fig=t2-09-real-steps width=1}
The same column with trays that go 60 percent of the way. The broken curve is where the steps end now. Above the boiler there are 18.2 such trays. The lowest step is the boiler, and it is a whole stage. Computed for $R = 1.65$.
:::

::: example ex:dst-trays (How many trays do we order?)
Our column needs 11.7 stages. Trays do 60 percent of a stage. This number is a round one of ours, because we have measured no tower.

The boiler is a stage by itself. There the liquid and the vapour stay together for a long time. So $11.7 - 1 = 10.7$ stages must stand in the shell. With 60 percent that is $10.7/0.60 = 17.8$. So we need **18 trays**.

*Look back.* The finer way, tray by tray on the diagram, gives 18.2, and then you would order 19. The two ways differ a little, because the length of a step is not the same everywhere. Neither of them knows the 60 percent to better than some percent. So a designer adds a few trays, and nobody calls that waste.
:::

## Too little and too much {#sec:dst-weep-flood}

The number 60 percent holds only as long as the tray works as it should. It has two enemies (@fig:dst-weep-and-flood).

::: figure fig:dst-weep-and-flood {fig=t2-09-weep-and-flood width=1}
The same tray with too little vapour, with enough, and with too much. On the left the liquid rains through the holes. On the right the froth reaches the next floor and the channel fills up.
:::

*Too little vapour.* Nothing holds the liquid up over the holes any more. It drips through and does not run across the tray. People say that the tray *weeps*. The liquid has hardly met the vapour, and the stage is lost.

*Too much vapour.* It tears drops from the froth and carries them to the next floor. There a liquid from below mixes with a better one, and work is undone. With still more vapour the liquid cannot get down the channel. It piles up from floor to floor. The tower *floods*. This is what the highest speed of @sec:dst-width protects against.

So a tower has a range in which it works. If a plant wants half as much product for a month, it does not turn the heat to a half without a look at the lower limit. A tower at a third of its flow can make a *worse* product than at full flow, and that surprises people.

How do the people outside see a flood? They read the pressure at the top and at the bottom. Liquid that piles up is heavy, so the difference grows. A flood is a case for the people who run the plant and for their rules. What can go wrong with a tower that is filled too high is a subject of Volume T1.

## Tender things need thin air {#sec:dst-vacuum}

Some substances fall apart before they boil. Heavy oil is an example, and many large molecules of living things are, too. What can one do? Boil them at a lower temperature. For this the pressure must be lower (@fig:dst-vacuum-for-tender-things).

::: figure fig:dst-vacuum-for-tender-things {fig=t2-09-vacuum-for-tender-things width=1}
The boiling points of benzene and toluene against the pressure, computed from their vapour pressures. At a tenth of a bar both boil more than 60 K lower than at one bar.
:::

At 1.013 bar our feed of half and half boils at 92 °C. At 0.1 bar it boils at 29 °C. And there is a present: $\alpha$ grows from 2.5 to 3.3, because the two vapour pressures differ more at a low temperature. So one needs fewer stages.

*Why does not every column run like this?* Count the vapour. The same number of moles takes 8.4 times the volume. It may go 2.9 times as fast, because it is so thin (@eq:dst-souders). What remains is an area that is 2.9 times as large, and a tower that is 1.7 times as wide.

And there is a second price. On each tray stand some centimetres of liquid, and the vapour must push through them. Take 5 cm, a round number, and a density of 800 kg/m³. That is 390 Pa for one tray and 7 kPa for 18 trays. At one bar nobody sees this. But at a tenth of a bar, which is 10 kPa, the bottom has 1.7 times the pressure of the top. The lower half is not in the vacuum that you paid for.

So for low pressures one takes the trays out and fills the tower with rings or with folded sheets of metal. The liquid runs down as a thin film, and the vapour finds a free way. How to count in such a tower is the subject of Chapter 10.

::: check chk:a-tray-is-not-a-stage
1. A column needs 24 stages, the boiler among them. Its trays do 75 percent. How many trays stand in the shell?
2. A tower has 40 trays, and somebody finds that it does the work of 25 stages with its boiler. What is its stage efficiency?
3. The feed falls to a third, and the product gets worse. What may have happened on the trays?
4. In @fig:dst-real-steps, why does the last step reach the full curve?
:::
