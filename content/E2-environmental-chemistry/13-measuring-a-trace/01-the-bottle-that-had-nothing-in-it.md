---
title: The Bottle That Had Nothing in It
---

In a tin of tuna there was lead. In 1980 Dorothy Settle and Clair Patterson wrote down how much: ten thousand times as much as a tuna has in the sea. This had gone on for decades, and nobody had noticed. The lead was not hidden. People had looked for it, and their analyses were wrong [@settle1980].

How can an analysis miss a factor of ten thousand? Suppose a laboratory has lead in its air, in its water and on its bowls. It measures a tin and finds much lead. It measures a fresh fish, the one thing that could show what is wrong with the tin. And it finds much lead again, because the room fell into the bowl. The people work with care. Their numbers agree with each other. And the comparison says: tins are like fish.

## What gets in on the way {#sec:trc-way}

How little is enough to spoil a bottle?

::: example ex:trc-one-grain-of-dust (One grain for a bottle)
You look for a substance at 4 ng/L. The bottle holds a quarter of a litre. How much of the substance is in it? How large is a grain with this mass?

*A guess first.* A grain of salt weighs less than a tenth of a milligram. It will be a small one.

*The sum.* A quarter of 4 ng is 1 ng, or $10^{-9}$ g. A solid with 2 g/cm³ takes $5\times 10^{-10}$ cm³ for it. A ball of this volume has a diameter of
$$ d = \left(\frac{6V}{\pi}\right)^{1/3} = \left(\frac{6\times 5\times 10^{-10}\ \text{cm}^3}{\qty{3.14}{}}\right)^{1/3} = \qty{9.8e-4}{}\ \text{cm} , $$
about 10 µm.

*What this means:* all that you look for fits into one grain that you cannot see. One such grain from a glove, a sleeve or the air of the room, and the bottle has twice as much.
:::

Dust is not made of the pure substance, so in real life it takes more of it. But a room has much dust. In @fig:trc-way you see the road of a bottle, and at each stop there is something that can get in.

::: figure fig:trc-way {fig=e2-13-way-of-a-bottle width=1}
The road of a sample, from the river to the screen. Above the road stands what can get in at each stop. Only the last stop is the instrument. A drawing.
:::

The list is no invention. An American guide for people who sample rivers for traces of metals names talc from gloves, which can have much zinc in it, dirty bottles, dust from exhaust, cigarette smoke, roads, bridges, wires and poles. It even names the breath of a person with metal fillings in the teeth. And it says a hard thing about its own trade. Many of the old numbers for metals in rivers are too high, because they show the dirt of the sampling and not the river [@epamethod16691996].

The remedy in the guide needs no machine. Two people go to the river. One of them has the "clean hands" and touches only the bottle. The other one has the "dirty hands" and does all the rest: opens the box, holds the pole, carries the bag. They stand so that the water and the wind come towards them.

Patterson had gone further. In the 1950s he built a room for lead. Only filtered air came in, and each day the tables got a fresh sheet of plastic. The water came from a still of quartz that took years to perfect and filled a room of its own. He was criticized for the cost and the effort [@epaclean1996]. But his numbers became the measure for all others (@fig:trc-patterson).

::: figure fig:trc-patterson {fig=e2-13-patterson-room width=1}
Two laboratories and one fresh fish. On the left lead from the room falls into the bowl, and the fish looks as bad as the tin. On the right the room is clean, and the difference comes to light. The dots only show the idea: ten thousand cannot be drawn.
:::

Those who learned from him had less money. One worked with a single hood at the back of his laboratory. One built wooden booths and put used air filters of a computer company into them. One had an old aquarium. They were among the first who measured metals correctly in the ocean, at a few parts in a billion [@epaclean1996]. It was the care that counted, and not the price.

## Three bottles with nothing {#sec:trc-blanks}

Care is good. How do you *know* that it was enough? You send bottles with nothing.

A blank is a sample without the thing that you look for, and it goes through all the steps (@def:tru-blank). In the laboratory you make it at the bench. But the dirt from the river bank is not in a blank that never saw the river. So there are several, and each one goes a different part of the way.

- **The bench blank.** Clean water goes into the instrument with the samples. It catches what the reagents and the instrument add.
- **The trip blank.** A closed bottle with clean water travels in the box, to the river and back, and nobody opens it. It catches what comes from the bottle, the box and the days between.
- **The field blank.** A bottle with clean water is opened at the river, and the water is poured into an empty bottle, there, by the same hands and in the same air. It catches all of this and the river bank too.

::: figure fig:trc-three-blanks {fig=e2-13-three-blanks width=1}
Three bottles without the substance, and the part of the road that each one has gone. The field blank has gone the whole road. The others help you to find out *where* the dirt got in.
:::

What do you do with the number that a blank gives? In school you learn to subtract it. For traces this is dangerous. Dirt does not fall into each bottle in the same dose. It falls as one grain here and three grains there. If the field blank has 3 ng, the sample beside it may have got 0 or 6.

So the American method for PFAS in drinking water has a rule without mercy. It must have a field blank for each visit. If the blank has more than a third of the smallest amount that may be reported, all the results of this visit for this substance are void. And its laboratory blank may not be subtracted from a sample [@epamethod5332019]. Somebody has to go again.

A blank is therefore not a correction. It is a witness. It says how much of your number could have come from you.

::: check chk:trc-blanks
In @fig:trc-check-blank the three blanks of four trips have been measured. The substance is zinc, and a clean blank has less than 0.1 µg/L.

1. Where did the dirt get in on trip A, on trip B and on trip C?
2. On trip D all three blanks are clean, and the sample has 0.9 µg/L. Is the zinc from the river? Name one thing that no blank here would catch.
3. The sample of trip C has 0.7 µg/L. A colleague subtracts the field blank and reports 0.2. What do you tell him?
:::

::: figure fig:trc-check-blank {fig=e2-13-check-blank width=1}
For the check. Three blanks and one sample from each of four trips, in µg/L. The numbers are invented.
:::
