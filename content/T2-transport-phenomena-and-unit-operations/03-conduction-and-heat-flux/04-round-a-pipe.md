---
title: Round a pipe
---

Hot water goes through a pipe in a cold cellar. The pipe has a coat of foam. A coat on a pipe is not a flat layer: outside it is wider than inside.

## The ring grows {#sec:cdc-ring}

Follow the heat on its way out. All of it goes through the inner ring of the foam, and later all of it goes through the outer ring. The outer ring is longer, so each square metre of it gets less (@fig:cdc-ring-area-grows). The *total* stays the same and the *flux* falls.

::: figure fig:cdc-ring-area-grows {fig=t2-03-ring-area-grows width=1}
The same heat crosses rings that get longer and longer. Twice the radius means twice the area and half the flux. So the temperature falls steeply near the pipe and gently far out.
:::

So one thing has to change against the flat wall. Do not follow the heat for each square metre. Follow the heat for each metre of pipe, $\dot Q/L$, in W/m. This number is the same at every radius.

::: theorem thm:cdc-pipe (The coat of a pipe) {lean="none: an integral in a model of a round coat"}
A round coat goes from the radius $r_1$ to the radius $r_2$. In the steady state the heat that goes through it for each metre of length is
$$ \frac{\dot Q}{L} = \frac{2\pi\lambda\,(T_1 - T_2)}{\ln(r_2/r_1)} . $$ {#eq:cdc-pipe}
:::

::: proof
The ring with the radius $r$ has the area $2\pi rL$. With Fourier's law, $\dot Q = -\lambda\,2\pi rL\;\mathrm dT/\mathrm dr$, and $\dot Q$ is the same for all $r$. Bring $r$ to one side:
$$ \mathrm dT = -\frac{\dot Q}{2\pi\lambda L}\,\frac{\mathrm dr}{r} . $$
Add up all these small falls from $r_1$ to $r_2$. The area under $1/r$ is $\ln(r_2/r_1)$ (@eq:are-log). So $T_1 - T_2 = \dot Q\,\ln(r_2/r_1)/(2\pi\lambda L)$, and this is the claim.
:::

The logarithm says that only the *ratio* of the radii counts. From 1 cm to 2 cm the foam holds back as much as from 2 cm to 4 cm. For the second step you need twice as thick a layer and three times as much foam (@fig:cdc-profile-in-a-shell).

::: figure fig:cdc-profile-in-a-shell {fig=t2-03-profile-in-a-shell width=1}
The temperature in a flat layer and in a round coat of the same thickness. The flat one has a straight line, the round one a curve that is steep inside. Computed.
:::

## What each centimetre is worth {#sec:cdc-lagging}

::: example ex:cdc-pipe (One metre of hot pipe)
A pipe is 6 cm wide, so $r_1 = 3$ cm. Its surface is 100 K hotter than the air of the cellar. The foam has $\lambda = 0.04$ W/(m K), and the air at a surface takes 10 W/(m² K). What does one metre of pipe lose with 2 cm of foam?

For one metre there are two resistances in a row. The foam has $\ln(r_2/r_1)/2\pi\lambda$, and the air at the outside has $1/(2\pi r_2h)$. With $r_2 = 5$ cm:
$$ \frac{\ln(5/3)}{2\pi\times\qty{0.04}{W/(m.K)}} = \qty{2.03}{K.m/W} , $$
$$ \frac{1}{2\pi\times\qty{0.05}{m}\times\qty{10}{W/(m^2 K)}} = \qty{0.32}{K.m/W} . $$
The sum is 2.35 K m/W, and the loss is $100/2.35 = 43$ W/m.

| Foam | Loss in W/m | Saved by this step |
| ---: | ---: | ---: |
| 0 | 188 | |
| 1 cm | 65 | 123 |
| 2 cm | 43 | 22 |
| 5 cm | 24 | 18 |
| 10 cm | 17 | 8 |
| 20 cm | 12 | 5 |

*Look back.* The first centimetre saves two thirds of the loss. The last 10 cm save 5 W/m, and they need more foam than all steps before them. On a flat wall 20 cm would do nearly twice as much as 10 cm. On this pipe they do only 1.4 times as much, because the outer rings are so wide.
:::

::: figure fig:cdc-lagging-helps-less {fig=t2-03-lagging-helps-less width=1}
The loss of one metre of the pipe against the thickness of the foam. The first centimetre does the most. Computed.
:::

When do you stop? The heat that you save has a price, and the foam has one. Go on until the next centimetre costs more than it saves in the years that the pipe is used. This is the same way to think as in the last chapters of Volume T1: a cost that falls and a cost that rises have a best point between them.

## A coat that makes it worse {#sec:cdc-thin-wire}

Now make the pipe thin as a thread. A wire has a radius of 1 mm, and its surface is 40 K hotter than the air. A coat with $\lambda = 0.04$ W/(m K) holds heat back. But the coat also makes the surface larger, and a larger surface gives more heat to the air. For a thin wire the second effect wins at first.

::: figure fig:cdc-thin-wire-paradox {fig=t2-03-thin-wire-paradox width=1}
Heat that leaves one metre of a thin warm wire, against the thickness of its coat. Up to 3 mm each layer of the coat makes the loss *larger*. After that it falls again, but slowly. Computed.
:::

The bare wire gives 2.5 W/m. With 3 mm of coat it gives 4.2 W/m, and only a coat of 5 cm brings it back to 2.5 W/m. The top of the curve is where the outer radius is $\lambda/h$, here 4 mm. In exercise @exr:cdc-thin-wire you find out why.

Is this only a trick with numbers? No. For a wire in a wall it is good news. Its plastic coat keeps fingers away from the current, and at the same time it helps the wire to stay cool. For a house pipe it does not matter, because its radius is larger than 4 mm to begin with. From there each millimetre of foam saves heat.

::: check chk:round-a-pipe
1. A coat of foam goes from 2 cm to 4 cm radius. Up to which radius must a second coat of the same foam go, to hold back the same again?
2. In the steady state 24 W leave each metre of a pipe with $r_1 = 3$ cm and $r_2 = 8$ cm. How large is the heat flux at the inner ring and at the outer ring?
3. For which of these does a thin coat of foam save heat: a wire of 1 mm radius, or a pipe of 10 cm radius?
:::
