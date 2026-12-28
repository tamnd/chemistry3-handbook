---
title: A cup and a room
---

You can hold a cup of warm tea in your hands and feel how it gives its heat away. A tank gives heat away, too, and through much more wall. So why does it stay warm for days? You have to ask how much wall there is *for each litre*.

## Ten times longer {#sec:rwy-ten-times-longer}

::: figure fig:rwy-cup-and-room {fig=t6-06-cup-and-room width=1}
Two cubes. The edge of the large one is ten times as long. The last line of the table is the one that decides.
:::

Take the question of the first page. The large cube has an edge ten times as long. Each of its six walls is ten times as long and ten times as high, so there is 100 times the wall. The content is ten times as long, as high and as deep, so there is 1000 times the content. And 1000 times the content makes 1000 times the heat (@fig:rwy-cup-and-room).

::: proposition prop:rwy-surface-and-volume (Surface and volume) {lean="none: school geometry; the general case is law:bat-surface-and-size"}
A cube with the edge $L$ has the surface $6L^2$ and the volume $L^3$. For each unit of volume it has the surface
$$ \frac{6L^2}{L^3} = \frac{6}{L} . $$ {#eq:rwy-surface-and-volume}
For any other shape the 6 becomes another number, and the $L$ in the denominator stays, as long as the shape stays the same.
:::

::: example ex:rwy-ten-times-longer (A litre and a cubic metre)
*The question.* How much wall does each cubic metre of content have, in a cube of 10 cm and in one of 1 m?

*The small one.* $6/0.1 = 60$, so 60 m² for each cubic metre.

*The large one.* $6/1 = 6$, so 6 m².

*Look back.* A litre in the large cube has a tenth of the wall that it had in the small one. Nobody took anything away. The litres in the middle have no wall at all, and they must send their heat through the others.
:::

Chemists know this law from the flask. There it carries the name of the size, with a third root (@law:bat-surface-and-size). It is the same law. When the *volume* grows by 1000, the edge grows by 10.

## Ten watts again {#sec:rwy-ten-watts}

What does it mean for a mixture that makes heat? In Volume T2 a mixture gave off 10 W in each litre, and a stirred wall with water behind it carried the heat away (@sec:cnv-wall-falls-behind). A stirred wall is a good one. Now let the vessel stand in still air. We take 10 W/(m² K) for such a wall. This is a round number of ours for air that moves only by itself.

::: example ex:rwy-ten-watts-again (Ten watts in still air)
*The question.* The mixture makes 10 W in each litre, all the time and at each temperature. How much warmer than the air must it be, so that the wall takes this heat?

*What to do.* In the steady state the heat made is the heat that goes through the wall. For each cubic metre 10 W in each litre are 10,000 W. So
$$ \qty{10000}{W/m^3} = \qty{10}{W/m^2/K}\times\frac{6}{L}\times\Delta T . $$

*The cube of 10 cm.* $\Delta T = 10\,000/(10\times60) = \qty{17}{K}$.

*The cube of 1 m.* $\Delta T = 10\,000/(10\times6) = \qty{167}{K}$.

*Look back.* The same mixture stands 17 degrees above the air in one cube and 167 degrees above it in the other. And we were too kind. We said that it makes 10 W at each temperature. No reaction does this. At 167 degrees more it would be far, far faster. The next section puts this in.
:::

::: figure fig:rwy-grow-the-cube {fig=t6-06-grow-the-cube width=1 interactive=rwy-grow-the-cube}
Heat for each litre against the edge of the cube, when the content is 20 degrees warmer than the air. The heat made is flat, because each litre does what it always did. What the wall takes from a litre falls and falls. On screen you make the cube larger and choose how much heat each litre makes.
:::

In @fig:rwy-grow-the-cube the two meet at an edge of 12 cm. A smaller cube is colder than 20 degrees above the air, and a larger one gets warmer. Read the graph once more and look for a warning sign at 12 cm. There is none. The mixture is the same, and so is the wall. Only the ruler has changed.

## Time grows with the edge {#sec:rwy-time-and-edge}

The tea makes no heat. It has some, and loses it. Here, too, the wall for each litre decides, and now over the *time*. A litre of water needs 4.19 kJ for each degree. In the cube of 10 cm each litre loses 0.6 W for each degree above the air. So the warmth would be gone after
$$ \frac{\qty{4190}{J/K}}{\qty{0.6}{W/K}} = \qty{7000}{s} , $$
if the loss stayed as large as at the start. This is a little less than two hours. The loss gets smaller as the water cools, so the curve bends. After this time 37 percent of the warmth is still there, and *half* of it is gone after 0.69 times this time, 1.3 hours. It is the same curve as for a reaction of first order (@fig:rwy-cooling-times).

::: figure fig:rwy-cooling-times {fig=t6-06-cooling-times width=1}
The warmth that is left in three cubes of water with edges of 7 cm, 55 cm and 3 m. We call them cup, bath and tank. A real cup has steam above it and cools faster than its model.
:::

With an edge ten times as long, the wall for each litre is a tenth, and the time is ten times as long. The time grows with the edge. So the cup keeps half of its warmth for one hour, the bath for seven, and the tank for forty.

This is the good side of the law. It lets a lake stay warm in autumn, when the puddle beside it is cold each morning. For a vessel that makes heat it has another side. The large vessel holds what it gets. A change that a cup shows after minutes needs a day to show in the tank, and a day to go away again.

## A slab, a cube, eight cubes {#sec:rwy-shapes-cool}

Size is one thing, and shape is another. In @fig:rwy-check-pancake one amount of a mixture has three shapes.

::: figure fig:rwy-check-pancake {fig=t6-06-check-pancake width=1}
The same amount in three shapes: one cube, one flat plate and eight small cubes.
:::

::: check chk:rwy-pancake
1. Which of the three shapes in @fig:rwy-check-pancake gives its heat away fastest, and which one slowest? The plate is four units long, four wide and half a unit thick. The large cube has an edge of 2, each small cube an edge of 1. All sides of all pieces lie free.
2. A friend says: "A large vessel has *more* wall than a small one. So it cools better." What is right in this sentence, and what is missing?
3. An elephant and a mouse make heat inside. Which of the two has the larger problem on a hot day?
:::

You can now scale a vessel and its heat. One thing is still missing. We let the mixture make the same heat when it gets warmer. It does not.
