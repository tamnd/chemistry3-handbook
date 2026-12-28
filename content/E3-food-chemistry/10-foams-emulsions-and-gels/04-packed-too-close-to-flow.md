---
title: Packed too close to flow
---

Oil runs, and vinegar runs. Why does the mixture stand on a spoon?

The first idea is that the yolk thickens it, as starch thickens a soup. But an egg yolk stirred into a cup of water gives yellow water. And a cook who wants a stiffer mayonnaise does not add yolk. The cook adds more *oil*, the thinnest thing in the bowl. How can that work?

## A box full of balls {#sec:yol-box}

Forget the oil for a moment and think of a box of balls. Put in a few, and each of them has room. You can stir them with a stick. Put in more, and at some point the balls touch from wall to wall. Now none of them can go anywhere, unless its neighbours move away, and they cannot either. The box of balls has become stiff, although each ball is loose.

When does that happen? If equal balls are poured in without order, and shaken, they fill at most about 64 percent of the box. In the best possible order, the one of oranges on a market stall, they fill 74 percent [@wikipediarandomclosepack2026]. In between lies the end for hard balls. More of them do not go in.

::: figure fig:yol-loose-close {fig=e3-10-loose-close-squeezed width=1}
Three shares of oil. At 30 percent the drops swim. At 64 percent they touch, and each one is held by its neighbours. At 80 percent they no longer fit in as balls. They press each other flat, and the water is only a thin film between them.
:::

Drops are not hard. When there are too many of them, they press each other flat where they touch (@fig:yol-loose-close). So more than 74 percent *can* go in. A flat drop has more border than a round one, and border costs (@sec:yol-cost). So each drop pushes back like a spring. If you push the whole thing a little, all these springs push back together. That is what makes it stand.

## More oil, more stiffness {#sec:yol-more-oil}

::: figure fig:yol-stiff {fig=e3-10-stiff-against-share width=1}
How the stiffness of an emulsion of equal drops goes with the share of oil. Up to about 64 percent it is a liquid. Then the stiffness comes abruptly and grows. The place of the corner is measured [@xu2023jamming]; the form of the curve behind it is drawn, and it has no numbers.
:::

This has been measured with drops that were all alike. Below a share of 0.64 there is hardly any stiffness. Near 0.64 it rises abruptly [@xu2023jamming]. It is the same 0.64 as for balls in a box.

Now the cup of oil. In the shop a mayonnaise has often about 80 percent of oil by mass [@wikipediamayonnaise2026]. By volume this is 82 percent, because oil is lighter: 0.92 g/mL, against about 1.03 g/mL for the rest. So it is far behind the corner, and the drops are pressed flat. *A mayonnaise is a solid made of two liquids.* It is stiff because it is full.

That gives the answers for the kitchen.

*Too thin?* More oil, if there is skin for it, makes it stiffer. More yolk brings mostly water, so there is more room, and the sauce gets softer.

*Too stiff?* A spoon of water makes room. A sauce with 82 mL of oil in 100 mL becomes a liquid that pours when about 28 mL of water have come in, since then the oil has only 64 percent.

*Too much oil?* The water has to go around all drops. With more and more oil the films get thinner. At some point they tear in many places at once, and the drops join. The mayonnaise breaks, and oil stands on a thin yellow sauce. One yolk with a spoon of vinegar makes about 32 mL, and all of this is outside the drops. With 200 mL of oil the oil has 86 percent. This is near the end, and what is short is room and not skin.

::: example ex:yol-film (How thick is a film?)
An emulsion has 80 mL of oil in 100 mL, in drops of 3.4 µm. Suppose that all the water lies in even films on the drops. How thick are they?

The area of the drops is
$$ A = \frac{6 \times 80\times10^{-6}\ \text{m}^3}{\qty{3.4e-6}{}\ \text{m}} = 141\ \text{m}^2 . $$
The 20 mL of water on this area are a layer of
$$ \frac{20\times10^{-6}\ \text{m}^3}{141\ \text{m}^2} = \qty{1.4e-7}{}\ \text{m} = \qty{0.14}{}\ \text{µm} . $$
Two drops share a film, so it is twice as thick, 0.28 µm. That is less than one tenth of a drop, and still a hundred skins thick.

*How true is it?* In a real one more of the water sits in the corners where three drops meet, and the films are thinner than this.
:::

## Small drops push harder {#sec:yol-small-stiff}

Why does it help to whisk longer? The drops get smaller. The spring in a drop is its border, and the push that it gives for each square metre goes like the pressure of @eq:yol-pressure, $2\gamma/r$. Half the size, twice the push.

Somebody has measured the other direction. The emulsion of @fig:yol-micrograph begins to flow when it is pushed with 99 Pa. After five hours of slow stirring this fell to 27 Pa, while the drops grew from 3.4 to 7.9 µm [@serial2022]. There was as much oil in it as before.

::: example ex:yol-heap (How high can it stand?)
A step of a soft solid begins to sink into itself when the push of its own weight, $\varrho g h$, gets about as large as the push at which it flows. How high is a step of the fresh emulsion, and of the stirred one? Take 940 kg/m³.
$$ h = \frac{99\ \text{Pa}}{940\ \text{kg/m}^3 \times \qty{9.81}{}\ \text{m/s}^2} = \qty{0.011}{}\ \text{m} . $$
So about 1 cm. With 27 Pa it is 3 mm.

*What this means.* The first one stands on a plate as a soft heap. The second one runs flat. Nobody added or took anything. This is a rough rule and good to a factor of two.
:::

::: check chk:yol-oil-or-water
1. An emulsion has 50 percent of oil. Is it stiff? Would you expect that whisking makes it stiff?
2. A light mayonnaise has only 50 percent of oil, and it stands on the spoon. What must be in its water?
3. Two emulsions have the same 80 percent of oil. One has drops of 2 µm and the other one of 8 µm. Which is stiffer, and by about which factor?
:::

**Look back.** Below about 64 percent of drops an emulsion runs. Above it the drops hold each other, and more oil makes it stiffer. So the yolk does not hold the cup of oil by dissolving it. It gives the skins, and the crowd does the rest. Now put air where the oil was.
