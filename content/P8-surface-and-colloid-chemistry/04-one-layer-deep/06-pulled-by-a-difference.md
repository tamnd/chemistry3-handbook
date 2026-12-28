---
title: Pulled by a difference
---

A tension that is the same everywhere moves nothing. It pulls to the left as hard as to the right. But take a surface that is cheap at one end and expensive at the other. Then the expensive end wins, and the surface starts to run.

## Which way does it run? {#sec:lyr-which-way}

::: figure fig:lyr-surface-runs {fig=p8-04-surface-runs width=1}
Water with soap at one place. The clean surface pulls harder than the one with soap, so the surface runs from the soap to the clean water. The water just below is dragged along, and deeper water flows back.
:::

::: definition def:lyr-marangoni (Marangoni flow) {lean="none: a definition of a kind of flow"}
A **Marangoni flow** is a flow that is driven by a difference of tension along a surface. The surface moves from the place with the low tension to the place with the high tension and drags the liquid below with it.
:::

A difference of tension can come from three things: from a substance at the surface, from a second liquid that dries faster than the first, and from heat, since a cold surface has more tension than a warm one (@sec:dro-the-line-falls).

::: pitfall pit:lyr-who-pulls (Who does the work?)
Put a drop of soap on water, and everything that swims runs away from it. It looks as if the soap pushed. But a surface can only pull. The clean water in front pulls with 73 mN/m, and the soapy water behind pulls with 40 or less. What moves the surface is the difference. In the words of @def:lyr-film-pressure you may call this difference a push of the layer, if you remember what it is made of.
:::

How hard is the pull on the water below? Let the tension change by $\Delta\gamma$ over the way $L$. A piece of the surface with the width $b$ feels the force $b\,\Delta\gamma$ on the area $bL$. So the pull for each square metre is $\Delta\gamma/L$. For 30 mN/m over 10 cm this is 0.3 Pa. That does not sound like much. But it acts on the thin top of the water and on nothing else, and a thin sheet of water has little mass.

## Why the waves lie down {#sec:lyr-why-the-waves-lie-down}

Now we can go back to the pond. Why does a layer of 2.5 nm stop a wave? Franklin thought that the wind slips on the oil and cannot catch the water [@mathijssen2023]. That is a part of the story, and it does not explain the trough of Pockels. In her kitchen there was no wind, and the wave died all the same.

A wave does more than lift the water. It also stretches the surface in one place and squeezes it in another. On clean water this does not matter. New molecules come up from inside, or go down, and the tension stays the same everywhere. A layer that cannot dissolve does not have this way out. Where the wave stretches it, there are fewer molecules on each patch, and the tension goes up. Where the wave squeezes it, the tension goes down. So there is a difference, and it pulls the surface back, against the wave [@mathijssen2023].

::: example ex:lyr-stiff-layer (How stiff is a layer?)
Take palmitic acid at 16 °C. Between 0.20 and 0.15 nm² for each molecule the film pressure goes from 8 to 53 mN/m. A wave stretches the surface by one percent. How much does the tension change?

*Stretching in small steps.* The share by which the area shrinks from 0.20 to 0.15 is $\ln(0.20/0.15) = 0.29$ when we add up all small steps. For this the tension changes by 45 mN/m. One percent gives $0.01\times45/0.29 = \qty{1.6}{mN/m}$.

*Look back.* On clean water the same stretch gives nothing. Now take a ripple 10 cm long. From its stretched to its squeezed place it is 5 cm, and the tension differs by about 3 mN/m. The pull is $0.003/0.05 = \qty{0.06}{Pa}$, back and forth with each wave. The surface can hardly move to the side any more. It becomes a wall, and the water rubs against it.
:::

So a layer is what clean water is not: *a skin*. Stretch it, and it pulls harder. Chapter 1 promised this place (@sec:dro-wrong-skin). The rubbing under the skin takes the energy out of small waves. Large waves have much water and little surface, and a layer does not stop them.

This also says why the calm comes when the molecules touch and not before. A flat gas is so thin that a stretch of one percent changes the tension by a few thousandths of a millinewton per metre.

## Tears in a glass {#sec:lyr-tears-in-a-glass}

::: figure fig:lyr-tears-in-a-glass {fig=p8-04-tears-in-a-glass width=1}
Wine in a glass, from the front and from the side. In the thin film the alcohol dries away first. Its tension grows, and it pulls more wine up the wall. The film collects in a ridge, and the ridge runs down as tears. The thickness of the film is drawn much too large.
:::

Somebody has poured wine, and after a minute drops run down the inside of the glass, above the wine. More drops follow, and nobody moves the glass. Who lifts the wine?

Wine is water with about a tenth of alcohol. At 23 °C water has 72.4 mN/m. With 8 percent of alcohol by mass, 50.5 mN/m were measured, and with 18 percent 39.9 [@sykes2020]. A table for 25 °C has 48.1 for 10 percent by mass [@degoede2017]. On the wet wall the wine is a thin film with much surface and little inside. Alcohol leaves it faster than water does, and what stays has more water and so a higher tension. In the glass the wine is deep, and there it stays as it was. So there is low tension below, high tension above, and the film runs *up*.

At a height of about one centimetre the film collects in a ridge. The ridge gets heavy, breaks up into drops, and they run down [@mathijssen2023]. The drying takes heat as well and cools the film, and a cold film has more tension. Measurements with a camera for heat show that this helps a good deal [@venerus2015].

::: example ex:lyr-tears (Is the pull strong enough?)
The film is about 30 µm thick and 10 mm high [@venerus2015]. A litre of wine has a mass of about one kilogram. Which difference of tension carries the film?

*The weight.* One metre of width holds $30\times10^{-6}\times0.010 = \qty{3.0e-7}{m^3}$. Its weight is $3.0\times10^{-7}\times1000\times9.81 = \qty{2.9e-3}{N}$.

*The pull.* It acts on the same metre, so $\Delta\gamma = \qty{2.9}{mN/m}$ carries the whole film. A little less is enough, for the glass holds a part of it back.

*Look back.* Pure water has 72.0 mN/m and the wine about 48. If all the alcohol left the film, the difference would be 24. So a small part of the alcohol has to go, and the wine climbs.
:::

::: remark
**How do we know?** Cover the glass. The air above the wine fills with vapour, nothing dries any more, and the tears stop [@mathijssen2023]. If the wine climbed because glass likes water, as in the tubes of Chapter 3, a cover would change nothing. The Scottish engineer James Thomson gave the right reason in 1855. Carlo Marangoni wrote on it about 15 years later, and the flow got his name.
:::

## The ring of coffee {#sec:lyr-the-ring-of-coffee}

A drop of coffee dries on the table. You would expect a brown spot, darkest in the middle, where the drop was thickest. What you find is a ring.

::: figure fig:lyr-ring-of-coffee {fig=p8-04-ring-of-coffee width=1}
Three moments of a drop of coffee. Its rim is held by the table. Water dries away at the rim and has to come from the middle, and it takes the grains along. At the end they lie where the rim was.
:::

The first half of the reason is Chapter 3. The rim of the drop holds on to small rough places and to the grains themselves. It does not move (@sec:wtn-what-holds-the-rim). So the drop cannot shrink from the side. It can only get flatter.

The second half is a balance of water. The drop is thinnest at the rim, and there water leaves too. Without new water the rim would be dry at once and would have to move in. It is held, so water flows from the middle to the rim all the time. The grains of coffee swim with it, and at the rim they stay. "Capillary flow as the cause of ring stains" is the title of the paper that worked this out in 1997 [@deegan1997]. No tension differs from place to place in this story. It is no Marangoni flow.

But a Marangoni flow can stop it.

::: figure fig:lyr-ring-stopped {fig=p8-04-ring-stopped width=1}
Two ways to get an even spot. Left: the tension is low at the rim and high at the top of the drop, and the surface carries the grains back to the middle. Right: long grains catch each other at the surface and do not reach the rim.
:::

If the surface of the drop has less tension at the rim than at the top, it runs inward and takes grains back to the middle. A drop with some alcohol does this, because it dries fast and cools unevenly. With a strong flow the grains end up in the middle, with a weaker one they lie evenly [@mathijssen2023].

There is a second way, and it needs no flow. Take long grains, three and a half times as long as thick, instead of balls. They still ride to the surface of the drop. But there each long grain bends the water around it, and two bent places attract each other. The grains make a loose net at the surface, and the net does not get to the rim [@yunker2011]. The spot dries even. Add a little soap, and the ring is back.

Who cares about a stain? People who print, because they need an even coat [@yunker2011]. Ink is a drop with grains in it, and a letter that is dark only at its edge is a bad letter.

::: check chk:pulled-by-a-difference
1. Three drops of water stand in a row and touch. The middle one gets a little soap. Which way does the surface run?
2. A thin film of water on a plate is warm at the left and cold at the right. Which way does it run?
3. Why are there no tears in a glass of water, and why are there none in a glass of pure alcohol?
4. A drop of coffee dries on a waxed plate. Its rim is not held and slides in. What does the stain look like?
:::

One question stays open in this section. How many drops of soap does a surface take before it stops running? You can find that out at home, with a boat of paper.
