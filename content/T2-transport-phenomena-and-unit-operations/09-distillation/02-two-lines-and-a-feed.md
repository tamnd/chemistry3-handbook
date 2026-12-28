---
title: Two lines and a feed
---

In Chapter 8 one line was enough, because we looked only at the top. Now there is a feed. It pours liquid into the middle of the tower, so below it more liquid falls than above. Can one line serve both halves?

## The upper half you know {#sec:dst-upper-line}

Draw a box round the top, down to a cut above the feed (@fig:dst-box-round-the-top). The balance is that of @sec:eqs-line, and it gives the same line:
$$ y = \frac{R}{R + 1}\,x + \frac{x_\mathrm{D}}{R + 1} . $$

::: figure fig:dst-box-round-the-top {fig=t2-09-box-round-the-top width=1}
A box round the upper part. One stream goes in and two go out. The feed is not in the box, so it is not in the line.
:::

For our column take $R = 1.65$. The line is $y = 0.623\,x + 0.358$. It starts on the diagonal at 0.95.

The feed is outside this box. So this line cannot know anything about it, and below the feed it is wrong.

## The lower half gets its own line {#sec:dst-lower-line}

Do the same from the other end. Draw a box round the bottom, up to a cut below the feed (@fig:dst-box-round-the-bottom). Now liquid $\dot n_\mathrm{L}'$ comes in from above. Vapour $\dot n_\mathrm{V}'$ and the bottom product go out. The small stroke says "in the lower part".

::: figure fig:dst-box-round-the-bottom {fig=t2-09-box-round-the-bottom width=1}
A box round the lower part. Liquid comes in from above, vapour goes up, and the bottom product leaves.
:::

The balance of A is $\dot n_\mathrm{L}'\,x = \dot n_\mathrm{V}'\,y + \dot n_\mathrm{B}\,x_\mathrm{B}$. Solve it for $y$:
$$ y = \frac{\dot n_\mathrm{L}'}{\dot n_\mathrm{V}'}\,x - \frac{\dot n_\mathrm{B}}{\dot n_\mathrm{V}'}\,x_\mathrm{B} . $$ {#eq:dst-lower-line}

This is a straight line again. Set $x = x_\mathrm{B}$ and use $\dot n_\mathrm{L}' - \dot n_\mathrm{B} = \dot n_\mathrm{V}'$. You get $y = x_\mathrm{B}$. So it starts on the diagonal, too, at the other product.

*Which of the two lines is steeper?* In the upper part less liquid falls than vapour climbs, because a part of the vapour leaves as product. So the slope is smaller than 1. In the lower part more liquid falls than vapour climbs, because a part of the liquid leaves below. So the slope is larger than 1.

Now you have two lines, and each begins at its product. Where do they meet? This depends on what the feed does when it comes in.

## What does the feed do on its tray? {#sec:dst-feed-state}

The feed can come as cold liquid, as liquid that just boils, as a mixture of liquid and vapour, as vapour, or as hot vapour (@fig:dst-feed-tray-five-ways).

- Boiling liquid goes *down*, all of it. The vapour does not notice it.
- Vapour that is just ready to become liquid goes *up*, all of it. The liquid does not notice it.
- A mixture parts. The liquid goes down and the vapour goes up.
- Cold liquid must first get warm. Some rising vapour gives it the heat and becomes liquid. So *more* liquid goes down than came in.
- Hot vapour gives heat away. Some falling liquid boils, and more vapour goes up than came in.

::: figure fig:dst-feed-tray-five-ways {fig=t2-09-feed-tray-five-ways width=1}
One mole of feed in five states. The arrows down are liquid, the arrows up are vapour. The number $q$ says how many moles of liquid the lower part gets for each mole of feed.
:::

So one number is enough. Let $q$ be the extra liquid below the feed for each mole of feed. The rest, $1 - q$, is extra vapour above it:
$$ \dot n_\mathrm{L}' = \dot n_\mathrm{L} + q\,\dot n_\mathrm{F}, \qquad \dot n_\mathrm{V} = \dot n_\mathrm{V}' + (1 - q)\,\dot n_\mathrm{F} . $$ {#eq:dst-feed-flows}

Boiling liquid has $q = 1$, vapour has $q = 0$, and half vapour has $q = 0.5$. Cold liquid has $q > 1$ and hot vapour has $q < 0$.

::: theorem thm:dst-feed-line (Feed line) {lean="none: balances over a model of a column, not a statement of mathematics alone"}
In a column with the same flows on all floors of each part, the two operating lines meet on the straight line
$$ y = \frac{q}{q - 1}\,x - \frac{x_\mathrm{F}}{q - 1} . $$ {#eq:dst-feed-line}
This *feed line* starts at $(x_\mathrm{F}, x_\mathrm{F})$ on the diagonal. Its direction depends only on $q$. For $q = 1$ it is vertical.
:::

::: derivation der:dst-feed-line (Take one line from the other) {for=thm:dst-feed-line lean="none: the steps are balances of a model"}
1. Upper line: $\dot n_\mathrm{V}\,y = \dot n_\mathrm{L}\,x + \dot n_\mathrm{D}\,x_\mathrm{D}$. Lower line: $\dot n_\mathrm{V}'\,y = \dot n_\mathrm{L}'\,x - \dot n_\mathrm{B}\,x_\mathrm{B}$.
2. Where they meet, both hold for the same $x$ and $y$. Take the second from the first:
$$ (\dot n_\mathrm{V} - \dot n_\mathrm{V}')\,y = (\dot n_\mathrm{L} - \dot n_\mathrm{L}')\,x + \dot n_\mathrm{D}\,x_\mathrm{D} + \dot n_\mathrm{B}\,x_\mathrm{B} . $$
3. The last two terms together are $\dot n_\mathrm{F}\,x_\mathrm{F}$ (@eq:dst-whole). The brackets are $(1 - q)\,\dot n_\mathrm{F}$ and $-q\,\dot n_\mathrm{F}$ (@eq:dst-feed-flows).
4. Divide by $\dot n_\mathrm{F}$: $(1 - q)\,y = -q\,x + x_\mathrm{F}$. For $q = 1$ this says $x = x_\mathrm{F}$. Otherwise divide by $1 - q$, and you have the line.
5. Set $y = x$. Then $x\,(1 - q + q) = x_\mathrm{F}$. So it crosses the diagonal at the feed.
:::

::: figure fig:dst-feed-line-fan {fig=t2-09-feed-line-fan width=1}
Five feed lines for the same feed, one for each state. Cold liquid leans to the right, boiling liquid stands upright, vapour lies flat. All of them go through the feed on the diagonal.
:::

Look at the fan (@fig:dst-feed-line-fan). The hand of a clock turns to the left as the feed gets hotter. A feed that is half vapour lies on the line $y = 1 - x$ when $x_\mathrm{F} = 0.5$.

There is a picture behind this. A feed that is partly vapour is itself a small stage. Its liquid and its vapour agree, and the point $(x, y)$ of the two lies on the curve *and* on the feed line. So the place where the feed line meets the curve is what the feed brings along.

## The frame is ready {#sec:dst-frame}

You never need the slope of the lower line. Draw in this order:

1. The curve and the diagonal.
2. The three points on the diagonal: $x_\mathrm{D}$, $x_\mathrm{F}$, $x_\mathrm{B}$.
3. The upper line from $x_\mathrm{D}$. The second point is $x_\mathrm{D}/(R + 1)$ on the left edge.
4. The feed line from $x_\mathrm{F}$, until it meets the upper line.
5. The lower line from $x_\mathrm{B}$ to this meeting point.

::: figure fig:dst-two-lines-meet {fig=t2-09-two-lines-meet width=1}
The frame of our column: $R = 1.65$ and a feed of boiling liquid. The two operating lines meet over the feed, at $x = 0.500$ and $y = 0.670$.
:::

::: example ex:dst-frame (Two frames for one feed)
Our column has $x_\mathrm{D} = 0.95$, $x_\mathrm{F} = 0.50$, $x_\mathrm{B} = 0.05$ and $R = 1.65$. Where do the lines meet when the feed is boiling liquid, and where when half of it is vapour?

*Boiling liquid.* The feed line is $x = 0.50$. The upper line has $y = 0.623\times0.50 + 0.358 = 0.670$ there. The lower line goes from (0.05, 0.05) to (0.500, 0.670), so its slope is $0.620/0.450 = 1.38$.

*Half vapour.* The feed line is $y = 1 - x$. With the upper line, $1 - x = 0.623\,x + 0.358$. This gives $x = 0.395$ and $y = 0.605$. The slope of the lower line is $0.555/0.345 = 1.61$.

*Look back.* Test the first slope with the flows. For each mole of feed half a mole leaves at the top. The reflux is $1.65\times0.5 = 0.825$ mol and the vapour is 1.325 mol. Below the feed the liquid is 1.825 mol, and the vapour is still 1.325 mol. The ratio is $1.825/1.325 = 1.38$, too.
:::

When the feed brings vapour, the meeting point lies lower on the upper line, and so nearer to the curve. The steps between line and curve get smaller there. Vapour in the feed saves heat in the boiler, but it takes room away between the lines. We come back to this trade in @sec:dst-least-reflux.

::: check chk:two-lines-and-a-feed
1. Which streams go through the box round the bottom? Which stream of the tower is in neither of the two boxes?
2. A feed has $x_\mathrm{F} = 0.40$ and a quarter of it is vapour. Write down its feed line.
3. The lower line has the slope 1.5 and $x_\mathrm{B} = 0.02$. How many moles of liquid fall for each mole of bottom product?
4. Somebody draws a lower line that is flatter than the diagonal. What would this say about the bottom product?
:::
