---
title: One test for every vessel
---

A first-order reaction, one temperature, a liquid that keeps its volume, and $k\tau = 2$. The vessels are compared at the same volume and the same flow. This page puts all the answers of the book on one sheet, with the formula, so that you can put in another $k\tau$.

| Vessel | $X$ | How | Read |
| :------------------------ | -----: | :--------------------------------------- | :------------------ |
| stirred tank, a fifth of its volume dead | 0.615 | a tank with $0.8\,k\tau$ | @sec:mdl-pieces-together |
| stirred tank, a tenth of the flow runs past it | 0.621 | 0.9 of a tank with $k\tau/0.9$ | @sec:mdl-pieces-together |
| **one stirred tank** | 0.667 | $k\tau/(1 + k\tau)$ | @sec:tnk-chances |
| tube with a loop, 100 L go round for 1 L | 0.669 | the line of the loop, below | @sec:sel-loop-does |
| tube with a loop, 10 L for 1 L | 0.687 | the same | @sec:sel-loop-does |
| tube with a loop, 3 L for 1 L | 0.722 | the same | @sec:sel-loop-does |
| two tanks in a row | 0.750 | $1 - (1 + k\tau/N)^{-N}$ | @sec:sel-a-factor |
| tube with a loop, 1 L for 1 L | 0.775 | the line of the loop | @sec:sel-loop-does |
| thin pipe, the liquid flows in layers | 0.781 | the sum over all ages | @sec:rtd-layered |
| three tanks | 0.784 | $1 - (1 + k\tau/N)^{-N}$ | @sec:sel-a-factor |
| five tanks | 0.814 | the same | @sec:sel-a-factor |
| ten tanks | 0.8385 | the same | @sec:sel-a-factor |
| twenty tanks | 0.851 | the same | @sec:sel-a-factor |
| a hundred tanks | 0.862 | the same | @sec:sel-a-factor |
| **tube,** or a batch that waits for the time $\tau$ | 0.865 | $1 - \mathrm{e}^{-k\tau}$ | @sec:tnk-chances-of-a-tube |

*Table: The share of A that has reacted. Computed. No test of a real reaction stands in this table.*

For the tube with a loop, let $R_\mathrm{b}$ litres go round for each litre that leaves. With $z = \mathrm{e}^{-k\tau/(1+R_\mathrm{b})}$ the share that is left is

$$ \frac{c}{c_0} = \frac{z}{1 + R_\mathrm{b} - R_\mathrm{b}\,z} . $$ {#eq:t6-loop-test}

## Four things that the list says

*The tube and the tank are the two ends for sound vessels.* All mixing between them gives something between them. Below the tank you find only vessels in which something is lost, a corner that nobody reaches or a stream that runs past.

*The first step brings most.* From one tank to two the share goes up by 8 points in a hundred, and from ten tanks to a hundred by 2.

*Different vessels can give one number.* Three tanks in a row, a thin pipe with layers and a tube with a loop of 1 for 1 stand within one point. So a conversion that somebody has measured does not tell you which vessel is behind it. The curve of the ages tells more, and even that one does not tell all (@sec:mdl-two-limits).

*It holds for this one question.* For the first order only the time counts that each molecule gets. For the second order it matters as well when the molecules meet, and then this list has a width (@sec:mdl-two-limits). For a reaction that gives heat, or that is hindered by its own A, the tank can win.

**And the real one?** In the vessel of the milestone the curve gives 0.60, and an honest range goes from 0.60 to 0.74 (@lab:mdl-one-tracer-test). One real vessel covers half of this list with its doubt.
