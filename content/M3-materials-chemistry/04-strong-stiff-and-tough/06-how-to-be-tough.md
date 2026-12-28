---
title: How to be tough
---

Every real piece has cracks. A saw leaves them, a grain of sand leaves them, and some were there when the piece was made. So the good question is not how to get rid of all cracks. It is: *how can a solid live with them?* The balance of the last section tells us what to look for. A crack stops when the next step costs more than it brings.

::: figure fig:tou-four-ways {fig=m3-04-four-ways-to-be-tough width=1}
Four ways to stop a crack. The first one works in front of the crack, the second one behind it, the third one bends its way, and the fourth one never lets it open.
:::

## In front, behind, around {#sec:tou-in-front-behind}

*Flow.* This is the way of the metals. In front of the crack the rows of atoms glide. The sharp end gets round, and we know from @sec:tou-make-it-sharp what that does to the stress. The metal pays the bill with heat. But it needs time and warmth for it. In the cold many steels lose the gift: the rows do not glide so easily, the zone of flow shrinks, and the same steel breaks like glass [@wikipediafracturetoughness2026].

*Bridge.* This is the way of wood and paper, and of fibres in a plastic. The crack has already passed, but behind its end threads still hold the two faces together. Each thread has to be pulled out or torn before the crack can open further. Look at the edge of a torn sheet of paper against the light. The small hairs there are the threads that held.

*Turn aside.* This is the way of a shell. A weak joint across the way of the crack sounds like a mistake, and it is a trick. The crack takes the joint, for that is cheaper than the next hard piece. So it runs sideways, where nobody pulls it open, and its way becomes long.

## A shell that beats its own chalk {#sec:tou-shell}

Mother of pearl is made of plates of a lime mineral. Each one is 10 to 20 µm wide and half a micrometre thick. Between them lies a thin sheet of soft material, protein and chitin, that the animal made itself [@wikipedianacre2026]. It looks like a wall of bricks.

::: example ex:tou-shell (How long is the way round?)
*The question.* A crack runs through a layer of mother of pearl that is 0.5 mm thick. The plates are 15 µm wide and 0.5 µm thick. How much longer does its way become, if at each plate it has to go sideways by half a plate?

*Count the plates.* $0.5\ \mathrm{mm} / 0.5\ \text{µm} = 1000$ plates lie one over the other.

*The way sideways.* At each one 7.5 µm: together 7,500 µm, or 7.5 mm.

*Look back.* Straight through it is 0.5 mm. With the detour it is 8 mm, sixteen times as long. And in every joint a soft layer has to be stretched. This is a model with a strict rule. A real crack also breaks a plate now and then.
:::

And now the odd part. Dry mother of pearl breaks like the pure mineral. Only with water in it is the soft layer soft enough to stretch and to turn the crack [@wikipedianacre2026]. A shell in the sea is wet all its life.

## Glass under pressure {#sec:tou-glass-under-pressure}

Glass cannot flow, it has no threads, and it has no joints. What is left? One can *press the crack shut*.

In a tempered pane the two faces are under pressure, and the inside is under a pull that holds them so. It does not come from outside. The pane does it to itself, because its faces and its middle did not shrink at the same moment when it was made. The pressure at the faces of a pane of 6 mm must be at least 69 MPa [@wikipediatemperedglass2026].

::: figure fig:tou-glass-under-pressure {fig=m3-04-glass-under-pressure width=1}
Stress through a tempered pane, a model with 100 MPa of pressure at the faces. The dashed line is a bend that would pull the right face with 80 MPa. The sum there is still a pressure.
:::

*Read it.* The pull of the inside and the pressure of the faces must balance, for nobody holds the pane. For a parabola this means that the middle has just half of the pressure at the faces, with the other sign. The scratches of daily life sit in the faces, and there every crack is held shut. Somebody who leans against the pane must first use up the pressure before the first crack feels a pull at all. Such a pane carries about four times as much as a common one [@wikipediatemperedglass2026].

The price is hidden inside. In our model the pressure ends 1.3 mm below the face. A crack that gets deeper comes into a region that pulls, and the pull never stops. Then the whole pane goes at once, into small pieces with blunt edges.

::: example ex:tou-crumbs (Why so many pieces?)
*The question.* How much energy sleeps in one square metre of the pane of @fig:tou-glass-under-pressure, and how much crack can it pay?

*The store.* We need the mean of $\sigma^2/2E$ through the pane. With $\sigma = 50 - 150u^2$ in MPa, where $u$ goes from 0 in the middle to 1 at the face,
$$ \int_0^1 (50 - 150u^2)^2\,\mathrm{d}u = 2500 - 5000 + 4500 = 2000 . $$
Then $2000\times10^{12}/(2\times70\times10^9)$ gives 14 kJ in each cubic metre. A pane of 6 mm has 0.006 m³ for each square metre, so the store is 86 J.

*The bill.* One square metre of crack costs 8 J (@ex:tou-energy). The store could pay for about 11 m² of crack.

*The pieces.* Cut the pane into squares with the side 10 mm. Each square metre of the pane then has $2\times0.006/0.010 = \qty{1.2}{m^2}$ of crack, and that costs 10 J.

*Look back.* It is enough and leaves much over. A common pane has no such store, and it breaks into a few long daggers. We took a pull in one direction only. The real stress goes in two directions, and then the store is even larger.
:::

This is why doors and the side windows of cars have such glass: not because it never breaks, but because its pieces cut less. Nobody can saw it or drill it later. All of that has to be done before the pane gets its stress.

## Tough has a price {#sec:tou-price}

Put the four side by side. The flowing metal has to be soft enough to flow. The shell needs weak joints. The pane has a pull in its heart. In no case did somebody just make the bonds stronger. *Tough solids are made of a strong thing and a planned weakness.*

For the engineer this is a choice each time. A steel can be made harder and stronger, and often it loses toughness on the way. Which one does a part need? That is the question of Chapter 5. How to put strong threads into a weak body so that you gain both, that is Chapter 12.

::: check chk:tou-how-to-be-tough
1. A steel bolt, a sheet of paper, a shell and the side window of a car: what stops the crack in each of them?
2. A shell from the beach has been dry for ten years. Is it as tough as on the day it was found? Why?
3. A tempered pane has a scratch of 0.3 mm. Does the crack feel a pull? What would change at 1.5 mm?
:::
