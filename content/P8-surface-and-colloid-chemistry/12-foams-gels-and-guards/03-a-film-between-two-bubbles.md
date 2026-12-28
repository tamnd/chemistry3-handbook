---
title: A Film between Two Bubbles
---

Two bubbles in a foam want to be one. Together they would have less surface, and surface costs. Between them stands a wall of water, and it can become thinner than anything that you own. *What holds it open?*

## Head, water, head {#sec:fom-head-water-head}

::: figure fig:fom-film-cut {fig=p8-12-film-cut-open width=1}
A soap film, cut open. Each of the two faces is a full layer of soap, with the tails in the air and the heads in the water. This water is the rest of the liquid from which the film was made.
:::

A film of soap water is two layers of Chapter 4, back to back, with water between them (@fig:fom-film-cut). At first the water is some micrometres thick, a thousand times more than the soap. Then it runs out, downwards and to the edges. So the film becomes thinner by itself, and the question is only where this stops.

How do you measure a wall of water without touching it? You look at it.

## Colour is a ruler {#sec:fom-colours}

Light falls on the film. About 2 percent of it come back from the front face, and about 2 percent from the back face. The second part has walked through the water and back, so it is late. If it comes back in step with the first part, the two add up. If it is out of step, they cancel.

There is one more thing, and it is strange. When light in air comes back from water, its wave is turned over. When light in water comes back from air, it is not. *So the two parts are out of step from the start, even when the film has no thickness at all.* Light that comes straight at the film and has the wavelength $\lambda$ in air is then

$$ \text{bright at}\quad 2\,n\,h = \left(m+\tfrac12\right)\lambda , \qquad \text{dark at}\quad 2\,n\,h = m\,\lambda , \qquad m = 0, 1, 2, \dots $$ {#eq:fom-colour}

with the thickness $h$ and the refractive index $n = 1.333$ of water. The film is brightest for green light of 550 nm at 103 nm, and dark at 0, at 206 and at 413 nm. For blue and red the places are others, and so white light comes back with a colour.

::: figure fig:fom-colours {fig=p8-12-colours-of-a-film interactive=fom-colours-of-a-film width=1}
The colour of a soap film in white light against its thickness, computed for light that comes straight at it. Below, how much of three pure colours comes back. On the website you move the thickness.
:::

| Thickness, nm | What you see | Thickness, nm | What you see |
| ---: | :------------ | ---: | :------------ |
| below 30 | dark grey, then black | 280 to 300 | green |
| 80 to 110 | white | 320 to 340 | yellow |
| 130 to 140 | straw yellow | 370 to 380 | pink |
| 160 to 170 | brown to orange | 430 | blue |
| 190 to 200 | purple | 480 to 500 | green |
| 220 to 240 | blue | 550 to 580 | pink |

Table: Colours of a soap film, computed by us with daylight and a model of the eye. Names of colours are a matter of taste, and the light of your lamp moves them.

Read the table from the thick end. Pink and green come back again and again, paler each time. Below 200 nm there is a clear order: purple, brown, yellow, white, and then nothing. *White is the last sign before black.* In an upright film the water runs down, so the colours lie in bands across it, and the thinnest band is at the top.

That is the answer to the forecast at the start of the chapter. The film gets thin at the *top* first, and before it breaks there is often a *black* patch there, with a sharp edge. It looks like a hole. It is the thinnest wall that you will ever see, or rather not see.

::: figure fig:fom-black {fig=p8-12-black-film width=1}
Why the thinnest place is dark and still there. Left, a film of 103 nm: the late wave is in step with the one that was turned over. Right, a film of 5 nm: no wave is late, and the turned one cancels the other.
:::

::: example ex:fom-black (How much water is in a black film?)
*Question.* Films with enough salt end at about 4 nm, and films with little salt at some tens of nanometres [@wikipediasoapfilm2026]. How much of it is water?

*Plan.* Take away the tails. A stretched tail with twelve carbons is 1.67 nm long (Chapter 8).

*Work.* Two stretched tails are 3.3 nm. A film of 4 nm has 0.7 nm left for two layers of heads and the water at them. That is as thick as two or three molecules of water. A film of 50 nm still has more than 45 nm of water in it.

*Check.* At 4 nm @eq:fom-colour is far from the first bright place. Green light comes back with 0.03 percent, against 8 percent for the best thickness. That is black.

*What it means.* The two black films are two different things. The thick one is held open by something that reaches far. The thin one is two layers of soap that lie head to head.
:::

## The push between two faces {#sec:fom-push-between}

What reaches far? You know it from Chapter 11. The heads of our guide have a charge, so each face has its cloud, and two clouds push. The film is the gap between two grains, with air for grains.

::: definition def:fom-disjoining-pressure (Disjoining pressure) {lean="none: a definition"}
The **disjoining pressure** $\Pi_\mathrm{d}(h)$ is the pressure with which the two faces of a thin film push each other apart at the thickness $h$. It is the sum of the push of the clouds, the pull between the two sides, and the push of the layers when they touch. It is zero for a thick film.
:::

The push of the clouds is @eq:dlv-pressure. The pull is $A_\mathrm{H}/(6\pi h^3)$, the pull of two flat walls. When the soap layers touch, a steep wall stops everything. Added up they make the curves of @fig:fom-pressure.

::: figure fig:fom-pressure {fig=p8-12-pressure-in-a-film width=1}
The push between the two faces of a film with a charge, in water with 10 mmol/L and with 100 mmol/L of salt. Computed for 100 mV and $A_\mathrm{H} = 3.7\times10^{-20}$ J. The dashed line is the suction of 100 Pa at the top of a film 1 cm high. The scale goes in steps of ten above zero and below zero. In the grey part the two layers of soap touch, and there our sum does not hold.
:::

Now hang the film up. At a height $H$ above the liquid, the water in the film is pulled down with $\rho g H$. For 1 cm this is 98 Pa. The water runs out until the push between the faces holds against it. In @fig:fom-pressure you go along the dashed line from the right until you meet the curve. With 1 mmol/L of salt this is at 65 nm, and with 10 mmol/L at 25 nm. *There the film stands. It has stopped, and with 10 mmol/L it is nearly black.*

With 100 mmol/L nothing holds the film before 7 nm. The salt has pulled the clouds in, and on the way down the two sides even pull each other. How the last few nanometres go, our sum cannot say, because it knows no heads and no molecules of water. Real films with much salt are found at about 4 nm, where the two layers touch. *The same salt that makes clay sink makes the film thinner.* But grains that fall together stick, and this film goes on living. Its last guard is the soap itself.

## Why does it not break? {#sec:fom-why-not-break}

A thin film should break at the smallest accident. Three things speak against it.

*It mends itself.* Stretch one place. The same soap now covers more surface, so the layer is thinner there and the tension is higher (@sec:lyr-which-way). The place with the higher tension pulls the surface from all sides towards itself, and the surface drags water along (@def:lyr-marangoni). *So water flows to the place that is thin, and it does so by itself.*

::: figure fig:fom-heals {fig=p8-12-film-heals width=1}
A thin place in a film. Fewer heads for each square nanometre mean more tension. The surface runs towards the thin place and takes water with it.
:::

Pure water has nothing of this kind. All its surface has one tension, thick or thin, and no place calls for help. That is why water by itself makes no foam.

*A hole is dear.* Think of a round hole of radius $R$ in a film of thickness $h$. It takes away the area $2\pi R^2$ on the two faces and brings the wall $2\pi R h$. The price is
$$ E = 2\pi\gamma\left(Rh - R^2\right) , $$ {#eq:fom-hole}
and it is highest at $R = h/2$, where it is $\tfrac{\pi}{2}\gamma h^2$. A smaller hole closes, a larger one runs open. With 30 mN/m a film of 50 nm asks for 29,000 $k_\mathrm{B}T$, and one of 4 nm still asks for 180. No push from the water can pay that. *A film of water does not break because it is thin. It breaks because it has nothing that stops it on the way to zero.*

*And it is still.* A black film has lost its water, so nothing flows in it any more. A thick film is on the move, and each stream in it can tear a thin place open.

So thick and lasting are two things. A good film gets thin, stops and stays for minutes [@wikipediasoapfilm2026]. A thick one is only young. In air there is one more enemy, which takes the water from both kinds. It dries.

When a hole does open, it is over fast. The edge runs at $\sqrt{2\gamma/\rho h}$ [@wikipediasoapfilm2026]: 8 m/s for a film of 1 µm, and 24 m/s for one of 100 nm. A bubble as large as an apple is gone in about a hundredth of a second.

::: check chk:fom-film (Check yourself)
1. A film shows, from the top down, black, white, straw yellow, purple, blue. How thick is it at the purple band?
2. Table salt goes into the soap water. Does the last film become thicker or thinner?
3. Why does the film look black in the light that comes back, and what do you see when you look *through* it?
4. In @eq:fom-hole a hole of radius $h/4$ has opened by chance. What does it do next?
:::
