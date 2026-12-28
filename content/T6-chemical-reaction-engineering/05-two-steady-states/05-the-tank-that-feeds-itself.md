---
title: The tank that feeds itself
---

Our tank throws 119 degrees of heat into its outlet and buys a feed of 300 K. A thrifty person sees this and puts an exchanger between the two.

## The feed as a coolant {#sec:hys-feed-as-coolant}

In Chapter 4 this was the fourth way to handle the heat (@sec:wrm-feed-takes-heat). The hot stream leaves on one side of a wall, the cold feed comes in on the other.

::: figure fig:hys-feed-as-coolant {fig=t6-05-feed-as-coolant width=1}
The outlet warms the inlet. The numbers are those of @ex:hys-a-thin-feed. Heat goes round in a ring, and A goes straight through.
:::

Let the exchanger hand back the share $f$ of the rise. The tank then gets a feed that is warmer than $T_0$ by $f\,(T - T_0)$. What the stream carries out of the ring is only the rest:
$$ \text{heat removed} = (1 - f)\,(T - T_0) . $$ {#eq:hys-exchanger}

::: figure fig:hys-two-lines-of-a-loop {fig=t6-05-two-lines-of-a-loop width=1}
A thin feed with a rise of only 30 K. Without the exchanger the line is steep, and there is one state, the cold one. With $f = 0.75$ the line is flat enough for three.
:::

The S stays the same, and the line gets flatter (@fig:hys-two-lines-of-a-loop). A flatter line meets the S more easily. So a mixture that is too thin to stay hot by its own strength can do it with an exchanger.

::: example ex:hys-a-thin-feed (Thirty degrees are enough)
*The question.* A feed of 300 K holds so little A that its rise is only 30 K. All the rest is our tank. Can it run hot?

*Without the exchanger.* If all of A reacted, the tank would have 330 K. There $k\tau = 0.19$, and 16 percent react. That is not enough. The computer finds one state, at 300.3 K.

*With $f = 0.75$.* Three quarters of the heat come back. The heat removed has the slope 0.25. Divide both heats by 0.25. The line has the slope 1 again, and the S has the height $30/0.25 = 120$ K. That is the graph of @fig:hys-three-crossings. So the states are the same: 301.4, 342.5 and 418.7 K.

*Go round once.* The tank has 418.7 K. The feed arrives at the tank with $300 + 0.75\times118.7 = 389.0$ K, and the reaction adds $0.989\times30 = 29.7$ K. The sum is 418.7 K. What finally leaves the exchanger has $300 + 29.7 = 329.7$ K.

*Look back.* A rise of 30 K keeps a tank hot that is 119 K above its feed. The exchanger makes no heat. It only does not let it go.
:::

This is how a plant for ammonia keeps itself warm without a fire (@sec:hab-lit). And now you see the price. The exchanger brings the hot state, but it also brings the *middle* one. A tank that had one answer has three.

## A candle {#sec:hys-a-candle}

::: figure fig:hys-candle {fig=t6-05-candle width=1}
A flame that prepares its own fuel. The pool under it is wax that the flame has melted.
:::

A candle is such a ring, and you can see it (@fig:hys-candle). The flame melts the wax. The wick sucks up the melted wax, and the heat turns it into a gas. The gas burns, and this is the flame. The flame feeds itself, and it takes the heat for this out of its own product.

So a candle has two states for the same air and the same wax: lit and not lit. Now three things follow from our graph, and you know all three from life.

*A candle does not light itself.* The cold state is stable. A little warmth does not help: wax in the sun gets soft, and it does not catch fire.

*It needs one push, and then no more.* A burning match brings the tip of the wick over the ridge. After that you can take the match away. What was needed for the start is not needed to go on.

*A gust blows it out.* Air that moves too fast carries gas and heat away before they have done their work. It is the edge of @sec:hys-turning-the-pump, the one at the fast flow. When the air is quiet again, the candle stays dark. The gust is gone, and its effect stays.

The match of @fig:hys-match-and-wood is less clean as a picture, because its wood gets used up. A candle has a store of wax and draws from it as it needs. Until this store ends, it runs like a tank with a feed.

> **Look at the picture, not at a flame.** This section needs no candle on your table. A flame lights hair, sleeves and curtains.

## What a start needs {#sec:hys-start-needs-a-push}

Return to the ring with the exchanger. The feed is cold and the tank is cold, and the flow runs. Nothing happens, and it can go on like this for ever. Somebody has to bring heat from outside. How much?

::: figure fig:hys-start-needs-a-push {fig=t6-05-start-needs-a-push width=1}
The road from cold to hot. Up to the ridge at 343 K the heat must come from outside. Behind it the tank climbs on its own.
:::

*Enough to pass the middle state.* In @fig:hys-start-needs-a-push the stream carries away more than the reaction makes, all the way from 301 to 343 K. The blue gap is what somebody must pay. Behind the ridge the gap is red, and the reaction pays.

So the middle state, which nobody ever sees on a thermometer, is the most useful number of the three. It says how far a cold tank must be brought, and how far a hot tank may fall. Between 419 and 343 K our tank forgives a bad moment. It forgives no colder one.

A gust, a pause of the feed, a cold night: each of them can push the ring under the ridge. Then the tank gets colder, its feed gets colder, and they pull each other down. After this the feed may be as good as ever. The tank stays out until somebody lights it again.

Plants know this worry. Much of the work on how stable the converters for ammonia are goes back to an incident in Germany in 1989 [@cheema2018].

::: check chk:hys-tank-that-feeds-itself
1. Somebody buys a better exchanger, with $f = 0.9$ instead of 0.75. Does the middle state move up or down? What does this mean for the start?
2. After a pause of the pump the ring is cold. The feed, the flow and the exchanger are all as they were last week. A colleague says: "Then it will come back by itself." What do you answer?
3. Why does wax in the sun not begin to burn, although it is warm?
:::
