---
title: A crack that loses its way
---

Glass is brittle, and a stiff resin is not much better. Each by itself breaks at a small price for each square metre of crack. Nothing that we did so far explains why the boat does not. A law with a mean cannot. The crack itself must have an answer.

## Threads that hold the wound {#sec:ply-threads-that-hold}

::: figure fig:ply-bridge {fig=m3-12-threads-across-a-crack width=1}
A crack in a resin with threads. It has passed the threads, and they still hold behind it. Far behind the tip they have slipped out.
:::

::: definition def:ply-bridging (Bridging) {lean="none: a definition in words"}
In the **bridging of a crack** threads or plates behind its tip still join the two faces and pull them together. To open the crack further they must be drawn out or broken, and this costs energy.
:::

You met this in @sec:tou-in-front-behind with the hairs at the edge of torn paper. Now we can compute it. When a thread is drawn out of its hole, it rubs all the way. The face gives the force, the length gives the way, and force times way is energy [@wikipediafiberpullout2026].

::: example ex:ply-pull-out (What does it cost to draw out a million threads?)
*The question.* Threads of glass, 16.8 µm thick and 0.53 mm long, just the critical length, fill half of the volume. They all lie across the crack. The face bears 50 MPa and goes on rubbing with that stress. What does one square metre of crack cost?

*One thread.* A piece $x$ sticks in the matrix. The force is $\tau \pi d x$ at the start and falls to zero, so the work is $\tau \pi d x^2/2$.

*All threads.* The crack meets each thread at some place. The shorter piece has any length from 0 to $\ell/2$, and the mean of $x^2$ is then $\ell^2/12$. In a square metre there are $V_\mathrm{f}/(\pi d^2/4)$ threads. Together:
$$ G_\mathrm{c} = \frac{V_\mathrm{f}}{\pi d^2/4} \cdot \frac{\tau \pi d\, \ell^2}{24} = \frac{V_\mathrm{f}\,\tau\,\ell^2}{6d} . $$ {#eq:ply-pull-out}
With our numbers $0.5 \times 50\times10^6 \times (0.53\times10^{-3})^2/(6 \times 16.8\times10^{-6}) = \qty{7.0e4}{J/m^2}$.

*Look back.* A crack in window glass costs 8 J/m² (@ex:tou-energy). Here it is about 9,000 times as much, and the threads are glass, too. No new bond was needed. It is *friction* that pays. A real part pays less. Some threads break early, some lie the wrong way, and the rubbing gets weaker as the thread slides. So this is a ceiling and not a value for a table.
:::

## The face may be too good {#sec:ply-too-good}

Look at @eq:ply-pull-out again. With a poor face, $\tau$ is small and the threads slip out like needles from butter. That costs little. A better face costs the crack more. So make it as good as you can?

No. With a better face the critical length gets shorter. Threads that are longer than that no longer slip. They *break*, right at the crack, and a thread that breaks without sliding pays almost nothing.

::: figure fig:ply-too-strong {fig=m3-12-too-strong-a-face width=1}
What a square metre of crack costs, against the strength of the face. Threads of 1 mm in the model of @ex:ply-pull-out. Left of the peak all threads slip out. Right of it more and more of them break.
:::

*Read it.* The peak lies where the length of the threads is just the critical one, here at 27 MPa. With a face of 50 MPa this part has less than a third of the best price left. It is stronger in a slow pull, and it breaks more like a tile. Those who measured the fibre of the last section say it in one sentence: good bonding gives strong and often brittle parts, weak bonding tough and weak ones [@rodricks2022]. *So the face has to fit the job, like everything in this volume.*

## A weak wall that saves the house {#sec:ply-weak-wall}

There is a second way to use a weak face. It needs no threads.

::: figure fig:ply-turning-crack {fig=m3-12-crack-that-turns width=1}
The same crack in a tile and in a wall of plates. The faces between the plates are weak, and that is what saves the piece.
:::

A crack comes to a face that lies across its way. It has a choice. It can enter the next plate, and that costs the price of the mineral. Or it can turn and open the face, which is cheap. If the face is weak enough, it turns. But there it runs *along* the pull, and nobody opens it. The sharp end is gone, and it has to start anew somewhere else. In @ex:tou-shell you computed the detour, sixteen times the straight way. A longer way is only one part. In the faces a soft layer is stretched, and plates are drawn past each other like the threads above.

::: figure fig:ply-long-way {fig=m3-12-energy-of-a-long-way width=1}
Fracture toughness of six solids, on an axis with powers of ten. Data: [@wegst2015; @sedira2026; @katsamenis2013; @bouville2015], glass from @sec:tou-glass-under-pressure.
:::

*Read it.* The pure mineral of a shell has about 0.25 MPa m$^{1/2}$ [@wegst2015]. The shell, with 95 percent of that mineral, has 3.7 to 7 [@sedira2026]. Such a number grows with the square root of the energy. Counted in energy the step is much larger: the review names 3,000 times the work that the mineral takes. *Five percent of soft layers did it, each about twenty nanometres thick* [@sedira2026].

Then look at the two rows of bone. If the crack has to go across the long threads and tubes, the toughness climbs up to 25. If it may run along them, it gets only to 2.5 [@katsamenis2013]. It is one bone, and the way of the crack changes the number tenfold. A bone in a leg is built so that the bad direction is the one that is seldom asked.

People have copied the shell. A ceramic of small plates of alumina, stacked like bricks, as in a shell [@wikipedianacre2026], starts at 6 MPa m$^{1/2}$ and reaches about 22 while the crack grows. Common alumina has 3.5 [@bouville2015]. There is not even anything soft in it. The faces do all the work.

## One part in a hundred {#sec:ply-one-part}

Go back to the stack of sheets and its open side, the direction in which no thread stands (@sec:ply-crosswise). There the sheets come apart, one from the other. What can one do about it? Fill the gap with threads that stand upright.

::: example ex:ply-one-part (How much is a forest that nobody sees?)
*The question.* Furtado and colleagues put a forest of upright tubes of carbon between the sheets of a stack. It was 20 µm tall, and the tubes took about one percent of its room. A sheet weighed 54 g for each square metre [@furtado2024]. How much solid did they add?

*The forest.* Pressed to a solid layer it is $0.01 \times 20 = \qty{0.2}{\text{µm}}$ thick.

*The sheet.* With 1.6 g/cm³ the 54 g are a layer of 34 µm.

*The share.* $0.2/34$ is six parts in a thousand.

*Look back.* The price to start a crack rose by 34 percent when the sheets are pulled apart, and by 62 percent when they slide [@furtado2024]. The modulus of the stack hardly notices such a trace. The crack does, for the trace stands exactly where the crack wants to go. After that the crack leaves the face and has to run through the sheet itself.
:::

This is the lesson of the whole chapter. For the modulus each part of the volume counts alike, and one percent changes one percent. For the crack the *place* counts. Small amounts at the right face can do more than half of the volume elsewhere.

::: figure fig:ply-check-tougher {fig=m3-12-check-tougher-how width=1}
Three changes to one part. For the first question.
:::

::: check chk:ply-a-crack-that-loses-its-way
1. Which way of @fig:ply-check-tougher would make the part tougher? One of the three makes it only stiffer. Give a reason for each.
2. A maker is proud of a coat that joins thread and resin so well that no thread ever slips. For which job would you take his part, and for which not?
3. A piece of wood splits easily, and it costs much force to break it across. Say it with the word *face*.
:::
