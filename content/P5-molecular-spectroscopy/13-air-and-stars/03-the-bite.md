---
title: The Bite
---

## Three colours, three heights {#sec:sky-three-heights}

Think of thick fog. In it you see your friend beside you, but not the house across the street. What do you see in the place of the house? Fog, and it is the fog that is some steps in front of you. The fog behind it is there as well, but its light does not reach you.

A satellite that looks down at 667 cm⁻¹ looks into fog. At 900 it looks through clear air (@fig:sky-where-from).

::: figure fig:sky-where-from {fig=p5-13-where-does-this-light-come-from width=1}
Three places of the spectrum, and three heights. Left, the heat light above a mean day, calculated with our small model. In the middle, the column of air, with the height from which each colour gets away. Right, what the molecules do there. The higher ones sit in colder air.
:::

At 900 cm⁻¹ the light of the ground gets out, and the satellite sees 288 K. At 727, on the flank of the band, the ground is hidden. The light comes from the air at about 7 km, where it has 243 K. At 667 the fog is so thick that you see only its uppermost edge, more than 20 km up, at 220 K. It is one spectrum, but each of its pieces comes from another floor of the house. *The spectrum is a thermometer with many heights.*

## Taken, shared, sent {#sec:sky-taken-shared-sent}

What happens to a packet of 667 cm⁻¹ that leaves the ground? It does not get far. In our model half of all such packets have met a molecule of carbon dioxide after four metres. The molecule takes the packet and bends.

Now comes the step that decides everything. The molecule could send the packet away again. But it has neighbours. One of them bumps into it long before that, and then another one, billions of times in a second. One of these bumps takes the packet away and turns it into motion. The bend is over, and the air is a tiny bit warmer (@fig:sky-steps).

And the other way round? In air of 250 K some molecules of carbon dioxide are always bending, because a hard bump has made them. How many there are, only the factor of Boltzmann says: the *temperature of the air*. A few of them lose their packet as light before a bump takes it back. This light goes in all directions, and it knows nothing of the light that came in.

::: figure fig:sky-steps {fig=p5-13-photon-goes-up-in-steps width=1}
One packet on its way. The molecule takes it, a neighbour gets it as motion, and some other molecule somewhere is lifted by a bump and sends a new packet, up or down or to the side.
:::

So nothing is thrown back. Each layer takes what comes, and each layer sends what fits its own temperature. A warm layer sends more, a cold one less. That is the law of the first section again, with one addition: a gas does so only at the places where it also takes.

## How deep is the fog? {#sec:sky-depth}

"The uppermost edge of the fog" is a nice phrase, but where is it? You need a number that says how much gas is still in the way. Chapter 1 gave each molecule a shadow $\sigma$ for each colour, and light through a tube with $n$ molecules in each unit of volume fell as $\mathrm{e}^{-n\sigma l}$. In the air $n$ changes with the height, so you add up piece by piece.

::: definition def:sky-optical-depth (Optical depth) {lean="none: a definition"}
The **optical depth** $\tau$ of a place in the air, for one colour, is the sum of all shadows on the way from there straight up to space:
$$ \tau(z) = \int_z^\infty n\,\sigma\,\mathrm{d}z' . $$ {#eq:sky-optical-depth}
Of the light that starts there upward, the share $\mathrm{e}^{-\tau}$ reaches space.
:::

At the top of the air $\tau$ is zero. It grows as you go down. Where it is 1, 37 of 100 packets get away. Where it is 3, only 5 do.

::: law law:sky-light-leaves-from-depth-one (Light leaves from depth one) {evidence=lab:sky-bite-from-space lean="none: the derivation is in the text"}
Seen from space, a gas shines at each colour mostly from around the height where its optical depth is one. The brightness temperature is about the temperature of the air there. If the optical depth is below one all the way down, the ground is seen.
:::

::: derivation der:sky-depth-one (Why one?) {lean="none: the largest value of a simple function"}
How much light does a thin layer send to space? Two things are needed: molecules that send, and a free way.

*Molecules that send.* A layer of the thickness $\mathrm{d}z$ has the shadow $n\sigma\,\mathrm{d}z$. As it takes, so it sends.

*A free way.* From there the share $\mathrm{e}^{-\tau}$ gets out.

*Both together.* The layer adds $n\sigma\,\mathrm{e}^{-\tau}\,\mathrm{d}z$. High up the way is free, but nearly nobody is there. Deep down there are many who send, but nobody gets out. In between must be a best height.

*Where?* In the air the gas gets thinner by equal factors, $n = n_0\,\mathrm{e}^{-z/H}$. Then $\tau = n\sigma H$: what lies above you is what you have around you, times $H$. So $n\sigma = \tau/H$, and the layer adds
$$ \frac{1}{H}\;\tau\,\mathrm{e}^{-\tau}\,\mathrm{d}z . $$ {#eq:sky-best-height}
The function $\tau\mathrm{e}^{-\tau}$ is zero at $\tau = 0$, it is nearly zero for a large $\tau$, and its slope $(1-\tau)\,\mathrm{e}^{-\tau}$ is zero at $\tau = 1$. There is the best height. $H$ is only a factor in front, and so are the strength of the band and the amount of the gas. They move the height, but not the one.

*And in real air?* There $\sigma$ grows with the pressure on the flanks of the lines, because meetings make lines wide (Chapter 10). Then $\tau$ falls twice as fast with the height. The sum runs in the same way, with $H/2$ in place of $H$, and the best height is again at $\tau = 1$.
:::

::: figure fig:sky-last-stop {fig=p5-13-last-stop width=1}
From which height does the light come? The curve shows what each layer adds at 727 cm⁻¹, calculated with our small model. The largest value is at 7.3 km. The place with $\tau = 1$ is close to it, at 6.9 km. The two are not equal, because the air gets colder on the way up and does not thin by equal factors. Above, few molecules send, and from below little light gets out. The part that counts is about 9 km thick, so "the height" is a round word.
:::

We will call this height the *last stop*. Think of a packet that is handed on from floor to floor. At the last stop it gets off and is not caught any more. The picture has a limit, and @fig:sky-last-stop shows it: the last stop is a broad band of heights and no line. A strip has many colours as well, and each of them has its own last stop. So the 227 K of our strip is a mean over warm and cold heights, and no thermometer at one height has to show it.

## Why is it cold up there? {#sec:sky-cold-up-there}

One piece is still missing. A higher last stop means less light only if it is colder up there. It is, and carbon dioxide is not the reason. Air that rises spreads out, pushes its neighbours away and pays for this with its own heat. In the mean of the lower air it loses 6.5 degrees for each kilometre [@noaa1976]. This goes on up to about 11 km. Then the temperature stays at 217 K, and above 20 km it goes up again, because ozone catches light of the Sun there (@fig:sky-height-cold).

::: figure fig:sky-height-cold {fig=p5-13-height-sets-the-cold width=1}
The temperature of a mean day against the height [@noaa1976], with three last stops of our model for 420 ppm: 900, 727 and 667 cm⁻¹.
:::

So here is the whole story of the bite in one breath. At 667 cm⁻¹ carbon dioxide catches the light of the ground. What gets out comes from high up. High up it is cold. Cold air sends little light.

If the air had the same temperature at all heights, the bite would not be there, however much gas you put in. There is a place on Earth where you can nearly see it.

## Where the bite is gone {#sec:sky-bite-is-gone}

The high ice of Antarctica at the beginning of September: the Sun was away for months and came back only some two weeks ago, low over the ice. The ground is still as cold as the air far above. The other satellite of the pair passed over it, and AIRS did as well (@fig:sky-bite-gone).

::: figure fig:sky-bite-gone {fig=p5-13-where-the-bite-turns-round width=1}
Three places, thirteen strips each, as temperatures. Over Russia the bite is 56 degrees deep, over the snow of Canada 38. Over the ice of Antarctica (79.9° S, 125.6° E) it is not there. Open points: filled in by a calculation. The strips of the third place have slightly different edges [@chen2026prefire].
:::

All thirteen numbers lie between 205 and 211 K. The carbon dioxide is there as well, as much as everywhere. It catches the light of the ground at 667 as it does everywhere. But what it sends in its place is just as strong. If you had only this spectrum, you could not say that the air has carbon dioxide in it. *The bite does not show the gas. It shows the gas and a difference of temperatures.* That is the best proof that nobody holds a lid up there.

## No lid, no jar {#sec:sky-no-lid}

"Greenhouse gases throw the heat back." You read it in newspapers and see it in drawings: a layer, and arrows that bounce off it. After this section you can say what is wrong with it. Nothing bounces, and there is no layer. The gas is in all of the air, and each floor takes and sends (@fig:sky-not-a-lid).

::: figure fig:sky-not-a-lid {fig=p5-13-not-a-lid width=1}
Left, crossed out: a lid that throws the heat back. Right: floors of air. Each one takes from its neighbours and sends to both sides, and only the last one is seen from space.
:::

*And the show with the two jars?* In films you see two jars under a lamp, one with much carbon dioxide in it, and two thermometers. One jar gets warmer. This book does not send you to do it. The light of a lamp is not the light of the Earth. The glass stops the heat light by itself. And carbon dioxide is heavier than air and moves heat in another way. Paul Wagoner and two colleagues looked at this kind of show and gave their paper the title "Climate change in a shoebox: Right result, wrong physics" [@wagoner2010]. A jar has no cold floor high up. So it cannot show what this section is about.

::: check chk:sky-explain-the-bite
@fig:sky-check-sentences has four sentences about the bite.

1. Which ones are right?
2. What is wrong with each of the others? Say it in one line.
3. One sentence is right over Russia and wrong over Antarctica. Which one?
:::

::: figure fig:sky-check-sentences {fig=p5-13-check-explain-the-bite width=1}
For @chk:sky-explain-the-bite. Four people explain the bite.
:::
