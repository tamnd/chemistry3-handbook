---
title: From Pressure to Depth
---

## The weight above {#sec:gba-weight-above}

A diver feels the weight of the water. A deep rock feels the weight of the rock above it. A column of the height $h$ and the density $\rho$ stands on each square metre, and it presses with $\rho g h$. So
$$ h = \frac{P}{\rho g}. $$ {#eq:gba-depth}
With $P$ in GPa and $\rho$ in g/cm³ there is a short form: $h = 102\,P/\rho$, in kilometres.

::: example ex:gba-thirty-one-kilometres (How deep was our rock?)
The pressure was 0.895 GPa. The rocks above it were a mixture of schist, gneiss and some dark rock, and 2.9 g/cm³ is a fair mean.

*The depth.* $h = 102 \times 0.895/2.9 = \qty{31.5}{km}$.

*If the mean is wrong.* With 2.7 g/cm³, as in granite, it is 33.8 km. With 3.0 it is 30.4 km. The choice moves the answer by some 3 km, so always say which density you took.

*Does the temperature fit?* From 15 °C at the surface to 650 °C at 31.5 km is 20 °C for each kilometre. Now compare: 25 to 30 °C is usual near the surface of a continent [@wikipediageothermal2026]. Straight on, this would give 800 to 960 °C at 31.5 km. But the rate does not stay the same all the way down. Part of the heat is made in the upper rocks themselves, by uranium, thorium and potassium, and below them the rise is slower.
:::

::: figure fig:gba-kilometres-and-gigapascal {fig=e4-06-kilometres-and-gigapascal width=1}
Pressure and depth for rocks of 2.7, 2.9 and 3.3 g/cm³. The ring is our rock. The coloured strip holds nearly every rock that you can meet in this chapter.
:::

A pressure comes first and a depth comes second. It is good style to print both: "0.90 GPa, which is 31 km at 2.9 g/cm³". A later reader can then choose another density.

## Three ways down {#sec:gba-three-ways}

Two numbers for one rock are already a message about its place. Look at how fast it got warmer on the way down.

::: figure fig:gba-warm-and-cold-places {fig=e4-06-warm-and-cold-places width=1}
Three straight ways into the ground, on the map of kyanite, andalusite and sillimanite. The rates are round numbers that we chose to show the three kinds. Real ways are bent.
:::

Beside a body of melt it is hot at a small depth. The rocks there get *andalusite*, and later sillimanite. In a mountain chain, where two continents pile up, the way leads through *kyanite*. In the third place a cold plate of ocean floor sinks into the mantle. It goes down faster than it can warm up. The rocks there are under high pressure while they are still cool, and a blue mineral grows in them. This rock is called *blueschist*. It needs 200 to 500 °C at a depth of 15 to 30 km or more [@wikipediablueschist2026].

So a blue rock in a field says: *here a plate went down.* It can say so when the ocean has been gone for a hundred million years. A later chapter follows such a plate on its way.

## Give or take {#sec:gba-give-or-take}

How sure is "31 km"? Let us add up the doubts, one after the other.

| what | how wrong it may be | the pressure moves by |
| --- | --- | ---: |
| temperature | 75 °C | 0.11 GPa |
| energies of the four minerals | 8 kJ in the sum | 0.12 GPa |
| calcium in the garnet | 0.01 of the seats | 0.035 GPa |

Table: Three doubts of our rock. The 8 kJ come from the doubts that the report gives for each mineral [@robie1995].

Two lines need a word. The 8 kJ are $\sqrt{6.0^2 + 3.2^2 + 4.0^2 + 1.0^2}$ for 3 anorthite, 1 grossular, 2 kyanite and 1 quartz. The report gives 2.0, 3.2, 2.0 and 1.0 kJ for one mole of each. We add them as squares, because it is unlikely that all are wrong in the same direction. We do the same for the table: $\sqrt{0.11^2 + 0.12^2 + 0.035^2} = \qty{0.17}{GPa}$.

So the rock was at $0.90 \pm 0.17$ GPa, or $31 \pm 6$ km. The doubt about the density comes on top, and so does the word "ideal" from the last section.

::: figure fig:gba-doubt-as-a-box {fig=e4-06-doubt-as-a-box interactive=doubt-as-a-box width=1}
The answer is a box and not a point. The dashed line is the pressure gauge for our garnet. In the moving figure you choose the temperature and its doubt.
:::

Is this a poor result? Look at the box in @fig:gba-doubt-as-a-box. It excludes the surface. It excludes 10 km and 50 km. It lies almost fully in the field of kyanite, and kyanite is what we see. A question like "was this rock ever deep in a mountain chain?" has a clear answer. A question like "was it at 31 or at 33 km?" has none, with these tools.

*Two rocks can be compared better than one can be known.* If both are computed with the same tables, the error of the tables is the same for both and drops out of the difference. You saw this in @chk:gba-more-calcium, where the 84.46 kJ were not needed.

::: check chk:gba-how-deep
@fig:gba-check-how-deep shows a column of rock.

1. How deep is the foot?
2. The gauge may be wrong by 0.1 GPa. How many kilometres is that?
3. A newspaper writes "exactly 43.68 km". What would you write?
:::

::: figure fig:gba-check-how-deep {fig=e4-06-check-how-deep width=1}
For the check above.
:::

## Is it only the weight? {#sec:gba-only-weight}

@eq:gba-depth has one more assumption, and it hides well. It says that the pressure comes *only* from the weight above. For water in a lake this is exactly true. Rock is stiff. Two continents push from the side, and a strong lump in a weak surrounding may carry more than its share.

There is a place where people look at this with great care. In the Monte Rosa in the Alps, bodies of a pale schist lie inside a granite that was changed with them. They are only 10 to 50 m large. The minerals of the schist give 2.2 GPa. Those of the granite next to it give 0.8 GPa less, with a doubt of 0.3 [@luisier2019]. In kilometres that would be nearly 30 km between two neighbours. They cannot have been at such different depths, because they were one body before the mountains rose. So the authors conclude that the pressure in the schist was not only weight.

Not everyone reads the rocks in this way, and the granite may have forgotten its highest pressure. What can you take home from an open quarrel? The gauge measures a *pressure*. The step to a *depth* is a second step, and it can fail even if the first was right.

A second place shows how much hangs on it. In the Dora Maira, not far from there, garnets hold tiny grains of a dense form of silica called coesite. The rock was at 4.3 GPa and 730 °C. Only about two million years later it was at 1.1 GPa and 600 °C [@luisier2023]. If all of this was weight, the rock came up from 151 to 39 km, more than 5 cm in each year. That is as fast as the plates move. Or part of the pressure went away while the rock stayed where it was. The same garnets are used to argue for both.
