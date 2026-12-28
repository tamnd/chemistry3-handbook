---
title: A warm surface is cheaper
---

When a pot of water gets hot, its tension falls on the way. At 25 °C a square metre costs 72 mJ, and at 100 °C it costs 59. Why should an edge get cheaper when it gets warmer? The answer brings in the heat that we have left out since the first section.

## The line falls {#sec:dro-the-line-falls}

::: figure fig:dro-tension-falls-with-heat {fig=p8-01-tension-falls-with-heat width=1 interactive=dro-tension-falls-with-heat}
The surface tension of water from 0 °C to the critical point at 374 °C. The points are measured values, the line is the formula of [@iapws2014].
:::

@fig:dro-tension-falls-with-heat shows measurements over the whole life of liquid water. Above 100 °C the water stands under the pressure of its own steam, so that it stays liquid. In the kitchen, from 0 to 100 °C, the line is nearly straight. It ends at zero. The formula has only three fitted numbers:

$$ \gamma = \qty{235.8}{mN/m}\;\tau^{\qty{1.256}{}}\,(1-\qty{0.625}{}\,\tau) \qquad\text{with}\qquad \tau = 1-\frac{T}{\qty{647.096}{K}}. $$ {#eq:dro-iapws}

| Temperature, °C | tension, mN/m | change for one kelvin, mN/m |
| ------------------ | ------------------ | ------------------ |
| 0 | 75.65 | −0.140 |
| 10 | 74.22 | −0.146 |
| 25 | 71.97 | −0.154 |
| 50 | 67.94 | −0.168 |
| 100 | 58.91 | −0.193 |
| 200 | 37.67 | −0.228 |
| 300 | 14.36 | −0.229 |

Table: The tension of water and its slope. Computed from @eq:dro-iapws.

Look at the size of the effect. From 25 to 50 °C the tension falls by 6 %. You may have read that warm water washes better because its tension is lower. Six parts in a hundred can hardly be the main reason. Fat that melts is a better one.

## A surface takes heat {#sec:dro-a-surface-takes-heat}

A molecule at the edge has lost some neighbours. That costs energy. But it also has more room, and it is held less strongly. It can wobble and turn in ways that a molecule inside cannot. So an edge can be arranged in more ways than the same molecules inside. In the language of P3 a surface has *entropy*.

::: figure fig:dro-surface-has-entropy {fig=p8-01-surface-has-entropy width=1}
The same molecules inside and at the edge. The grey shadows are places that a molecule reaches in a short time. At the edge there are more of them. Drawn by hand.
:::

The price $\gamma$ is a Gibbs energy, and in a Gibbs energy the entropy counts as $-TS$. The more entropy the edge has, the more its price falls when $T$ rises. So the slope of the line in @fig:dro-tension-falls-with-heat *is* the entropy. We can show this with a loop. It needs no picture of molecules.

::: derivation der:dro-film-loop (A film as a small fridge) {lean="none: a loop with the second law, for a liquid film"}
Take a film that can be opened and closed, and count one square metre of its surface.

1. Open it at the temperature $T$. You pay the work $\gamma(T)$. The film takes in the heat $q$ from the room, so that it stays at $T$.
2. Warm the film a little, to $T+\mathrm{d}T$.
3. Close it there. You get the work $\gamma(T+\mathrm{d}T)$ back. That is less than you have paid.
4. Cool it to $T$. All is as before.

You have lost the work $\gamma(T)-\gamma(T+\mathrm{d}T) = -\mathrm{d}\gamma$. What has it done? Heat was taken in at $T$ and given out at $T+\mathrm{d}T$. The film has carried heat from cold to warm, as a fridge does. If all steps are done slowly, the least work for this is $q\,\mathrm{d}T/T$ (P3 Chapter 4). So
$$ -\mathrm{d}\gamma = q\,\frac{\mathrm{d}T}{T} \qquad\text{and}\qquad q = -T\,\frac{\mathrm{d}\gamma}{\mathrm{d}T}. $$
The heats of steps 2 and 4 go in and out at nearly the same temperature. Their part of the work is as small as $(\mathrm{d}T)^2$, so it does not count.
:::

Heat taken in at a fixed temperature, divided by this temperature, is an entropy.

::: theorem thm:dro-surface-entropy (The slope is an entropy) {lean="none: it rests on the second law and on a measured slope"}
A new square metre of surface, made slowly at the temperature $T$, brings the **surface entropy**
$$ S_A = -\frac{\mathrm{d}\gamma}{\mathrm{d}T}, $$ {#eq:dro-surface-entropy}
and it takes in the heat $T S_A$. Its energy is
$$ U_A = \gamma + T S_A. $$ {#eq:dro-surface-total}
:::

Work and heat both go into the new edge. $\gamma$ is the part that somebody has to pay as work. $TS_A$ is the part that the surroundings give for nothing.

::: example ex:dro-cooling (A new surface is cold)
How much heat does one square metre of new water surface take in at 25 °C? What does this do to the litre of water that becomes a fog of 1 µm?

*Slope.* From the table, $S_A = \qty{0.154}{mJ/(m^2 K)}$.

*Heat.* $TS_A = \qty{298}{K}\times\qty{0.154}{mJ/(m^2 K)} = \qty{46}{mJ/m^2}$.

*Energy.* $U_A = 72+46 = \qty{118}{mJ/m^2}$. More than a third of the energy of the edge comes in as heat.

*The fog.* Its 6000 m² take in $6000\times\qty{0.046}{J} = \qty{2.8e2}{J}$. If no heat comes from outside, the water itself must give it. One litre gives 4.18 kJ for each kelvin, so it cools by 0.07 °C.

*Check of the slope.* @eq:dro-iapws gives 72.74 at 20 °C and 71.19 at 30 °C. The difference is $-1.55$ for 10 K, or $-0.155$ for one kelvin.
:::

So a film that is pulled out gets colder, and a film that shrinks gets warmer. The effect is small, and a real fog gets cold for another reason: its water evaporates. But the number has a use. It repairs the estimate from the first section.

## Two parts of the price {#sec:dro-two-parts}

::: figure fig:dro-two-parts-of-the-price {fig=p8-01-two-parts-of-the-price width=1}
The energy of a square metre of water surface and its two parts. The dark part is the work, the light part is the heat. Computed from [@iapws2014].
:::

In @fig:dro-two-parts-of-the-price the upper line hardly moves. From 0 to 100 °C the energy goes from 114 to 131 mJ/m². The missing neighbours cost about the same at each temperature. What changes is how the bill is split. The warmer it gets, the more is paid by heat.

Now remember how we made the estimate of 119 mJ/m². We counted broken pairs. That is an *energy*. So we must compare it with $U_A$ and not with $\gamma$. For water $U_A$ is 118. Is that a triumph?

Be careful. One number that fits proves little. Try the same with the other liquids. The last column asks which share of its hold a molecule loses when it goes to the edge.

| Liquid | $\gamma$ | heat $TS_A$ | energy $U_A$ | whole hold | share lost |
| ------------------ | ---------- | ---------- | ---------- | ---------- | ---------- |
| nitrogen, 77 K | 8.9 | 17.5 | 26.4 | 55 | 0.48 |
| hexane | 17.9 | 31.2 | 49.0 | 133 | 0.37 |
| benzene | 28.2 | 39.6 | 67.8 | 186 | 0.36 |
| methanol | 22.1 | 25.0 | 47.1 | 350 | 0.13 |
| water | 72.0 | 46.0 | 117.9 | 714 | 0.17 |

Table: Energies in mJ/m², at 25 °C but for nitrogen. The whole hold is the energy that keeps a molecule in the liquid, for the area of its place. Computed from [@webbook2026].

Molecules that have nothing to hide lose a third to a half of their hold. That is more than a sixth. The edge of a real liquid is loose. The molecules there do not only lack the ones above, they also stand further apart. Water and methanol lose much less than the others, only about a seventh. They turn at the edge and keep most of their hydrogen bonds. So the sixth was a good guess for water because two errors cancel: the edge is looser than a stack of cubes, and the molecules save more than a stack of cubes could.

This is how a rough estimate should be used. It gave the right size. When we looked closer, its *misses* told us more than its hits.

## The edge that disappears {#sec:dro-the-edge-that-disappears}

::: figure fig:dro-edge-that-disappears {fig=p8-01-edge-that-disappears width=1}
Water and steam in a closed strong cell at three temperatures. The dots stand for the density. Near 374 °C the two sides become alike, and the line between them fades. Drawn from the densities in [@webbook2026].
:::

What happens at the end of the line? In @fig:dro-edge-that-disappears the liquid expands as it gets hotter, and the steam above it gets denser. At 374 °C the two have the same density. Then there is no inside and no outside, and nobody can say to which side a molecule belongs. No neighbour is missing. So an edge can cost nothing, and it does not exist. This is the critical point of P3 Chapter 8. From the side of the tension you see it coming long before: at 300 °C four fifths of the price are gone.

This is true for every liquid. *The tension falls with the temperature and is zero at the critical point.* It gives a quick estimate, too. A liquid that is close to its critical point has a low tension. Nitrogen at 77 K is already at three fifths of its critical temperature of 126 K, and water at 25 °C is not yet at half.

::: check chk:warm-surfaces
1. A film is pulled out quickly, so that no heat can come in. Does it get warmer or colder?
2. The tension of a liquid falls from 30.0 to 28.0 mN/m between 290 and 310 K. How large are $S_A$ and $U_A$ at 300 K?
3. A friend says: "A surface has more entropy than the inside. So surfaces should form by themselves." What is missing?
4. Why must the tension be zero at the critical point? Use the word "neighbour".
:::
