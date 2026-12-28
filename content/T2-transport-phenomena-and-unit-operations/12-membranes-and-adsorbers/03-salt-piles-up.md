---
title: Salt piles up
---

The membrane holds the salt back. Where does the salt go?

## Salt at the wall {#sec:mbr-salt-at-the-wall}

Water carries it to the wall, litre after litre, and the water goes through. The salt stays there. It cannot stay for ever, or a crust would grow. It has to go back into the stream, and against the flow the only way back is the walk by the coin. That needs a slope. So there must be more salt at the wall than in the middle of the stream.

::: figure fig:mbr-salt-at-the-wall {fig=t2-12-salt-at-the-wall width=1}
The salt in front of a membrane for three flows, computed with a still film of 62 µm. The more water goes through, the higher the salt climbs at the wall.
:::

::: definition def:mbr-polarization (Concentration polarization)
**Concentration polarization** is the rise of a held-back substance at the wall of a membrane above its value in the stream. Its measure is the ratio of the two concentrations.
:::

You know the place where this happens. It is the still film of @def:mfx-still-film. In Chapter 4 the film slowed down what went *to* the wall. Here it slows down what must come *away* from it.

::: theorem thm:mbr-polarization (The pile at the wall) {lean="none: it rests on the picture of a still film"}
Water flows through a still film to a membrane with the flux $J$, in volume for each area and time. The film has the coefficient $k = D/\delta$. In the steady state
$$ \frac{c_\mathrm w - c_\mathrm p}{c_\mathrm b - c_\mathrm p} = \mathrm e^{J/k} . $$ {#eq:mbr-pile}
Here $c_\mathrm b$ is the salt in the stream, $c_\mathrm w$ the salt at the wall and $c_\mathrm p$ the salt in the fresh water.
:::

::: derivation der:mbr-pile
Look at one thin slice of the film, and let $x$ run toward the wall. Two things carry salt. The flow brings $Jc$ toward the wall, and the walk brings $D\,\mathrm dc/\mathrm dx$ back. The difference is what goes through the membrane, $Jc_\mathrm p$:
$$ Jc - D\frac{\mathrm dc}{\mathrm dx} = Jc_\mathrm p . $$
So $c - c_\mathrm p$ has a slope that is $J/D$ times itself. A quantity with this property grows as a power of e. From the stream to the wall the way is $\delta$, so it grows by the factor $\mathrm e^{J\delta/D}$, and $\delta/D$ is $1/k$.
:::

For a good membrane $c_\mathrm p$ is close to zero. Then the ratio is nothing but $\mathrm e^{J/k}$. Two speeds stand in it: how fast the water comes, and how fast the salt can go back.

::: example ex:mbr-pile (How high is the pile?)
A stream runs along a membrane, and its film has $k$ = 2.4 × 10⁻⁵ m/s. This is our round number for a good flow. How much more salt is at the wall for 15, 30 and 60 L/(m² h)?

*One unit for both.* A flux of 1 L/(m² h) is a millimetre of water each hour. And $k$ is 2.4 × 10⁻⁵ × 3600 = 0.086 m each hour, or 86 L/(m² h).

*The factors.* $\mathrm e^{15/86}$ = 1.19, $\mathrm e^{30/86}$ = 1.42 and $\mathrm e^{60/86}$ = 2.0.

*What does it say?* At 60 L/(m² h) the wall sees twice the salt of the sea, so it sees 52 bar in place of 26 bar.
:::

## Push harder, gain less {#sec:mbr-gain-less}

The membrane does not know the sea. It knows only the water that touches it. In @eq:mbr-two-fluxes the osmotic pressure is the one *at the wall*, and this one grows with the flow. A stronger push makes a higher pile, and the higher pile pushes back.

::: figure fig:mbr-push-harder-gain-less {fig=t2-12-push-harder-gain-less width=1}
The flow against the pressure, with and without the pile. Computed for the membrane of @ex:mbr-flux and the film of @ex:mbr-pile. Both lines begin at 26 bar.
:::

| Pressure in bar | 40 | 60 | 80 | 100 | 120 |
| --- | ---: | ---: | ---: | ---: | ---: |
| flow without the pile in L/(m² h) | 14 | 34 | 54 | 74 | 94 |
| flow with the pile in L/(m² h) | 11 | 25 | 39 | 52 | 65 |
| salt at the wall in g/L | 40 | 47 | 55 | 64 | 74 |

The step from 40 to 60 bar gives 14.6 L/(m² h). The step from 100 to 120 bar gives 12.6. The curve bends, and it bends more with each step.

The pile hurts in a second way. The salt that walks through the membrane goes with the salt at the wall too. And a third way is the worst. The sea has more in it than table salt. If a salt of calcium is close to its limit in the stream, it is beyond the limit at the wall, and it falls out there as a hard crust. The membrane then has a stone on it.

## Sweep the wall {#sec:mbr-sweep}

More pressure does not help against the pile. What does? Only $k$ stands under $J$. So make the film thinner. Chapter 5 told you how: let the water run faster along the wall, or stir it.

::: figure fig:mbr-sweep-the-wall {fig=t2-12-sweep-the-wall width=1}
The gap between two membranes. On the left an empty gap with a thick film. On the right a net with threads that bend the flow and thin the film.
:::

In the rolled module this is the second work of the net between the sheets. It keeps them apart, and each thread bends the flow (@fig:mbr-sweep-the-wall). The film behind a thread starts new, and a new film is thin. But nothing is free. The net costs pressure along the roll. If the plant runs the sea water twice as fast, it pays with the pump for what it gains at the wall.

So a designer looks for the *weaker partner*. If the membrane is tight and slow, the film does not matter, and more sweeping is a waste. If the membrane is open and fast, the film decides.

Put numbers to it, at 60 bar and with our membrane. It gives 25 L/(m² h). A membrane that lets ten times as much water through gives 63, and not 250. If you take a membrane that lets twice as much through and also make its film half as thick, you get 50, twice the flow. One change pays in full only when the other one comes along. A review of 2011 looks at what new materials can still do for the energy of sea water [@elimelechphillip2011]. We read only its abstract.

::: check chk:salt-piles-up
@fig:mbr-check-pile shows the salt across a membrane with a still film on each side.

1. On which side was the sea water, left or right?
2. Which way did the water go?
3. The pump along the wall is turned off, and the pressure stays. What happens to the salt at the wall?
4. The factor $\mathrm e^{J/k}$ is 1.42. A better net makes $k$ twice as large at the same flow. What is the factor now?
:::

::: figure fig:mbr-check-pile {fig=t2-12-check-pile width=1}
For @chk:salt-piles-up. The salt against the place, from left to right through two films and the membrane. The numbers are invented.
:::
