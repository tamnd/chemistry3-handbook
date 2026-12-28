---
title: From the melt
---

A foundry pours liquid metal into a mould. Glass, ice and a chocolate bar come on the same way. It is the oldest route to a solid with a form, and it looks simple: the liquid takes the form, and then it gets stiff. What happens in between?

## The race from the wall {#sec:rte-race}

In a melt that cools, small crystals start at many places and grow until they meet (@sec:spo-many-starts). This much you know. But a real mould is not cold everywhere. The wall is cold, and the middle stays hot for a long time. So the solid does not come from everywhere. It comes from the wall.

::: figure fig:rte-seeds {fig=m3-11-seeds-in-a-melt interactive=rte-seeds-in-a-melt width=1}
A cut through a bar between two cold walls. First a skin of small grains, then long grains that run inwards, at last round ones in the middle. A flat model with invented starts.
:::

*First the skin.* At the wall the melt is chilled all at once. Crystals start everywhere on it, and none of them gets far. The skin has small grains.

*Then the race.* The next atoms find crystals that are there already, so they need no new start. The crystals of the skin grow inwards, against the way of the heat. Some of them grow faster in this direction than their neighbours, because of the way they happen to lie. They pass the others and close the way for them. So few long grains win the race.

*Last the middle.* Bits of crystal float there, and some have broken off from the walls. When the melt around them has cooled enough, they grow on all sides at once. They become round grains, and the long ones run into them and stop.

Not each casting has all three. But when you see long grains that point inwards from an edge, you may say: here heat left through this edge.

## Slow and fast {#sec:rte-slow-and-fast}

Two things go on at the same time in a cooling melt: new crystals start, and old ones grow. The slower the cooling, the more time an old crystal has before new ones start beside it. A liquid that is a little too cold for a liquid can wait for long without a start (@sec:ice-small-start). A liquid that is much too cold starts at once and in thousands of places.

::: figure fig:rte-slow-and-fast {fig=m3-11-slow-and-fast width=1}
The same melt, cooled slowly and fast. Few starts give few large grains, many starts give many small ones. Models at one scale.
:::

So slow cooling gives large grains, and fast cooling gives small ones. A founder can use a second trick: some fine foreign dust in the melt, on which crystals start easily. This gives small grains also in a thick piece that nobody can cool fast.

And how fast is fast? Heat wanders through a solid like a drunken walker, and its clock is $t = L^2/D_\mathrm{th}$. The *thermal diffusivity* $D_\mathrm{th}$ says how fast warmth spreads. Volume T2 has it in full.

::: example ex:rte-cooling (A bar and a drop)
*Given.* Steel with one percent of carbon has $D_\mathrm{th} = \qty{1.17e-5}{m^2/s}$ [@wikipediathermaldiffusivity2026]. How long does heat need from the middle of a bar of 10 mm to its face? And how long in a drop of 50 µm?

*The bar.* The way is half the thickness, 5 mm:
$$ t = \frac{(\qty{5e-3}{m})^2}{\qty{1.17e-5}{m^2/s}} = \qty{2.1}{s} . $$

*The drop.* The way is 25 µm. This is 200 times shorter, so the time is 40,000 times shorter: $\qty{5.3e-5}{s}$.

*Look back.* This is only the time for heat to get to the surface. The surface must give it away as well. For the bar in water and still more for a drop in the air this second step can be the slower one. So take the numbers as the least time and not as the true one. What holds is the square: ten times thinner can be a hundred times faster.
:::

::: figure fig:rte-heat-out {fig=m3-11-heat-out-of-a-drop width=1}
Time for heat to come from the middle to the surface, against the thickness, for four metals. All lines have the slope 2.
:::

## So fast that no crystal comes {#sec:rte-too-fast}

What if the melt is stiff before the first crystal has started? Then the atoms stay where they were in the liquid. The solid has no pattern, and so it has no grain and no border. It is a glass.

Window glass does this at any speed that a glassmaker uses, for its atoms hang together in a net and find a pattern only with difficulty. The atoms of a metal are single balls. They fall into a pattern almost at once. In 1960 a group in California cooled an alloy of gold and silicon by about a million kelvin in a second, and got the first metallic glass [@wikipediaamorphousmetal2026].

Our clock tells you what shape such a piece must have. At this speed a fall by 1000 K takes a thousandth of a second. In this time heat comes $\sqrt{D_\mathrm{th}t} = \sqrt{\qty{1.17e-5}{m^2/s}\times\qty{1e-3}{s}} = \qty{0.11}{mm}$ far, if we take the number of steel. So a thick piece is out of reach, and the early metallic glasses were thin ribbons, foils and wires.

Note what this does *not* say. A drop of common steel that cools fast is still full of crystals. They are only small. Fast cooling makes small grains, and only for some alloys no grains.

## A skin of larger ions {#sec:rte-larger-ions}

A glass has no pattern, and still you can change it after it has got its form. Remember the glass of Chapter 1 that lay on the shelf until a phone needed it (@sec:phn-waiting). It was made strong by an exchange.

Many glasses hold sodium ions. They sit in gaps of the net, and when the glass is hot they can hop from gap to gap. Now let the finished plate lie in a hot bath that holds potassium ions. At the face an ion of sodium leaves, and an ion of potassium takes its place. A sodium ion has a radius of 102 pm, one of potassium has 138 pm [@wikipediaionicradius2026]. So its volume is $(138/102)^3 = 2.5$ times as large. The gap was not made for such a guest, and the net is too stiff to give way.

::: figure fig:rte-larger-ions {fig=m3-11-larger-ions-in-a-skin width=1}
Left: a glass near its face. Larger ions have taken the places of smaller ones and press the skin sideways. Right: the stress through a plate of 0.7 mm, a model with chosen numbers.
:::

The skin wants to be wider than the inside allows. So the skin is under pressure, and the inside is under a pull that holds it. You have met this in a tempered pane (@sec:tou-glass-under-pressure). There the heat did it. Here the ions do it, and the plate need not cool fast at all. That is good for a thin plate. By the square of our clock the middle of a plate of 0.7 mm cools 73 times sooner than that of a pane of 6 mm. It is almost as quick as its face, so fast cooling would leave little stress in it.

::: example ex:rte-pressed-skin (How much does the inside pull?)
*Given.* A plate is 0.70 mm thick. On each side a skin of 0.05 mm has a pressure of 600 MPa. We chose these numbers. The largest pressure that one reads of is 690 MPa [@wikipediachemicalglass2026].

*The balance.* Nobody holds the plate, so the forces of a cut must add up to zero. For each metre of the cut the two skins push with $2\times\qty{5e-5}{m}\times\qty{600e6}{Pa} = \qty{6.0e4}{N}$. The inside is 0.60 mm thick. Its pull is
$$ \sigma = \frac{\qty{6.0e4}{N/m}}{\qty{6.0e-4}{m}} = \qty{100}{MPa} . $$

*Look back.* The skin is a seventh of the plate, and it has six times the stress of the inside. A scratch that ends in the skin is held shut. A scratch deeper than 0.05 mm comes to a region that pulls. So the skin is worth much, and it is thin.
:::

One reads that such a glass is six to eight times as strong as the common glass of a window, and that it loses this at each deep scratch [@wikipediachemicalglass2026]. The formula of the whole plate has hardly changed. What has changed is a skin of a twentieth of a millimetre and the order in which things were done. That is the lesson of this chapter once more.

## What the last liquid keeps {#sec:rte-last-liquid}

Put a carton of juice into the freezer and take it out when it is half solid. The ice at the outside is pale. The liquid in the middle is dark and sweeter than any juice. The ice has let the sugar out.

A crystal in a melt does the same with a foreign atom that fits badly. It takes only a share $k$ of what the liquid next to it holds. The rest stays in the liquid, and there is less and less liquid.

::: derivation der:rte-last-liquid (What the last drop holds) {lean="none: a balance that needs an integral, the text says each step"}
1. Let $f$ be the share that is still liquid, and $C$ the content of the foreign kind in it. At the start $f = 1$ and $C = C_0$.
2. Let a thin layer of the liquid become solid, so that $f$ falls by a small $\mathrm{d}f$. The layer takes along $k\,C\,\mathrm{d}f$ of the foreign kind.
3. We assume two things. Nothing moves any more in the solid. And the liquid is always well mixed.
4. What the liquid holds in all is $C f$. So the balance is $\mathrm{d}(Cf) = k\,C\,\mathrm{d}f$.
5. The left side is $C\,\mathrm{d}f+f\,\mathrm{d}C$. Sort the terms:
$$ \frac{\mathrm{d}C}{C} = (k-1)\,\frac{\mathrm{d}f}{f} . $$
6. Both sides are logarithms, and with the start of step 1 we have
$$ C = C_0\,f^{\,k-1} . $$ {#eq:rte-last-liquid}
7. *Test.* For $k = 1$ the crystal is not picky, and $C$ stays $C_0$. For $k < 1$ the exponent is negative, and $C$ grows without end when $f$ goes to zero. That cannot be true for the last drop of all. Before this happens, the liquid is so full of the foreign kind that a second phase appears.
:::

Books call it the Scheil equation [@wikipediascheil2026]. Take a metal with one percent of a guest and $k = 0.2$, which are chosen numbers. When half of the melt is solid, the liquid holds 1.7 percent. When nine tenths are solid, it holds 6.3 percent, and with the last hundredth of liquid 40 percent.

::: figure fig:rte-last {fig=m3-11-last-liquid width=1}
Left: a crystal in the form of a tree, with the last liquid between its arms. Right: the content of the liquid from the formula, for one percent at the start.
:::

Where is the last liquid? It is where the grains meet, and between the arms of each grain. For most crystals in a metal do not grow as smooth balls. They send out arms, and the arms send out arms, like a fir tree [@wikipediadendritemetal2026]. So the foreign atoms sit at the borders of the grains, though nobody put them there. If they form something brittle, a crack finds a ready way through the whole piece.

## One start and no more {#sec:rte-one-start}

Now turn the story round. You want no borders. Then only one crystal may start. A small crystal, the *seed*, touches the melt and is drawn away from it so slowly that the liquid finds only this one to grow on (@sec:mks-pull). This is how rods of silicon are made, and large clear crystals of alumina too. The clear plate of our parcel is a slice of such a crystal. It costs much, because the slow way is the only one.

::: figure fig:rte-check-edge-or-middle {fig=m3-11-check-edge-or-middle width=1}
For the first question below. Three cuts through three bars, each from one wall to the other. Invented patterns.
:::

::: check chk:from-the-melt
1. In @fig:rte-check-edge-or-middle you see bars P, Q and R. One cooled from both walls, one only from the wall on the left, and one everywhere at the same time. Which is which?
2. A plate is made half as thick. By what factor does the time change in which heat gets out of its middle? What do you expect for the size of the grains?
3. An ice cube from the freezer is clear at the outside and white in the middle. Where was the last liquid, and what did it keep?
4. Somebody puts *smaller* ions into the places of the larger ones in the skin of a glass. Is the skin pressed or pulled then? Is the plate stronger or weaker?
:::
