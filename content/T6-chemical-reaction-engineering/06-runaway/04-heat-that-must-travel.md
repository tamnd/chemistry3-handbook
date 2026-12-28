---
title: Heat that must travel
---

In a stirred vessel each litre meets the wall sooner or later. In a pile of hay no straw moves. The heat of the middle must go from straw to straw until it comes to the outside. How warm does the middle get?

## A hill of heat {#sec:rwy-a-hill-of-heat}

::: figure fig:rwy-hay {fig=t6-06-hay width=1}
A haystack near Bran in Romania. Hay is grass that was dried first and piled up afterwards, and this order has a reason.
:::

A stack of hay looks like the most peaceful thing on a farm (@fig:rwy-hay). But hay that is piled up while it is still damp is alive. Bacteria live in it, they make heat, and the straw around them is a good blanket. When the middle is warm enough, slow reactions with oxygen go on where the bacteria stop, and they make heat, too. A stack can light itself in this way, with no match and no spark. Heaps of compost and piles of coal can do the same [@wikipediaspontaneouscombustion2026]. Farmers know this, and so they dry the grass before they stack it [@wikipediahaystack2026].

*A heap that smells of burning is a case for the fire service.* Call it from a distance. Nobody opens such a heap, climbs on it, or puts a rod or a hand into it. Air that comes into a hot heap can make it burn.

Why the middle? The straw at the outside loses its heat to the air at once. The straw in the middle has neighbours on all sides, and they are warm, too. Heat flows only where it is colder next door. So the temperature must climb from the outside to the middle, like a hill. The steeper the hill, the more heat flows out. In the steady state the slope at each place carries all the heat that is made further inside (@fig:rwy-heap-inside).

::: figure fig:rwy-heap-inside {fig=t6-06-heap-inside width=1}
The temperature through a flat heap that nobody stirs, for three sizes. The surface is as cool as the air. The top curve is the last one that exists.
:::

## A number for a heap {#sec:rwy-a-number-for-a-heap}

A heap has a race, too: heat is made everywhere, and it leaves by conduction. So we can count the rise in the same steps, and there is again one number. It has the letter $\delta$. Take the half-width $b$, from the middle to the nearest surface, and the heat conductivity $\lambda$ of the heap. In a cubic metre the heat $q_0$ is made, at the temperature of the surface. Then
$$ \delta = \frac{q_0\,b^2}{\lambda\,\Delta T_e} . $$ {#eq:rwy-heap-number}

Read it in the same way as $\psi$. Above stands what is made. Below stands what the heap can pass on when its middle is one step warmer. There is one difference. In a stirred vessel the size stands there once, and here it stands there *squared*. A heap that is twice as thick makes twice the heat for each square metre of its surface. And this heat has twice as far to go. So a heap loses against its size faster than a stirred vessel does. Its time grows in the same way: a heap that is twice as thick needs four times as long to warm up, and to cool down.

Somewhere a last hill exists here, too. David Frank-Kamenetskii worked out where. For each shape he found a limit of $\delta$, and above the limit no steady hill exists [@wikipediafrankkamenetskiitheory2026].

::: figure fig:rwy-three-shapes {fig=t6-06-three-shapes width=1}
Three shapes with the same half-width $b$ and their limits. Heat leaves the flat heap on two sides, the long round heap all around, and the ball in each direction.
:::

::: example ex:rwy-three-shapes (Three shapes)
*The question.* The limit is 0.88 for a wide flat heap, 2.00 for a long round one and 3.32 for a ball. How much thicker may a long round heap and a ball be than the flat heap, if all of them are made of the same material?

*What to do.* Only $b$ differs between them, and $\delta$ grows with $b^2$. So $b$ may grow with the root of the limit.

*The long round heap.* $\sqrt{2.00/0.88} = 1.5$ times as thick.

*The ball.* $\sqrt{3.32/0.88} = 1.9$ times as thick.

*Look back.* Each of these limits is a number for a shape. It knows nothing of hay or coal. And see that the *thickness* counts, and not the amount. The same hay, spread out over the meadow, is a flat heap with a tiny $b$. It never gets warm.
:::

At the limit the middle stands 1.2 steps above the surface for the flat heap, 1.4 for the long one and 1.6 for the ball. In the stirred vessel it was 1.0. Once more the edge lies close: one or two steps, and no more.

## Warm on purpose {#sec:rwy-warm-on-purpose}

::: figure fig:rwy-steam-from-compost {fig=t6-06-steam-from-compost width=1}
Compost in January. The steam is water that got warm in the middle of the heap and meets the cold air.
:::

A gardener uses the same law with intent. Living things in a compost heap eat the leaves and make heat. A handful of leaves on a plate stays as cool as the kitchen. A heap that is high enough holds its heat and comes to 50 to 60 °C [@wikipediacompost2026]. Then a second kind of bacteria does the work, one that likes it warm. A large heap stays so for days or weeks. A gardener turns the heap from time to time. That brings air to the bacteria. For our model it is a stirrer that turns once in a week.

::: check chk:rwy-heap
1. A flat heap has a $\delta$ of 0.3. Somebody makes it twice as thick. What is its $\delta$ now, and can it still stand?
2. A stirred vessel has a $\psi$ of 0.15. It is made twice as large in each direction. What is its $\psi$ now, and can it still stand?
3. Why does a gardener who has only a few leaves put them all on one heap, and a farmer with damp grass spreads it out?
:::

You can now say why the shape matters. All of this is physics, and it has been known for a long time. So why do vessels still run away?
