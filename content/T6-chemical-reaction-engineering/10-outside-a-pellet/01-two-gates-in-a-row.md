---
title: Two gates in a row
---

A crowd leaves a yard. First comes a wide gate, then a corridor, and at its end a narrow gate. The wide one could let 60 people through in a minute, the narrow one 20. How many people leave in a minute?

## Speeds do not add {#sec:coa-two-gates}

Not 80, and not 40 either. It is 20, and between the gates stands a queue (@fig:coa-two-gates). Make the wide gate twice as wide, and nothing changes but the length of the queue. Make the narrow one twice as wide, and 40 people get out.

::: figure fig:coa-two-gates {fig=t6-10-two-gates width=1}
Everybody must pass both gates. The queue stands in front of the narrow one. Where the queue is, there is the gate that counts.
:::

A molecule that reacts at a solid has two gates as well. First it must cross the film, and then it must react at the surface. We are tempted to say "the film has one speed, the reaction has another, and together they have the sum". The crowd shows that this cannot be right. Two steps in a row are never faster than the slower one.

In one point the picture is too simple. People at a gate do not walk faster when the queue is longer. Molecules do something like it: where more of them stand, more of them cross. So a queue of molecules helps itself, and the wide gate always costs a little, too. For this we need numbers.

## The drop over the film {#sec:coa-drop}

Take a flat piece of catalyst without pores. A stream flows past it and carries A with the concentration $c$. At the surface A reacts to B. The reaction is of first order in the A that is *there*, at the surface, where the concentration is $c_\mathrm{s}$. Each square metre changes $k_\mathrm{s}c_\mathrm{s}$ mol of A in a second.

The rate constant $k_\mathrm{s}$ of a surface has the unit m/s. That is the same unit as that of a transfer coefficient, and this will be handy.

Now $c_\mathrm{s}$ is lower than $c$, for without a difference nothing would cross the film. How much lower? It adjusts itself. If the surface uses up more than the film brings, $c_\mathrm{s}$ falls. Then the reaction gets slower and the film brings more. After a short time both are equal, and @fig:coa-drop-over-the-film shows where it settles.

::: figure fig:coa-drop-over-the-film {fig=t6-10-drop-over-the-film width=1}
The concentration from the stream to the surface, for three surfaces behind the same film. A lazy surface sees nearly the stream. A greedy one sees nearly nothing. The steeper the line in the film, the larger the flux.
:::

::: derivation der:coa-resistances-add (Resistances add) {lean="none: a balance of two model fluxes"}
1. *The film* brings to each square metre the flux
$$ J = k_\mathrm{m}\,(c - c_\mathrm{s}) . $$ {#eq:coa-film}
2. *The surface* uses up
$$ J = k_\mathrm{s}\,c_\mathrm{s} . $$ {#eq:coa-surface}
In the steady state nothing piles up at the surface, so both are the same $J$.
3. *Solve each for its difference.* From the first, $c - c_\mathrm{s} = J/k_\mathrm{m}$. From the second, $c_\mathrm{s} = J/k_\mathrm{s}$.
4. *Add the two.* The unknown $c_\mathrm{s}$ drops out:
$$ c = J\left(\frac1{k_\mathrm{m}} + \frac1{k_\mathrm{s}}\right) . $$
5. *Give the whole a name.* What you see from outside is a flux and the concentration of the stream. Write $J = k_\mathrm{obs}\,c$. Then
$$ \frac1{k_\mathrm{obs}} = \frac1{k_\mathrm{s}} + \frac1{k_\mathrm{m}} . $$ {#eq:coa-in-a-row}
:::

The reciprocal of a speed is a resistance, in s/m. Many seconds for a metre is a slow road. So @eq:coa-in-a-row says: *speeds in a row do not add, resistances do.* The same rule held for the heat through a window with several layers (@thm:cdc-series). The film is one layer. The reaction is the other, although it has no thickness at all.

::: figure fig:coa-resistances {fig=t6-10-resistances width=1}
Resistances as blocks. Their lengths add. A better catalyst makes the green block shorter and leaves the grey one as it is.
:::

Look at the extremes. When $k_\mathrm{s}$ is much smaller than $k_\mathrm{m}$, the film block vanishes beside the other one, and $k_\mathrm{obs}$ is $k_\mathrm{s}$. When it is much larger, $k_\mathrm{obs}$ is $k_\mathrm{m}$. A perfect catalyst cannot do more than eat all that the film brings.

## How much is the film's part? {#sec:coa-share}

Divide @eq:coa-film by $J = k_\mathrm{obs}c$ and sort. You get
$$ \frac{c - c_\mathrm{s}}{c} = \frac{k_\mathrm{obs}}{k_\mathrm{m}} . $$ {#eq:coa-share}
On the right stands the resistance of the film as a share of the whole. On the left stands the drop over the film as a share of the whole concentration. The two are the same number. This is what the picture of the drop is good for: *the part of the drop is the part of the blame.*

::: example ex:coa-ten-times-faster (Ten times faster, and then again)
*The question.* The film has $k_\mathrm{m}$ = 0.01 m/s. A surface has $k_\mathrm{s}$ = 0.001 m/s. A better one has 0.01 m/s, and the best one 0.1 m/s. What does each step bring?

*The first surface.* The resistances are 1000 s/m for the surface and 100 s/m for the film. The sum is 1100 s/m, so
$$ k_\mathrm{obs} = \frac1{\qty{1100}{s/m}} = \qty{0.00091}{m/s} . $$
The film has $100/1100$, that is 9 percent of the resistance.

*All three.*

| $k_\mathrm{s}$, m/s | resistance of the surface, s/m | of the film, s/m | $k_\mathrm{obs}$, m/s | part of the film |
| ---: | ---: | ---: | ---: | ---: |
| 0.001 | 1000 | 100 | 0.00091 | 9 % |
| 0.01 | 100 | 100 | 0.0050 | 50 % |
| 0.1 | 10 | 100 | 0.0091 | 91 % |

From the first to the second surface the whole gets 5.5 times faster. From the second to the third the surface gets ten times faster again, and the whole gets faster by a factor of 1.8.

*Look back.* This answers the question of the opening page: not even twice. The better the catalyst already is, the less a still better one brings. Nothing is wrong with the new catalyst. It stands idle behind the film.
:::

::: figure fig:coa-slide-the-surface {fig=t6-10-slide-the-surface width=1 interactive=coa-slide-the-surface}
On the left the drop over the film, on the right the rate against $k_\mathrm{s}$. The rate climbs in a straight line at first and then bends towards the level that the film allows. On screen a slider makes the surface faster.
:::

## The film wears a mask {#sec:coa-mask}

There is a trap in this for everybody who measures rates. Suppose that the film is in charge. Then $c_\mathrm{s}$ is close to zero, and the rate is $k_\mathrm{m}c$. That is first order in $c$. It has *no* sign of the reaction in it, neither its rate constant nor its order. A reaction of second order at the surface would show first order in the experiment [@davis2003]. Somebody writes down a neat rate law, and it is the law of a layer of water.

The measured points lie on a fine line, and every one of them is right. Wrong is only the name that somebody gives to the slope. Section 10.5 shows how to find this out.

::: figure fig:coa-check-which-gate {fig=t6-10-check-which-gate width=1}
Three surfaces, P, Q and R, behind three films of the same thickness. The streams have the same concentration.
:::

::: check chk:two-gates-in-a-row
1. In which case of @fig:coa-check-which-gate is the film in charge, and in which case is the reaction? How large is $k_\mathrm{s}/k_\mathrm{m}$ for Q, where the line falls to one half?
2. A film has $k_\mathrm{m}$ = 0.03 m/s and a surface has $k_\mathrm{s}$ = 0.06 m/s. What is $k_\mathrm{obs}$? Check first in your head that it must be smaller than 0.03.
3. Somebody says: "The film takes away 20 percent of the rate." Which concentration does the surface have?
:::
