---
title: Lighting and going out
---

The cold tank stays cold, and the hot tank stays hot. Then how did our tank ever get from one to the other? Somebody turned the feed.

## The line moves {#sec:hys-the-line-moves}

Warm the feed from 300 to 310 K. The S does not change, because it knows nothing of the feed. The line keeps its slope and moves to the right by 10 K. All three crossings move with it: the cold one from 301 to 316 K, the middle one from 343 *down* to 332 K, the hot one from 419 to 429 K.

Look at the cold and the middle one. They come towards each other. In the moving form of @fig:hys-three-crossings you can push the line yourself. Shortly after 312 K the two circles melt into one, and then they are gone. Only the hot one is left.

## Up {#sec:hys-the-jump-up}

What does the tank do? It is cold, and it sits on the cold crossing. As long as this crossing exists, the tank goes along with it. When it is gone, the tank has nowhere to stay. More heat is made than removed, everywhere up to the hot crossing.

::: figure fig:hys-jump-up {fig=t6-05-jump-up width=1}
The temperature of a tank that starts cold, while the feed gets warmer over many hours. At 312 K of feed the tank jumps.
:::

> **What this means in a vessel.** Here the jump is a line on paper. In a real vessel a jump of a hundred degrees is a danger. The pressure climbs, the liquid may boil, and something else may begin to react. Chapter 6 is about it. No vessel is ever sent over this edge to see what happens.

::: definition def:hys-ignition (Ignition) {lean="none: a definition"}
*Ignition* is the jump from the cold state to the hot one. It happens where the cold state and the middle state meet and vanish.
:::

::: example ex:hys-a-small-step (Five degrees of feed)
*The question.* The tank is cold and its feed has 310 K. Somebody changes the feed to 315 K. How much warmer does the tank get?

*Before.* The cold crossing at 310 K lies at 315.8 K.

*After.* At 315 K there is only one crossing left. It lies at 434.4 K.

*The answer.* 119 degrees, for 5 degrees of feed.

*How fast?* The computer says that the tank has 325 K after four minutes and 337 K after eight. It looks lazy. Two minutes later it has 434 K, and the fastest moment brings 13 K in one second.

*Look back.* The first eight minutes look harmless. A person who writes down one number every ten minutes sees *316*, and then *434*.
:::

This is the answer to the question of the first page. The third one is right: for a while the tank follows, and then it jumps.

## Down {#sec:hys-stays-lit}

Now the tank is hot. Somebody gets frightened and turns the feed back to 310 K. The tank goes back to 429 K. At 300 K of feed it still has 419 K. It stays lit.

::: figure fig:hys-stays-lit {fig=t6-05-stays-lit width=1}
The way back. The tank stays hot far below the temperature at which it was lit. Only below 272 K of feed does it go out.
:::

Only when the feed comes down to about 272 K do the *hot* and the *middle* crossing meet. Then the tank falls to the cold state, and it is as cold as its feed.

::: definition def:hys-extinction (Extinction) {lean="none: a definition"}
*Extinction* is the fall from the hot state to the cold one. It happens where the hot state and the middle state meet and vanish.
:::

Both jumps belong together, and people speak of **ignition and extinction** also when nothing burns with a flame.

::: example ex:hys-two-edges (Where are the two edges?)
*The question.* How do you find the edges without drawing a hundred lines?

*The idea.* At an edge two crossings melt into one. There the line only *touches* the S. So the slope of the S is exactly 1 at this point.

*Two points.* By @eq:hys-slope-made the S has the slope 1 at two places. At 324.3 K it has 12.2 K, and at 374.6 K it has 103.1 K.

*Back to the feed.* The line through a point starts at $T_0 = T - (\text{heat made})$. So
$$ T_0 = 324.3 - 12.2 = \qty{312.1}{K}, \qquad T_0 = 374.6 - 103.1 = \qty{271.5}{K} . $$

*Look back.* The tank lights at 312 K of feed and goes out at 272 K. In the 40 degrees between them the feed does not tell you where the tank is. Its past does.
:::

## The loop {#sec:hys-the-loop}

Put the way up and the way down into one graph.

::: figure fig:hys-loop-of-history {fig=t6-05-loop-of-history width=1}
Up on one road, down on another. The dashed piece is the middle state, which no slow change of the feed ever shows.
:::

The two roads make a loop (@fig:hys-loop-of-history). When the way back is not the way there, one speaks of [hysteresis]{.idx}. The word fits for magnets and for soils that get wet and dry, too. Always it means: *to know the state, it is not enough to know the present.*

You read four things from such a loop. The right edge says where the tank lights. The left edge says where it goes out. The space between them is the zone where the past counts. The height of a jump says how much heat is waiting.

Is this only a play of our model? No. A loop has been *measured*. In 2012 a group warmed a palladium foil slowly in a thin mixture of carbon monoxide and oxygen [@vogel2012]. One kind of grain after the other went over to the fast reaction, the first at 417 K and the last at 432 K. When the authors held the foil at one temperature and changed the carbon monoxide up and down, they found a loop. Between its edges the foil can be in either state, "depending on the prehistory". One thing is different there. The gas is so thin that its heat plays no part. That loop comes from molecules that take each other's places on the metal. So heat is one way to make a loop, and there are others.

::: check chk:hys-read-the-loop
1. In @fig:hys-check-read-the-loop somebody reads 290 K for the feed. Which temperatures can the tank have?
2. The feed was 320 K in the morning, and it has been brought down slowly to 290 K. Which one is it?
3. The feed then goes down to 268 K and back up to 290 K, slowly. Which one is it now?
:::

::: figure fig:hys-check-read-the-loop {fig=t6-05-check-read-the-loop width=1}
The loop, with a feed of 290 K.
:::

## Turning the pump {#sec:hys-turning-the-pump}

The feed is not the only knob. The pump sets $\tau$, and $\tau$ stands in the S. A slower flow gives the molecules more time, so the S moves to the left. A faster flow moves it to the right.

::: figure fig:hys-flow-instead-of-feed {fig=t6-05-flow-instead-of-feed width=1}
The same tank with a feed of 300 K, when only the flow changes. A slow flow lights it. A fast flow blows it out.
:::

::: example ex:hys-slower-flow (The night shift saves)
*The question.* The tank is cold, and its feed has 300 K. At night somebody turns the flow down to a third, so $\tau = \qty{300}{s}$. Is that safe?

*The new edge.* We look for the points where the new S has the slope 1. The computer finds 311.7 K, and the line through it starts at 300.6 K.

*The answer.* The edge moved from 312 K to 300.6 K. The feed has 300 K. The tank stays cold by the width of half a degree.

*Look back.* Less flow sounds gentle. But the same flow that brings A also carries the heat away. With $\tau = \qty{317}{s}$ the edge comes down to 300 K, and the tank lights although nobody touched a heater.
:::

And the other way? The hot tank with a feed of 300 K goes out when $\tau$ falls below 16 s, at about six times the flow. There the molecules do not stay long enough. We say that the flow *blows it out*, and with a candle this is meant word for word.

So the two edges are not the property of a mixture. They belong to the mixture *and* the vessel *and* the pump. An edge that was far away on Monday can be close on Tuesday, because somebody was careful with the flow.
