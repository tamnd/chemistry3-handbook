---
title: Problems
---

The constants of nature are in the front of the volume. If a problem does not say it, argon at 85 K has 21.25 atoms in 1 nm³. The smooth pair curve of argon has $\sigma_\mathrm{p} = 0.3486$ nm and $\varepsilon_\mathrm{p}/k = 118$ K (@eq:vir-smooth).

::: exercise exr:rdf-two-rods {level=1 kind=computation}
**Count it first.** Two rods of two places lie on a line of six places. They are alike.

*(a)* Draw all ways. How many are there?

*(b)* Sort them by the step from the first rod to the second.

*(c)* Now bend the line into a ring of six places, so that it has no ends. Hold the first rod. How many ways has the second one for each step, when you go round to the right?

*(d)* What made the short step more common in (b), if there is no third rod?
:::

::: exercise exr:rdf-ten-counts {level=1 kind=computation}
Around ten beads of a tray somebody counts the ring from 6 to 8 mm: 3, 2, 1, 3, 1, 2, 3, 2, 3, 1. Chance gives 1.22 for each.

*(a)* What is the ratio?

*(b)* A count of $n$ things scatters by about $\sqrt n$. How sure is the ratio?

*(c)* How many beads must be asked, so that it is sure to 5 %?
:::

::: exercise exr:rdf-which-picture {level=1 kind=data views=true}
@fig:rdf-problem-trays has three trays with beads of 6 mm, and three curves.

*(a)* Which curve belongs to which tray?

*(b)* Say for each tray, in one sentence, what a bead "knows" of a bead that is 18 mm away.

*(c)* Draw the balls of a gas, a liquid and a crystal in three small boxes of your own, and sketch the curve under each.
:::

::: figure fig:rdf-problem-trays {fig=p6-11-problem-three-trays width=1}
Three pieces of trays with 60, 200 and 300 beads, and three curves that are not in order. Simulated.
:::

::: exercise exr:rdf-far-ring {level=1 kind=estimation}
In the tray of Section 1, with 200 beads on 14,400 mm², look at the ring from 30 to 32 mm.

*(a)* About how many beads are in it?

*(b)* Why do you know this without the curve?

*(c)* The ring from 6 to 8 mm has 2 beads, and this far ring has 5. Somebody says that the beads like to be far apart. What do you answer?
:::

::: exercise exr:rdf-first-shell-table {level=2 kind=computation}
An invented liquid has 10.0 molecules in 1 nm³. Its $g(r)$ is zero up to 0.40 nm. Then it has these means in shells of 0.05 nm:

| shell, from nm | 0.40 | 0.45 | 0.50 | 0.55 | 0.60 | 0.65 |
| --- | --: | --: | --: | --: | --: | --: |
| $g(r)$ | 1.2 | 2.6 | 1.9 | 1.1 | 0.7 | 0.8 |

*(a)* How many molecules would chance put into each of the first five shells?

*(b)* How many neighbours are there up to the valley?

*(c)* Does this liquid look like argon or like water? Give two reasons.

*(d)* Which shell has the most molecules? Why is it not the one with the most room?
:::

::: exercise exr:rdf-three-energies {level=2 kind=computation}
At 300 K a liquid has $g(r) = 2.5$ at its peak, 0.4 in the valley and 1.0 far away.

*(a)* Compute $-RT\ln g(r)$ for the three, in kJ/mol.

*(b)* What must a pair pay to go from the peak over the valley to the outside, and what does it pay on the way back?

*(c)* Somebody calls the first number "the energy of the bond". Give two reasons against it.
:::

::: exercise exr:rdf-net-of-squares {level=2 kind=derivation}
Points sit on the corners of a net of squares with the side 1.

*(a)* Take one point. Find the five nearest distances and the number of points at each.

*(b)* How many points are within the distance 2.5, without the first one? Compare with the area of the circle.

*(c)* What does $g(r)$ look like at these distances, and what between them?

*(d)* The net gets warm and each point shakes a little about its place. What happens to the curve near $r = 1$ and near $r = 100$?
:::

::: exercise exr:rdf-thin-argon {level=2 kind=computation}
Argon at 150 K, with 0.20 atoms in 1 nm³.

*(a)* Compute $g(r)$ at 0.33, 0.3486, 0.391 and 0.50 nm from the pair curve.

*(b)* How many atoms would chance put into a ball of 0.52 nm around an atom?

*(c)* Now use the valley with straight walls: $d = 0.307$ nm, $\lambda = 1.70$, $\varepsilon/k = 93$ K. How many neighbours are in the valley?

*(d)* Liquid argon has about twelve. What does this tell you about the two states?
:::

::: exercise exr:rdf-crowd {level=2 kind=context}
In @fig:rdf-opening 150 people stand on 10 m by 7.5 m. Nobody is nearer than 0.5 m to another.

*(a)* How many people would chance put between 0.5 m and 1.0 m from one person?

*(b)* Around the person in red there are four. Around the 88 people who are at least 1 m from the edge, the mean is 5.0. What is the ratio?

*(c)* Real people stand in pairs and in families. How would you see this in the curve?

*(d)* What does the curve *not* tell you about the crowd? Name two things.
:::

::: exercise exr:rdf-ring-on-screen {level=2 kind=data}
**Is this a test?** X-rays with a wavelength of 0.154 nm go through an unknown liquid. The strongest ring stands at $2\theta = 28°$ from the beam. (The numbers are invented.)

*(a)* Compute $Q$.

*(b)* At which distance does a single pair have its first top at this $Q$?

*(c)* For argon at 85 K the strongest ring is at $Q = 19.9$ per nm, and its atoms are 0.364 nm apart. How well does the rule of (b) do there?

*(d)* Can you say from one ring that the liquid is argon?
:::

::: exercise exr:rdf-two-samples {level=2 kind=data views=true}
@fig:rdf-problem-two-liquids has the curves of two samples, A and B. Both are the same substance, counted by a program.

*(a)* Which sample is hotter? Give two signs.

*(b)* Sample A has 19.8 atoms in 1 nm³, and sample B has 14.2. How would the two look in a glass on a balance, with the same mass?

*(c)* Draw a small piece of each, as atoms.

*(d)* The first peak stands at nearly the same distance in both. Sample B is less dense by 28 %. Where did the room go?
:::

::: figure fig:rdf-problem-two-liquids {fig=p6-11-problem-two-liquids width=0.9}
Two samples of one substance, simulated. The scale begins at 0.2 nm.
:::

::: exercise exr:rdf-one-factor {level=3 kind=derivation}
A long line has $M$ free places and $N$ rods. Each rod covers $l$ places. All orders of rods and free places are ways, and each way counts the same.

*(a)* Start at the end of a rod. What is the chance that the next thing is a free place, when $M$ and $N$ are large? Call it $q$.

*(b)* Show that the chance to find exactly $m$ free places before the next rod is $q^m(1 - q)$.

*(c)* Divide by chance. Find $g$ at touch for rods of five places that cover 80 % of the line.

*(d)* Find $g$ at ten places for the same line. Two kinds of ways lead there.
:::

::: exercise exr:rdf-pressure-from-touch {level=3 kind=derivation}
Hard rods of the length $d$ lie on a line of the length $L$, at any place, and $\rho = N/L$. The sum over all ways is $Z(L, d)$.

*(a)* Stretch the line and all places by the same small part $s$. Show that $Z(L + sL, d)$ is $(1 + s)^N$ times the sum on the old line, for rods of the length $d/(1 + s)$.

*(b)* The rods get longer by a small $\delta$. Which ways are lost? Show that $\ln Z$ falls by $N\rho\,g(d)\,\delta$.

*(c)* Put both together and find $p/(kT) = \rho + \rho^2d\,g(d)$.

*(d)* In @exr:vir-rods-in-full you found $p/(kT) = \rho/(1 - \rho d)$. What is $g(d)$, and what is it when the line is 80 % full? Compare with the 2.78 of our rods of five places.
:::

::: exercise exr:rdf-tray-not-level {level=3 kind=data}
Somebody does the bead lab and gets these ratios, in rings of $d/3$ from $d$ outwards: 2.8, 1.6, 1.1, 1.6, 1.5, 1.3, 1.3, 1.4, 1.3. (The numbers are invented.)

*(a)* What is wrong with this curve?

*(b)* The tray was not level, and the beads lay on one side. Which part of the tray did they cover?

*(c)* The beads would cover 39 % of the full tray. How full was the part in which they lay?

*(d)* May one divide all ratios by 1.33 and be happy? What would still be different from the curve of a level tray?
:::

::: exercise exr:rdf-how-large {level=3 kind=estimation}
You plan a model of liquid argon at 85 K.

*(a)* You want to see three shells, up to 1.2 nm. In a box whose sides lead back into each other an atom may not see its own picture, so the box must have twice this side. How many atoms do you need at least?

*(b)* You take 500 atoms and shells of 0.01 nm. How many pairs are in the shell at the peak, from 0.36 to 0.37 nm, in one picture?

*(c)* How sure is the height of the peak after one picture, and how many pictures give 1 %?

*(d)* Why does it not help to take 36 pictures that follow each other quickly?
:::
