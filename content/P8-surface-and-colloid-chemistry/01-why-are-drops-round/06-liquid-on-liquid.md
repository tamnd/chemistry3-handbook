---
title: Liquid on liquid
---

Pour a little cooking oil on water. It does not mix, and it does not climb into a ball either. It lies there as a flat round eye. On clean water a drop of oil can also do something else: it runs out over the whole dish until it is too thin to be seen. Two liquids, one question. Who decides between eye and film?

## An edge between two liquids {#sec:dro-oil-meets-water}

So far each edge had air on its other side. Now there is a liquid on both sides. This edge has a price, too. It is called the **interfacial tension**, and we write it with two letters, $\gamma_\mathrm{ow}$ for oil and water.

::: figure fig:dro-interface-is-cheaper {fig=p8-01-interface-is-cheaper width=1}
Oil above, water below. A molecule at the common edge lacks its own kind on one side, but it has a neighbour of the other kind there. Drawn by hand.
:::

What do you expect for its size? In @fig:dro-interface-is-cheaper no molecule at the common edge has an empty side. The oil and the water do attract each other. So the common edge should be cheaper than the two free edges together.

This has been measured. An oil with middle-sized fat molecules has 29 mN/m against air at 20 °C [@jasper1972], and water has 72.5. The common edge of the two costs only 25.4 [@dziza2020]. Let us count what happens when the two free faces come together. The free faces cost $29.2+72.5=101.7$ mJ for each square metre. The common face costs 25.4. So 76 mJ are set free. That is not little. It is even more than the 58 mJ that hold oil to oil over the same area, for two faces of 29.2.

So the sentence "oil and water hate each other" is wrong. They attract each other. A molecule of oil at the edge even holds the water better than it holds other oil. What keeps the two apart is only that water holds *water* much better still, with $2\times72.5=145$ mJ for the same area. The oil is not pushed out by the water. It is left out.

## Eye or film {#sec:dro-spread-or-lens}

::: figure fig:dro-oil-on-water {fig=p8-01-oil-on-water width=1}
A lens of oil on water that already carries a film of oil, seen from the side. Three edges meet at its rim, and each pulls along itself. The angles are computed from the tensions 41.0, 36.9 and 20.6 mN/m [@maxwell1911].
:::

At the rim of an eye of oil three edges meet. In @fig:dro-oil-on-water they are water and air, oil and air, and oil and water. Each pulls with its own tension. The water pulls the rim outwards. The two sides of the oil pull it back in. If the two together are strong enough, they hold, and the drop is a lens. If not, there is no way to stop the rim, and the oil runs.

The same result comes from the prices. Let the oil cover one more square metre of water. One square metre of free water disappears and gives back $\gamma_\mathrm{w}$. Two new faces appear and cost $\gamma_\mathrm{o}+\gamma_\mathrm{ow}$.

::: definition def:dro-spreading (Spreading coefficient) {lean="none: a definition, a difference of three measured tensions"}
When a liquid o covers a liquid w, the energy that is set free for each unit of area is the **spreading coefficient**
$$ S = \gamma_\mathrm{w} - \gamma_\mathrm{o} - \gamma_\mathrm{ow}. $$ {#eq:dro-spreading}
If $S>0$, the liquid o spreads. If $S<0$, it stays together as a lens.
:::

For the oil of the last section on clean water we get $S = 72.5-29.2-25.4 = +18$ mN/m. It spreads.

::: figure fig:dro-spread-or-lens {fig=p8-01-spread-or-lens width=1}
The spreading coefficient of six pairs. To the right of zero the first liquid spreads on the second. Computed from the tables in [@maxwell1911], [@jasper1972] and [@dziza2020].
:::

@fig:dro-spread-or-lens has more pairs. Three things can be read from it.

*It is not the same both ways.* Olive oil spreads on clean water. Water on olive oil does not spread at all, because it would have to cover the cheap oil with its own expensive face.

*Zero is a real case.* Carbon disulfide on water gives $74.0-32.1-41.8\approx0$. The old books call its behaviour strange: it sits there as a lens and yet sends out a thin film all the time [@maxwell1911]. With a number that close to zero this is no wonder.

*The first drop changes the water.* Look at olive oil twice. On clean water $S$ is $+16.5$. Rayleigh found that the oil film brings the tension of the water down from 74.0 to 41.0 [@maxwell1911]. Put this into @eq:dro-spreading:

$$ S = \qty{41.0}{}-\qty{36.9}{}-\qty{20.6}{} = \qty{-16.5}{mN/m}. $$

So the first small drop spreads, and the second one stays a lens. That is why the fat on a soup makes eyes. The water between the eyes only looks clean. It has been covered long ago by a film that nobody can see. What a film of one layer does to the price of water is the story of Chapter 4.

## Where it matters {#sec:dro-where-it-matters}

::: figure fig:dro-where-it-matters {fig=p8-01-where-it-matters width=1}
Three places where the price of an edge does work: a tower for round shot, the last drop in the tip of a pipette, and ink that meets paper. Not to scale.
:::

*The tower.* In 1782 William Watts of Bristol took a patent on a way to make round shot. Liquid lead ran through a sieve high up in a tower and fell. The drops became round as they fell, got solid, and landed in water. A tower of 40 m was high enough for balls of about 2.4 mm [@wikipediashottower2026]. No tool gave them their form. The edge did it, and it did so better than a mould. (Lead is a poison, also as dust and vapour [@atsdrlead2020]. This page is history and nothing to try.)

*The tip of a pipette.* When a glass pipette has run out, a little liquid stays in its tip. The tip is much narrower than $l_\mathrm{c}$, so weight cannot win there. The makers know this. The line on the glass is set so that the volume that runs *out* is right, and the last drop belongs to the glass.

*Ink on paper.* The ink of a printer leaves as a drop that is much smaller than a millimetre. In flight it is a ball, for all that you know from @eq:dro-weight-against-edge. On the paper a new question begins: does the ink creep along the fibres or stay where it landed? This is a matter of three edges again, and now one side is a solid. Chapter 3 begins there.

::: check chk:liquid-on-liquid
1. The tensions of two liquids against air are 50 and 20 mN/m, and their common edge costs 15. Which one spreads on the other? Compute both cases.
2. A common edge would have a *negative* price. What would the two liquids do?
3. A cook sees round eyes of fat on a soup. She adds one more drop of oil far from the eyes. Does it run out into a film? Give the reason.
:::
