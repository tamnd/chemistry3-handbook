---
title: Layers and directions
---

A layer of threads is a champion with one good side. If you know from where the pull will come, you lay all threads that way and you are done. But a pull seldom keeps its promise. This section turns it a little.

## Turn the pull {#sec:ply-turn}

::: figure fig:ply-turn {fig=m3-12-turn-the-fibre width=1}
Carbon threads in resin, all in one direction. The line is the formula for the modulus when the pull turns away from the threads. The dots are stress over strain at the break of nine bars. Data from [@chamis1978].
:::

*Read it.* Along the threads the layer has 210 GPa. Turn the pull by 10 degrees, less than the minute hand turns in two minutes, and less than half is left. At 45 degrees you have 12 GPa, a seventeenth part. *Why so fast?* As soon as the pull is slanted, it no longer only stretches the threads. It wants to slide them along each other. Only the resin between them holds against that.

The dots lie 5 to 24 percent above the line. They come from bars that were pulled until they broke, with one bar for each angle. The curve of such a bar bends a little, so this is no fault of the formula.

The strength falls even deeper. In @sec:phn-mixtures we said that the strength of a composite hangs on the direction, and we promised to count it out. Here is the count. The bar with the pull along its threads broke at 563 MPa, the one at 15 degrees at 198 MPa, and the one straight across at 28 MPa [@chamis1978]. That is a twentieth. *A bundle of the best threads has the strength of its glue as soon as you pull from the side.*

Trees know this. In yellow birch the modulus across the grain and along the rings is one twentieth of that along the grain [@woodhandbook2021]. A log splits along and never across.

## Crosswise {#sec:ply-crosswise}

The cure is old. Lay the next sheet the other way.

::: figure fig:ply-cross {fig=m3-12-plies-that-cross width=1 interactive=ply-turn-the-pull}
Four sheets of threads, drawn one above the other. Beside them is the modulus of the stack for each direction of the pull in the plane, from the model of [@chamis1978] for one sheet. On the website you choose the turn from sheet to sheet and the direction of the pull.
:::

*Read it.* With all sheets alike you have one long tongue: 210 GPa along, 7.3 across. With every second sheet crosswise the stack is good in two directions, 109 GPa in each. But look at 45 degrees between them. There are 19 GPa left, for in that direction no thread lies. Now turn each sheet by 45 degrees against the last one. The figure becomes a circle. The stack has 77 GPa *in every direction*. That is about a third of the best sheet, and there is no weak side left in the plane.

What did it cost? Two thirds of the stiffness. What did it bring? The freedom not to know where the pull comes from. A builder who knows the pull lays more sheets that way, and a few in the other directions for the day when things go otherwise.

::: example ex:ply-plywood (Five sheets of birch)
*The question.* A plywood board has five equal sheets of yellow birch. The grain of the first, the third and the fifth runs along the board, that of the other two runs across. Along its grain a sheet has the modulus $E$, and across it $0.05E$ [@woodhandbook2021]. How stiff is the board in a pull, in both directions?

*Along the board.* The sheets lie side by side and stretch alike, so we may take the mean: $(3E + 2 \times 0.05E)/5 = 0.62E$.

*Across the board.* Now two sheets are good: $(2E + 3 \times 0.05E)/5 = 0.43E$.

*Look back.* The solid board has 1 and 0.05. The plywood has 0.62 and 0.43. It lost a third in the good direction, and in the bad one it got more than eight times better. When the board is *bent*, the outer sheets count most, and it is stiffer along than across: 0.80 against 0.25 (@exr:ply-square-of-n shows how such numbers are made).
:::

Plywood has an odd number of sheets, so that the two outer ones run the same way [@wikipediaplywood2026]. Then the board is the same above and below its middle. When the air gets damp, wood swells across its grain. Both faces do it alike, and the board stays flat.

::: figure fig:ply-weak {fig=m3-12-where-plywood-is-weak width=1}
Where a stack is strong, and where it is not. The third direction has no thread in any of the three.
:::

*There is always a direction left over.* No sheet, however it lies, has threads that stand up through the stack. If something pulls the sheets apart, only the thin layer between them holds. A stack that is knocked can look whole from outside and be parted inside. We come back to this in @sec:ply-one-part.

## When the pair gets warm {#sec:ply-warm}

Joined partners must stretch alike. The rule holds for heat, too, and heat asks nobody.

::: example ex:ply-warm-pair (A clip on a rail)
*The question.* A strip of polypropylene, 10 cm long, is glued on a thick rail of steel. Both get 40 K warmer. Polypropylene grows by $150\times10^{-6}$ for each kelvin and steel by about $12\times10^{-6}$ [@wikipediathermalexpansion2026]. The modulus of the plastic is 1.68 GPa [@wikipediayoungsmodulus2026]. What happens?

*Free.* The plastic by itself would grow by $150\times10^{-6} \times 40 \times \qty{100}{mm} = \qty{0.60}{mm}$. The steel grows by 0.05 mm. They differ by 0.55 mm.

*Glued.* The thick rail does not care, and the strip must do as the rail does. So it is pressed together by $138\times10^{-6} \times 40 = 0.0055$, and with @eq:xpn-walls it has a stress of $1680 \times 0.0055 = \qty{9.3}{MPa}$.

*Look back.* Nobody touched the thing, and it has a stress. The glue has to carry it at the ends, each warm day anew. This is one reason why a glued strip may come off after some summers.
:::

::: figure fig:ply-warm {fig=m3-12-pair-that-gets-warm width=1}
Two pairs after 40 K, with the growth drawn fifty times too large. Concrete and steel keep step. Polypropylene and steel do not.
:::

Now you see how much luck there is in reinforced concrete. Concrete grows by 12 millionths for each kelvin, steel by 11 to 13 [@wikipediathermalexpansion2026]. If they were as different as plastic and steel, each summer would put cracks into the bridges. And carbon threads in resin even get a trace *shorter* along the threads when they get warm [@wikipediathermalexpansion2026]. With other sheets that grow, one can build a part that hardly changes at all.

::: figure fig:ply-check-weak {fig=m3-12-check-weak-direction width=1}
A flat piece of wood with its grain, and three ways to load it. For the first question.
:::

::: check chk:ply-layers-and-directions
1. In which of the three cases of @fig:ply-check-weak will the piece split most easily, and along which line? Say how you would saw the piece out of the board for each load.
2. A stack has sheets at 0 and 90 degrees only. Somebody pulls at 45 degrees. Which partner sets the modulus now?
3. Why has plywood three, five or seven sheets, and not four?
:::
