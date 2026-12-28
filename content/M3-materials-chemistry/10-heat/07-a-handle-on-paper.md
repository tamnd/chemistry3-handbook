---
title: A handle on paper
---

**Not yet tested by a person.** This lab needs a pencil, a ruler and a calculator with a root. We think that it takes 40 minutes. Nothing is heated.

::: lab lab:xpn-handle-on-paper (A handle on paper) {kind=data data=M3/heat-in-solids materials=none}

**The question.** A pan, a tea pot and an oven door each need a handle. Does one solid serve all three? I expect ______.

You need a print of @fig:xpn-lab-sheet. The jobs are invented. The limit for all three is 43 °C at the place where the hand begins (@sec:xpn-handle). The air has 20 °C, and $h$ is 10 W/(m² K).

| | Pan | Tea pot | Oven door |
| --- | --- | --- | --- |
| Root of the handle | 180 °C | 90 °C | 90 °C |
| Cross-section | 20 by 4 mm | 10 by 10 mm | 30 by 10 mm |
| The hand begins at | 110 mm | 20 mm | 60 mm |
| It must also stand | a fall, and 200 °C | boiling water | a pull of 20 kg, and years of fat and soap |

| Solid | $\lambda_\mathrm{th}$ in W/(m K) | Our note for the last row |
| --- | ---: | --- |
| aluminium | 237 | stands all of it |
| carbon steel | 46 | stands heat and pull, rusts in water |
| stainless steel | 16 | stands all of it |
| borosilicate glass | 1.2 | stands heat and water, breaks in a fall |
| wood | 0.16 | gets brown at 200 °C, takes up water and soap |

1. Compute $A/u$ for each of the three handles. $A$ is the cross-section and $u$ its perimeter.
2. Compute $\ell$ for each solid in the handle of the pan, with @eq:xpn-decay.
3. Draw the temperature of three of them on the sheet. Take $T = 20 + 160\,\mathrm{e}^{-x/\ell}$, and compute it at 0, 50, 100 and 150 mm. A line at 43 °C is there already.
4. Which solids are below the line where the hand begins? Which of these stand the last row too?
5. Do the same for the tea pot and the door, with numbers only. The front factor is then 70 and not 160.
6. For one job no solid of the list passes. What would you change, if the solid is stainless steel?
7. Write the four lines of @sec:xpn-four-lines for one of the three handles: function, limit, aim, and what is free. Put a number into the limit.
:::

::: figure fig:xpn-lab-sheet {fig=m3-10-lab-handle-on-paper width=1}
The sheet for the pan. The curve of copper is drawn, and yours are missing.
:::

## Compare {#sec:xpn-sheet-compare}

*The factor $A/u$.* It is 1.67 mm for the pan, 2.5 mm for the tea pot and 3.75 mm for the door.

*Temperature where the hand begins, in °C.*

| Solid | Pan | Tea pot | Oven door |
| --- | ---: | ---: | ---: |
| aluminium | 112 | 85 | 77 |
| carbon steel | 65 | 78 | 64 |
| stainless steel | 39 | 71 | 53 |
| borosilicate glass | 20 | 42 | 24 |
| wood | 20 | 23 | 20 |

*The pan.* Stainless steel, glass and wood stay below 43 °C. Glass breaks in a fall, and wood gets brown at the root. Stainless steel is left.

*The tea pot.* The way is short, so steel is too hot. Glass passes by one kelvin, and wood passes easily. Many tea pots have a handle of cane or wood, or a ring of cork between pot and grip.

*The door.* Stainless steel has 53 °C, and glass and wood fail in the last row. So nothing passes. But the solid is not the only thing that is free. Let the hand begin at 90 mm and not at 60, and stainless steel has 42 °C. Then the job is done. A thinner bar helps as well, as long as it carries the pull.

One solid did not serve all three. And in the third job a change of *shape* did what no change of the solid could do.

## What this lab leaves out {#sec:xpn-sheet-out}

*The rod ends.* The short formula is for a rod without an end. In a real handle the heat cannot run on, so the last part is some kelvins warmer. For stainless steel on the pan the longer formula @eq:xpn-handle gives 43 °C and not 39.

*The hand.* A hand takes heat away too, and much better than air does. And how hot a handle feels depends on how fast it gives its heat to the skin (@sec:cdc-touch). A limit for a real product comes from a standard, which we did not read.

*The air.* The number $h$ is chosen. Above a flame hot gas runs along the handle, and then the handle can be much hotter. So never trust a handle because a page of paper says that it is cold.
