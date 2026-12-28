---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. If nothing else is said, the water has 25 °C, $k_\mathrm{B}T = 4.1\times10^{-21}$ J, a chain is 0.21 nm² thick, a tail with twelve carbons has $v = 0.350$ nm³ and $l = 1.67$ nm, a double layer of lipids is 4 nm thick and each lipid takes 0.65 nm². *Our guide* is sodium dodecyl sulfate. A number without a source is our own round number. All liquids here are on paper.

## First steps

::: exercise exr:pck-three-molecules {level=1 kind=computation views=true}
Three molecules stand in @fig:pck-problem-three, with their tails and the area of the head.

::: figure fig:pck-problem-three {fig=p8-09-problem-three-molecules width=1}
For @exr:pck-three-molecules. P has one tail with 10 carbons, Q one with 16, and R has two with 14 each.
:::

- *(a)* Compute $p$ for each of them, with @eq:pck-tail or with @eq:pck-short.
- *(b)* Which shape do you expect from each?
- *(c)* How many molecules of P fill a round ball?
- *(d)* To which area must the head of Q grow before Q makes balls? What could make it grow?
:::

::: exercise exr:pck-smallest-head {level=1 kind=context}
You are to choose a surfactant for balls, and for balls only.

- *(a)* How large must the head be for one tail, and how large for two?
- *(b)* Which of the two is easier to find? Think of the size of a sulfate, a phosphate or a sugar.
- *(c)* A lipid of a cell membrane loses one of its two tails. What does the piece that is left like to make, and why is a cell in danger from it?
- *(d)* Why does the length of the tail stand nowhere in your answers?
:::

::: exercise exr:pck-count-a-bag {level=1 kind=computation}
A bag of lipids has an outer radius of 100 nm.

- *(a)* How many lipids are in the outer layer, and how many in the inner one?
- *(b)* By how many percent do the two differ? Compare with the bag of 50 nm in @ex:pck-lipids.
- *(c)* How much energy did the bending take, with $\kappa_\mathrm{b} = 20\,k_\mathrm{B}T$? Do you need the radius for it?
- *(d)* A lipid weighs 760 g/mol. How many such bags can one milligram of lipid make?
:::

::: exercise exr:pck-warm-worms {level=1 kind=estimation}
In a liquid of worms two caps cost $25\,k_\mathrm{B}T$ at 25 °C. Take the energy itself as fixed.

- *(a)* How many $k_\mathrm{B}T$ is the same energy at 45 °C?
- *(b)* By which factor do the worms get shorter from 25 to 45 °C? And up to 65 °C?
- *(c)* A shampoo stands in a hot bathroom. What does its owner notice?
- *(d)* What does the same model say if you leave the temperature and thin the liquid with water to a quarter of the soap?
:::

## Two ideas at once

::: exercise exr:pck-cone-to-number {level=2 kind=derivation views=true}
Books draw a ball as a ring of twelve or so cones. How many molecules does such a drawing stand for?

::: figure fig:pck-problem-ring {fig=p8-09-problem-ring-of-cones width=0.95}
For @exr:pck-cone-to-number. Two rings of cones, drawn as books draw them.
:::

- *(a)* Which angle has one cone in a ring of $n$ cones?
- *(b)* A cone with the whole angle $\alpha$ cuts a cap out of a ball with the radius $r$, and the cap has the area $2\pi r^2\,(1-\cos\tfrac{\alpha}{2})$. How many such caps cover the ball, if you neglect the gaps?
- *(c)* Give the number for the two rings of the figure.
- *(d)* All these cones reach the middle of the ball. What is their packing number? Does it depend on the angle?
- *(e)* What do you say to a pupil who thinks that a pointed cone means a small $p$?
:::

::: exercise exr:pck-tablet {level=2 kind=data views=true}
A grain of our guide with 93 percent of soap falls into much water at 70 °C. After a minute it has layers.

::: figure fig:pck-problem-tablet {fig=p8-09-problem-detergent-tablet width=1}
For @exr:pck-tablet. A grain in water, cut open. The layers have only numbers.
:::

- *(a)* Take the table of @sec:pck-map and name the layers 1 to 5 of @fig:pck-problem-tablet from the inside to the outside.
- *(b)* One of the layers is much stiffer than the others, and the water goes through it slowly. Guess which. Why do lumps form when washing powder is poured into still water, and why does stirring help?
- *(c)* The same grain falls into water at 24 °C. Which layers are missing now?
- *(d)* The grain weighs 2.0 g. How much water must go into it until all of it is a clear liquid?
:::

::: exercise exr:pck-rods-or-sheets {level=2 kind=data}
Two jellies M and N were thinned with water in steps, and each time X-rays measured the distance from one rod or sheet to the next. The numbers are invented.

| Share of the volume | 0.60 | 0.48 | 0.30 | 0.20 |
| ------------------- | ---: | ---: | ---: | ---: |
| M, distance in nm | 5.0 | 5.6 | 7.1 | 8.7 |
| N, distance in nm | 5.0 | 6.3 | 9.9 | 15.1 |

::: figure fig:pck-problem-spacing {fig=p8-09-problem-rods-or-sheets width=0.95}
For @exr:pck-rods-or-sheets. The eight points of the table, with equal steps for equal factors.
:::

- *(a)* Which jelly has sheets, and which has rods? Give a reason that needs only two columns.
- *(b)* How thick is one sheet?
- *(c)* How thick is one rod? For rods in a honeycomb with the distance $d$ between their middles the share is $\varphi = 2\pi r^2/(\sqrt3\,d^2)$.
- *(d)* Why can you not tell the two apart from a single measurement at 0.60?
:::

::: exercise exr:pck-drops-by-weight {level=2 kind=computation}
A microemulsion of oil in water has 10 percent of its volume as oil and 0.20 mol of surfactant in a litre. Each surfactant molecule takes 0.60 nm² in the film. All of it sits there.

- *(a)* How large is the radius of the drops?
- *(b)* How many drops are in one litre?
- *(c)* How large is the area of the film in one litre? Compare it with a football field, 7100 m².
- *(d)* What does this area cost at 0.01 mN/m, and what at 5 mN/m?
- *(e)* You need drops twice as large. Name two ways.
:::

::: exercise exr:pck-two-heads {level=2 kind=context}
One surfactant has a minus on its head and one tail, and $p = 0.30$ in water. Another has a plus and one tail, and $p = 0.32$. Each makes small balls. Mixed in equal amounts, in thin solution, they can make sheets and bags.

- *(a)* Is this no contradiction to "the mixture lies between its parts"? Which quantity does not lie between?
- *(b)* What must the mean area of a head fall to for $p = 0.60$?
- *(c)* Something leaves the film when plus and minus meet, and goes into the water. What is it, and why does it help?
- *(d)* With still more of both, a solid often falls out. Which rule of Chapter 8 did you expect this from?
:::

::: exercise exr:pck-five-hundred-percent {level=2 kind=context}
An advertisement says: "Nano bags of lipid. Our vitamin arrives 500 percent better."

- *(a)* Which question must you ask first about the word *better*?
- *(b)* "500 percent better" than what? Write down two different sums that an honest and a less honest writer could mean.
- *(c)* A picture shows a round bag of 100 nm. What does such a picture prove, and what does it not prove?
- *(d)* Which experiment would convince you? Describe the groups that you would compare, and not the product.
- *(e)* What in this chapter can you use to judge the claim, and what lies outside it?
:::

## An evening each

::: exercise exr:pck-worm-length {level=3 kind=derivation}
How long is a worm? Let $X_N$ be the share of all molecules of the solution that are *rods with $N$ soaps*, so the soaps in them are $N X_N$. A rod with $N$ members has the energy $N\varepsilon + E$ with $\varepsilon$ for each place in the middle and $E$ for its two caps.

- *(a)* Mass action says $X_N = X_1^N\,\mathrm{e}^{-(\ldots)}$. Show that one can write $X_N = \mathrm{e}^{-E/k_\mathrm{B}T}\,s^N$ with one number $s$ for all $N$. What is in $s$?
- *(b)* Why must $s$ be smaller than one?
- *(c)* Add up all soaps, with $\sum N s^N = s/(1-s)^2$. What does $1-s$ become when there is much soap in long rods?
- *(d)* Show that the mean number, $\sum N X_N/\sum X_N$, is $1/(1-s)$. Now you have @eq:pck-worm.
- *(e)* Which lengths are most frequent by number? Is there a favourite length, as the sixty for a ball?
:::

::: exercise exr:pck-worm-bites-tail {level=3 kind=derivation}
A worm could get rid of both ends by closing to a ring.

::: figure fig:pck-problem-ring-of-a-worm {fig=p8-09-problem-worm-closes width=1}
For @exr:pck-worm-bites-tail. A rod of the length $L$ with two caps, and the same rod closed to a ring.
:::

A rod resists bending. A piece with the length $\mathrm{d}L$ and the curvature $1/r$ costs $\tfrac12\,k_\mathrm{B}T\,(P/r^2)\,\mathrm{d}L$. The length $P$ says how far a worm runs straight.

- *(a)* What does it cost to bend the whole rod to a ring? Show that it is $2\pi^2 k_\mathrm{B}T\,P/L$.
- *(b)* Two caps cost $E$. From which length on does the ring have less energy?
- *(c)* Put in $P = 20$ nm and $E = 20\,k_\mathrm{B}T$. Is the result still a rod that you may call thin?
- *(d)* Compare with the bag. How does the price of closing depend on the size here, and how there?
- *(e)* By your count nearly every long worm should be a ring. In a liquid with much soap few of them are. What did the energy leave out?
:::

::: exercise exr:pck-water-inside {level=3 kind=derivation}
What does $p > 1$ mean? Take a ball of *water* with the radius $r$ in oil. The heads look inwards, and the tails with the length $l$ stand out into the oil.

::: figure fig:pck-problem-water-inside {fig=p8-09-problem-water-inside width=0.95}
For @exr:pck-water-inside. A drop of water with its coat, cut open.
:::

- *(a)* Compute the volume of the coat of tails and the area of the water ball, and from both show
$$ p = 1 + \frac{l}{r} + \frac{l^2}{3r^2} . $$
- *(b)* What is left for a ball that gets larger and larger?
- *(c)* A surfactant has $p = 1.30$ and $l = 1.67$ nm. How large is its drop of water?
- *(d)* Change one sign, and you have the outer layer of a bag, with $r$ up to the heads outside. Compute $p$ for both layers of a bag with the outer radius 50 nm and layers of 2 nm.
- *(e)* What does this say about a mixture of two lipids in a small bag?
:::

::: exercise exr:pck-room-in-a-honeycomb {level=3 kind=derivation}
Equal round rods lie side by side.

::: figure fig:pck-problem-honeycomb {fig=p8-09-problem-honeycomb-cell width=0.9}
For @exr:pck-room-in-a-honeycomb. Rods from the end, and the cell that belongs to one of them.
:::

- *(a)* Show that the cell has the area $\tfrac{\sqrt3}{2}d^2$ if the rods are $d$ apart.
- *(b)* Which share is filled when they touch? And when they lie in squares and not in a honeycomb?
- *(c)* Our guide has rods of 1.67 nm with a layer of heads, together 2.0 nm. How far apart are they at a share of 0.50? How much water lies between two rods at the narrowest place?
- *(d)* On the map the honeycomb ends at 63 percent by mass at 70 °C and not at 91. Give two reasons.
:::

::: exercise exr:pck-time-to-forget {level=3 kind=data}
A jerk stretches a liquid of worms and holds it. An instrument follows how the pull goes away. The points are invented.

| Time, s | 0.05 | 0.2 | 0.4 | 0.6 | 0.8 | 1.2 |
| ------- | ---: | ---: | ---: | ---: | ---: | ---: |
| Pull divided by stretch, Pa | 71 | 49 | 29 | 18 | 11 | 4.0 |

::: figure fig:pck-problem-forget {fig=p8-09-problem-time-to-forget width=0.95}
For @exr:pck-time-to-forget. The points, with equal steps upwards for equal factors.
:::

- *(a)* Do the points lie on a straight line in the figure? What does this say about the number of times in the liquid?
- *(b)* Read $G$ and $\tau$.
- *(c)* How thick is the liquid when it flows slowly?
- *(d)* The mesh of a net has about the width $\xi = (k_\mathrm{B}T/G)^{1/3}$. How wide is it here? Compare it with the thickness of a worm.
- *(e)* With more salt $G$ stays and $\tau$ falls to a fifth. What has changed in the net, and what has not?
:::

::: exercise exr:pck-whose-map {level=3 kind=data views=true}
Three maps have lost their names (@fig:pck-problem-whose-map). They belong to the three soaps of the table in @sec:pck-two-tails-map: one tail with 12 carbons, one with 16, and two tails with 12.

::: figure fig:pck-problem-whose-map {fig=p8-09-problem-whose-map width=1}
For @exr:pck-whose-map. Redrawn from an open file [@phdat2025]. Only four kinds of land are marked.
:::

- *(a)* Which map belongs to which soap? Give two reasons for each.
- *(b)* On which map is there no honeycomb at any temperature? What has the molecule to do with it?
- *(c)* Below which temperature is each of the two others useless for washing?
- *(d)* The honeycomb of the longer tail begins at a smaller share of soap. The packing number does not know the length of the tail. So what else could be behind it?
:::
