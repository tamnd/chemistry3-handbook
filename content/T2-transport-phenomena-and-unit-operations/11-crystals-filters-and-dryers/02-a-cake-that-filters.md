---
title: A cake that filters
---

The crystals swim in the syrup, and the syrup has to go. You pour the slurry on a cloth and pull from below. In the first second it runs like rain. After a minute it runs like a tap. After an hour it drips. The cloth has not changed at all. What has?

## The cloth only begins {#sec:scd-cloth-begins}

Look at the cloth from the side (@fig:scd-cake-grows). In the first moment there is only the cloth. Then grains lie on it, and more grains lie on these. Each new drop has to pass through all the grains that came before it. So the filter is no longer the cloth. The filter is the heap.

::: figure fig:scd-cake-grows {fig=t2-11-cake-grows width=1}
Three moments of one filter, from the side. The cloth stays as it is. The layer of grains on it grows with each litre that has passed, and the stream gets thinner.
:::

::: definition def:scd-filter-cake (Filter cake) {lean="none: a definition"}
The **filter cake** is the layer of solid that a filter has held back. From the first moments on it does the filtering itself. Its resistance grows with the mass of solid that lies on each square metre.
:::

This is why a cloth with holes that are wider than the grains can still hold them back. The first grains build bridges over the holes, and the liquid is cloudy for a moment. Then it runs clear. F2 has the same thing with paper (@sec:cry-suction).

## The balance of one cake {#sec:scd-cake-law}

Now put numbers on it. A pressure difference $\Delta p$ pushes a liquid with the viscosity $\eta$ through an area $A$. Two resistances stand in a row, the cloth and the cake. In Chapter 3 the resistances of a wall add up, and here they do the same.

Let $V$ be the volume of clear liquid that has passed so far. It is the *filtrate* (@def:cry-filtrate). Each cubic metre of it has left the mass $c_\mathrm{s}$ of solid on the cloth. So on each square metre there lies the mass $c_\mathrm{s}V/A$. We write the speed of the liquid as
$$ \frac{1}{A}\frac{\mathrm dV}{\mathrm dt} = \frac{\Delta p}{\eta\left(r_\mathrm{c}\,c_\mathrm{s}V/A + R_\mathrm{cl}\right)} . $$ {#eq:scd-cake-rate}

Here $r_\mathrm{c}$ is the *resistance of the cake*, in metres for each kilogram. $R_\mathrm{cl}$ is the resistance of the cloth. The line is a model with one measured number for each solid. It says that a cake is a bed of grains that everybody shares fairly, and that its flow is slow.

How large is $r_\mathrm{c}$? In 2019 a group in England filtered two mineral powders of nearly the same grain size. They found $5.9\times10^{10}$ m/kg for calcium carbonate and $7.4\times10^{11}$ m/kg for talc [@mahdi2019]. That is a factor of twelve. The grains of talc are flat like scales, and they lie on each other like leaves. So nobody computes $r_\mathrm{c}$ from the grain size alone. One measures it.

::: theorem thm:scd-filtration (The time of a cake) {lean="none: one integral of a linear function"}
At a constant pressure difference, and with a constant $r_\mathrm{c}$, the volume $V$ of filtrate needs the time
$$ t = \frac{\eta\,r_\mathrm{c}\,c_\mathrm{s}}{2\,\Delta p}\left(\frac{V}{A}\right)^2 + \frac{\eta\,R_\mathrm{cl}}{\Delta p}\,\frac{V}{A} . $$ {#eq:scd-filtration}
When the cake holds back much more than the cloth, twice the volume needs four times the time.
:::

::: proof
Turn @eq:scd-cake-rate round, so that it gives the time for a small volume:
$$ \mathrm dt = \frac{\eta}{\Delta p}\left(r_\mathrm{c}\,c_\mathrm{s}\frac{V}{A} + R_\mathrm{cl}\right)\frac{\mathrm dV}{A} . $$
The bracket grows evenly with $V$. So take the mean of its values at the start and at the end. The first part of the bracket has the mean $\tfrac12 r_\mathrm{c}c_\mathrm{s}V/A$, and the second part stays. Multiply by $V/A$.
:::

You have met the square before, in the diffusion clock. The reason here is the same in one word: what has arrived already stands in the way of the rest.

::: example ex:scd-press (Four sizes of one job)
*The question.* A slurry gives 20 kg of solid for each cubic metre of filtrate. The filter has 1 m², the pressure difference is 1 bar, the liquid is water, and the cake has $r_\mathrm{c} = 10^{11}$ m/kg. The cloth has $R_\mathrm{cl} = 10^{10}$ 1/m. How long do 0.1, 0.2, 0.4 and 0.8 m³ take? The numbers are our round numbers.

*The two constants.*
$$ \frac{\eta\,r_\mathrm{c}\,c_\mathrm{s}}{2\,\Delta p} = \frac{\qty{1.0e-3}{Pa.s}\times\qty{1.0e11}{m/kg}\times\qty{20}{kg/m^3}}{2\times\qty{1.0e5}{Pa}} = \qty{1.0e4}{s/m^2} , $$
$$ \frac{\eta\,R_\mathrm{cl}}{\Delta p} = \qty{100}{s/m} . $$

*The times.* For 0.1 m³ it is $100 + 10 = 110$ s, or 1.8 minutes. The others follow in the same way: 7 minutes, 27 minutes and 108 minutes.

*Which resistance?* In the first job the cloth has 10 of 110 seconds. In the last one it has 80 of 6480. The cloth is soon out of the game.

*Look back.* Eight times the liquid needs 59 times the time. Whoever plans with "eight times" stands there for an hour and a half and wonders.
:::

::: figure fig:scd-time-goes-with-the-square {fig=t2-11-time-goes-with-the-square width=1}
The volume against the time for @ex:scd-press. The curve bends over like a tired runner. The dashed line is what the first minute promises.
:::

## Two constants from one line {#sec:scd-two-constants}

How do you get $r_\mathrm{c}$ and $R_\mathrm{cl}$ for a real slurry? You filter a little of it, and you write down the volume and the time. Then you divide @eq:scd-filtration by $V$:
$$ \frac tV = \underbrace{\frac{\eta\,r_\mathrm{c}\,c_\mathrm{s}}{2\,\Delta p\,A^2}}_{\text{slope}}\,V + \underbrace{\frac{\eta\,R_\mathrm{cl}}{\Delta p\,A}}_{\text{height at zero}} . $$ {#eq:scd-line}
Plot $t/V$ against $V$. If the model is right, you get a straight line. Its slope belongs to the cake, and its height at zero belongs to the cloth.

::: figure fig:scd-line-of-two-constants {fig=t2-11-line-of-two-constants width=1}
Four invented readings of a small filter, and the line through them. The cloth is where the line meets the upright axis.
:::

::: example ex:scd-two-constants (A small filter speaks for a large one)
*The question.* A filter of 100 cm² runs with 0.5 bar. The slurry gives 20 kg of solid for each cubic metre of filtrate. The readings are invented:

| $V$ in L | 0.5 | 1.0 | 1.5 | 2.0 |
| --- | ---: | ---: | ---: | ---: |
| $t$ in s | 71 | 239 | 512 | 878 |
| $t/V$ in s/L | 142 | 239 | 341 | 439 |

*The line.* Over 1.5 L the value of $t/V$ climbs by 297 s/L. So the slope is 198 s/L², and at zero the line stands at 43 s/L.

*The cake.* In SI units the slope is $\qty{1.98e8}{s/m^6}$. Solve for $r_\mathrm{c}$:
$$ r_\mathrm{c} = \frac{2\,\Delta p\,A^2\times\text{slope}}{\eta\,c_\mathrm{s}} = \frac{2\times\qty{5.0e4}{Pa}\times(\qty{0.010}{m^2})^2\times\qty{1.98e8}{s/m^6}}{\qty{1.0e-3}{Pa.s}\times\qty{20}{kg/m^3}} = \qty{9.9e10}{m/kg} . $$

*The cloth.* In the same way $R_\mathrm{cl} = \qty{4.3e4}{s/m^3}\times\Delta p\,A/\eta = \qty{2.2e10}{1/m}$.

*Look back.* The cake of @ex:scd-press had $10^{11}$ m/kg, so this is a normal cake. The number of the cloth is the weaker one. It hangs on the first reading, and in the first seconds nobody reads a clock well.
:::

## More pressure, and why it disappoints {#sec:scd-pressure}

Push twice as hard, and the liquid runs twice as fast. That is what @eq:scd-cake-rate says, and for hard round grains it is nearly true. But soft or flat grains give way. They slide closer, the ways between them get narrower, and $r_\mathrm{c}$ grows with the pressure.

::: figure fig:scd-cake-that-packs {fig=t2-11-cake-that-packs width=1}
The speed of a cake against the pressure, both compared with 20 kPa. Computed from two measured laws for the resistance [@mahdi2019]. The dashed line would be a cake that does not give way.
:::

For their two powders the group in England fitted $r_\mathrm{c} \propto \Delta p^{\,n}$ with $n = 0.19$ for calcium carbonate and $n = 0.47$ for talc [@mahdi2019]. This is a correlation, good from about 10 to 70 kPa. Then the speed goes with $\Delta p^{\,1-n}$. Twice the pressure gives $2^{0.81} = 1.75$ times the speed for the first, and only $2^{0.53} = 1.44$ times for the second. With $n = 1$ more pressure would be worth nothing at all.

So the better question is not "how do I push harder?". It is "how do I keep the cake thin?".

::: figure fig:scd-plate-press-and-drum {fig=t2-11-plate-press-and-drum width=1}
Two machines as models, with a person beside them. The press shares one job among many thin cakes. The drum turns slowly, and a blade takes the cake away before it gets thick.
:::

A *plate press* hangs many cloths side by side (@fig:scd-plate-press-and-drum). Each of them gets a small part of the job. With ten times the area the volume for each square metre is ten times smaller, and the time a hundred times shorter. A *drum filter* takes the other way. It turns through the slurry, sucks a thin cake onto its cloth and scrapes it off at the end of each turn.

## A drum that spins {#sec:scd-spin}

There is one more way to push. A drum with holes in its wall turns fast, and the slurry is thrown against the wall.

::: figure fig:scd-spin-instead-of-press {fig=t2-11-spin-instead-of-press width=0.9}
A spinning basket from above. The wall forces the crystals to go round. The liquid finds the holes and leaves in a straight line.
:::

The wall has to push a body inwards to keep it on its circle, with $\omega^2 r$ for each kilogram. Here $\omega$ is the angle in each second, and $r$ is the radius. The drum of a washing machine with 1200 turns in a minute has $\omega = 126$ 1/s. With $r = 0.24$ m that makes 3800 m/s², or 390 times the weight. In this drum each drop on the cloth weighs 390 drops.

This is the drum that ended the forty days of the sugar cones. In a cone of sugar the weight of the syrup pulls the syrup out. In a drum the same syrup is pulled some hundred times as hard, through a cake that is only a hand thick. A sugar mill gets crystals out of it with about 1 percent of water [@epasugarcane1997].

But look at the last water. When the large ways between the grains have run empty, a little liquid stays in the corners where grains touch. No pressure pushes it any more, because air rushes through the empty ways. Here the first door closes.

::: figure fig:scd-check-half-cake {fig=t2-11-check-half-cake width=0.9}
For question 2. One thick cake or two thin ones: which bar is the time?
:::

::: check chk:a-cake-that-filters
1. A filter gives 10 L in 5 minutes, and the cloth hardly counts. How long do 30 L take?
2. The same slurry goes onto *two* filters of the same size side by side, half of it on each. Which bar of @fig:scd-check-half-cake shows the time?
3. A line of $t/V$ against $V$ is flat. What does it tell you about the cake?
4. Which resistance sets the speed in the first seconds, and which one at the end?
:::
