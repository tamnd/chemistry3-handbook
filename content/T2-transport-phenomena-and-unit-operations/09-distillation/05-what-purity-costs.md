---
title: What purity costs
---

A tower that is twice as high costs money once. Vapour costs money every hour, for thirty years. Which of the two should you save?

## The bill for the heat {#sec:dst-the-bill}

At the top of our column $R + 1$ moles of vapour must arrive for each mole of product. If the feed is boiling liquid, all this vapour comes from the boiler. Each mole takes the heat of boiling with it. For benzene this heat is 30.7 kJ/mol and for toluene 33.2 kJ/mol, each at its own boiling point [@nistbenzene2026; @nisttoluene2026]. The mean is 32 kJ/mol. That the two are nearly alike is what makes the flows the same on all floors.

For one mole of feed we get half a mole of product. So the boiler gives
$$ \qty{0.50}{}\times\qty{2.65}{}\times32 = 42 \text{ kJ} $$
for each mole of feed. And where does this heat go? Follow it in @fig:dst-heat-in-heat-out. The vapour carries it up, floor by floor, and in the condenser it goes into the cooling water. The products leave as liquids, as the feed came in. So nearly all the heat that goes in at the bottom comes out at the top.

::: figure fig:dst-heat-in-heat-out {fig=t2-09-heat-in-heat-out width=1}
Heat for each mole of feed in our column. 42 kJ go in at about 109 °C and 42 kJ come out at about 82 °C. The width of the band is the heat. No heat is used up. It only falls to a lower temperature.
:::

*So what did you pay for?* You did not lose the heat, and the First Law is content. But heat at 109 °C can still boil something. Heat at 82 °C cannot boil this mixture again. You have paid with the *fall* of the heat from one temperature to the other. Chapter 12 finds out how small this fall could be at best, and there you see that our column pays many times the lowest price.

::: example ex:dst-heat (A column in a plant)
Our column gets 10 mol of feed each second. How much is that in a day, how much heat does it need, and how wide is it?

*Mass.* Half benzene (78.1 g/mol) and half toluene (92.1 g/mol) make 85.1 g/mol. So 10 mol/s are 0.851 kg/s, and in 86,400 s this is 73.5 tonnes.

*Heat.* The vapour is $10\times0.50\times2.65 = 13.25$ mol/s. With 32 kJ/mol the boiler gives 424 kW. For each tonne of feed that is 0.50 GJ.

*Volume.* At 92 °C and 1.013 bar the gas law gives for the vapour $13.25\times8.314\times365.2/101{,}325 = 0.40$ m³ each second. The number 8.314 is the gas constant in J/(mol K).

*Width.* The vapour must not rush, or it carries drops to the next floor. How fast it may be, about 0.9 m/s, comes in the next section. So the tower needs $0.40/0.90 = 0.44$ m² of area. That is a circle of 0.75 m.

*Look back.* A tower as wide as a round table for one person takes 73 tonnes apart each day. And the heat would keep more than two hundred kettles boiling all the time, if one kettle takes 2 kW.
:::

## Vapour decides the width {#sec:dst-width}

::: figure fig:dst-how-wide {fig=t2-09-how-wide width=1}
Three towers with the same number of floors. Twice the feed needs twice the area, and so a tower that is 1.4 times as wide. More purity makes the tower higher. More feed makes it wider.
:::

*Height comes from purity, and width comes from the flow.* The two have nothing to do with each other (@fig:dst-how-wide). If the plant shall make ten times as much, the tower gets not one floor more. It gets $\sqrt{10} = 3.2$ times as wide.

What sets the highest speed? A drop in the rising vapour feels its weight and the drag of the vapour. If the vapour is too fast, the drop goes up with it. A correlation of Souders and Brown says
$$ u_\mathrm{max} = k\,\sqrt{\frac{\rho_\mathrm{L} - \rho_\mathrm{V}}{\rho_\mathrm{V}}} . $$ {#eq:dst-souders}
Here $\rho_\mathrm{L}$ and $\rho_\mathrm{V}$ are the densities of liquid and vapour. The factor $k$ is measured and not computed. For a mesh of wire that catches the drops, a report for the environment agency of the United States gives 0.35 ft/s for most cases, and this is 0.107 m/s [@calvert1975, p. 69]. An encyclopedia page says that one takes half of it for a rough size without the mesh [@wikipediasoudersbrown2026]. We found no second source for this half. We take $k = 0.054$ m/s, which is a guess for our tower and no design. With $\rho_\mathrm{V} = 2.84$ kg/m³ from the gas law and with 800 kg/m³ for the liquid, a round number of ours, the speed is 0.90 m/s.

The square root tells you something useful. Thin vapour may go fast, but there is so much of it that the tower must still be wide. We need this in @sec:dst-vacuum.

## Where do people sit between the edges? {#sec:dst-cheapest}

Steel and heat pull in opposite directions. So let us add them up. For the next picture we *invent* two prices. The tower costs 1 unit in a year at $R = 1.65$, and it goes with $N\,(R + 1)$. The heat costs 2 units in a year at $R = 1.65$, and it goes with $R + 1$.

::: figure fig:dst-lowest-cost {fig=t2-09-lowest-cost width=1}
Tower, heat and their sum against the reflux ratio, with our invented prices. The sum is lowest near $R = 1.3$, which is 1.2 times the least reflux. Near the lowest point the curve is flat.
:::

Two things in @fig:dst-lowest-cost do not depend on our prices. The sum has a lowest point, because at the left edge the tower has no limit and at the right the heat has none. And the lowest point lies *near the left edge*. There the number of stages falls so steeply that a little more reflux pays for itself.

One more thing: the curve is steep on the left and gentle on the right. A mistake to the left is a disaster, and a mistake to the right costs a few percent. So a careful designer takes a bit more reflux than the lowest point says.

## Use the same heat twice {#sec:dst-twice}

If no heat is used up, why not use it again? The heat of the condenser is only too *cold* to boil the same tower. So raise the pressure in one of two towers (@fig:dst-two-towers-share-heat). At about 3 bar benzene boils near 120 °C. The vapour at the top of this tower can boil the liquid at the bottom of a second one that runs at 1 bar, near 109 °C. Each tower gets half of the feed. Fresh heat goes only into the first one, and the bill falls by nearly a half. The towers in the photograph of @fig:dst-opening-tower belong to a plant of this kind, as its photographer writes.

::: figure fig:dst-two-towers-share-heat {fig=t2-09-two-towers-share-heat width=1}
Two towers share one stream of heat. The condenser of the first is the boiler of the second. The temperatures are computed for our pair at 3 bar and at 1 bar.
:::

What does it cost? A second tower, thicker walls, hotter heat for the first tower, and a plant that is harder to run. If one tower stumbles, both stumble. The idea is the same as in the bucket: *a stream that is still good for something does not go down the drain.*

::: check chk:what-purity-costs
1. A column has $R = 3$ and makes 2 mol of product each second from a boiling feed. How much heat does the boiler give, with 32 kJ/mol?
2. A plant wants three times the feed with the same purity. How do the number of floors and the diameter change?
3. Which of these makes the tower higher, and which makes it wider: a purer product, more feed, a smaller $\alpha$?
4. Somebody says that the tower "uses up" 424 kW. What is wrong with these words, and what is right about the bill?
:::
