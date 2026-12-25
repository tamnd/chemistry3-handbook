---
title: Shells of a liquid
---

Now a real liquid. In 1973 four people sent neutrons through liquid argon at 85 K, about one degree above the point where it freezes [@yarnell1973]. In 2025 others took their numbers and computed $g(r)$ again, with an error for each distance [@sullivan2025]. Section 4 tells how one comes from neutrons to this curve. First we read it.

::: figure fig:rdf-parts {fig=p6-11-parts-of-the-curve width=1}
The pair distribution function of liquid argon at 85 K, measured. The grey band is the error, two standard deviations to each side; it is hardly wider than the line. Numbers of [@sullivan2025], MIT licence, with other units.
:::

## Read it from left to right {#sec:rdf-read}

- *Zero, up to 0.32 nm.* No other atom comes so near. This is the size of the atom, seen from outside.
- *The first peak, 3.13 at 0.364 nm.* Here sit the nearest neighbours. They are there three times as often as by chance.
- *The valley, 0.57 at 0.519 nm.* The neighbours fill the space around the atom, and for the next ones there is no room yet.
- *The second peak, 1.28 at 0.70 nm.* These are the neighbours of the neighbours. The peak is lower and wider, for they can sit in many ways.
- *More hills, each one weaker,* at 1.01 and 1.33 nm.
- *One, from about 1.5 nm.* A liquid forgets. Four atoms away an atom has no influence any more.

Compare this with a crystal and with a gas (@fig:rdf-order-fades). In a crystal the peaks go on for ever, because each atom has its place. In the gas there is one low hill, which is the pull of the pair, and nothing after it. The liquid has *order that fades*. This is the short answer to the question what a liquid is.

::: figure fig:rdf-order-fades {fig=p6-11-order-that-fades width=1}
Three models of argon, simulated with the pair curve of Chapter 10: a crystal at 50 K, a liquid at 100 K, a gas at 150 K with 0.2 atoms in 1 nm³. The curves stand one over the other, each with its own line for one.
:::

## How many neighbours? {#sec:rdf-neighbours}

Before Section 1 you could not ask this. Where does a neighbour begin and where does it end? The curve gives an answer: count up to the first valley. @eq:rdf-count does it.

::: example ex:rdf-first-shell (The neighbours of an argon atom)
Liquid argon at 85 K has 21.25 atoms in 1 nm³. How many neighbours has an atom between 0.38 and 0.42 nm, and how many up to the valley?

The shell has the room $\tfrac43\pi\,(0.42^3 - 0.38^3) = 0.0805$ nm³. Chance puts 1.71 atoms there. The curve has values from 2.7 down to 1.5 in this shell, with the mean 2.05. So there are $2.05\times1.71 = 3.5$ atoms.

The other shells go the same way:

| from, to in nm | 0 to 0.35 | 0.35 to 0.38 | 0.38 to 0.42 | 0.42 to 0.46 | 0.46 to 0.519 |
| -------------- | ------: | ------: | ------: | ------: | ------: |
| neighbours | 0.8 | 3.1 | 3.5 | 2.3 | 2.4 |

Table: The first shell of liquid argon, from the measured curve.

The sum is 12.1.

*Look back.* Twelve is also the number in the crystal of argon, where the balls are packed as close as balls can be. Melting has not taken the neighbours away. *It has taken away the order of those that come after them.*
:::

::: figure fig:rdf-first-shell {fig=p6-11-count-the-first-shell width=1}
Liquid argon at 85 K, measured. Left: the neighbours for each nanometre, $4\pi r^2\rho\,g(r)$. The coloured area up to the valley is the first shell. Right: its size as $r$ grows.
:::

A word of care. The valley does not go down to zero. So atoms go in and out of the first shell all the time, and "up to the valley" is a rule that people agreed on. Another rule gives another number. When a book tells you how many neighbours a molecule has in a liquid, look for the distance at which it stopped. (Chemists of complexes count bonds and speak of a coordination number, @def:wer-coordination-number. There nobody needs a rule for the end.)

And 12.1 is a mean. We looked at the 500 atoms of the model at 100 K, at one moment (@fig:rdf-not-all). There the numbers go from 9 to 16. Fewer than one in three has twelve.

::: figure fig:rdf-not-all {fig=p6-11-not-all-have-twelve width=0.9}
The model at 100 K, simulated: the number of neighbours nearer than 0.535 nm, for each of the 500 atoms at one moment.
:::

::: figure fig:rdf-shells {fig=p6-11-shells-in-colour width=1 interactive=shells-in-colour}
One atom of the model at 100 K with its first, its second and its third shell (simulated). Of the second and the third shell you see only the atoms behind the red one, and the blue atoms before it are drawn as rings. On the web page you turn the picture and take shells away.
:::

## Is the model any good? {#sec:rdf-model-test}

We use a model for things that nobody measured for us: where the single atoms are, and what happens at other temperatures. It has 500 atoms. They pull and push with the pair curve that Chapter 10 took from a *gas*, and they move by the laws of mechanics. Nothing about a liquid was put in, only its density. So we can test it (@fig:rdf-model-test).

::: figure fig:rdf-model-test {fig=p6-11-model-against-measurement width=1}
Liquid argon at 85 K. Points: measured. Line: the model, simulated with 500 atoms at the same density.
:::

*The shape is right.* The model has the same hills and valleys. Its first peak is 3.22 high, and the measured one 3.13. Up to 0.519 nm it has 12.4 neighbours, and argon has 12.1.

*The place is a little wrong.* The two first hills of the model stand at 0.376 and 0.716 nm. The measured ones are at 0.364 and 0.699 nm. So the atoms of the model are 2 to 3 % too large. A curve that was fitted to a gas has kept a small error, and the liquid shows it.

There was one more sign. The program begins with a crystal and lets it melt. When we began at 85 K, the crystal did *not* melt, and the curve kept the high hills of the crystal. We had to heat the model to 300 K first. Atoms that are a little too large have too little room at this density.

We use the model for what does not depend on 3 %: how the numbers of neighbours spread, and in which direction a curve goes with the temperature. We do not use it for the place of a peak.

## Water is different {#sec:rdf-water}

Do the same with water. Benmore and others measured it with X-rays, from 20 °C down to −29 °C, where it is still liquid if nothing disturbs it [@benmorewater2019]. X-rays see the oxygen atoms.

| | argon, 85 K | water, 293 K |
| ----------------------------- | -----: | -----: |
| first peak at | 0.364 nm | 0.280 nm |
| neighbours | 12.1 | 4.4 |
| second peak at | 0.699 nm | 0.454 nm |
| second distance over the first | 1.92 | 1.62 |

Table: Two measured liquids. For water the count stops at 0.33 nm.

*A water molecule has about four neighbours, not twelve.* It could have more, for there is room. But four hydrogen bonds hold it, and they point to four corners. The second peak tells the same story.

::: example ex:rdf-water-angle (An angle from two distances)
A molecule of water sits in the middle. Two of its neighbours are 0.280 nm away from it. Let the lines to them make the angle of a tetrahedron, 109.5°. How far are the two from each other?

Half of the distance is $0.280\times\sin 54.7°= 0.229$ nm. So they are 0.457 nm apart. The measured second peak is at 0.454 nm.

*Look back.* For balls that only touch, the second distance has nothing to do with an angle. In water it has. The peak is wide, so many angles are far from 109.5°. But the top of the hill is where this angle puts it.
:::

::: figure fig:rdf-water {fig=p6-11-water-is-different width=1}
Left: water at 293 K, measured [@benmorewater2019], from 0.24 nm on, and argon at 85 K, measured [@sullivan2025]. The distances are divided by the one of the first peak. Right: a molecule of water with four neighbours, drawn.
:::

## Heat the liquid {#sec:rdf-heat}

What happens to the shells when a liquid gets warm? Here we have only the model, along the line where argon boils. The density at each temperature is the measured one [@nistgas2026].

| | 100 K | 110 K | 120 K | 130 K | 140 K |
| ------------------------- | ----: | ----: | ----: | ----: | ----: |
| atoms in 1 nm³, measured | 19.8 | 18.7 | 17.5 | 16.1 | 14.2 |
| height of the first peak | 2.86 | 2.67 | 2.48 | 2.29 | 2.14 |
| its place in nm | 0.377 | 0.378 | 0.379 | 0.380 | 0.382 |
| neighbours up to 0.535 nm | 12.3 | 11.8 | 11.1 | 10.2 | 9.0 |

Table: The model of argon beside its vapour, from 100 to 140 K.

Guess before you read on. The liquid gets less dense by 28 %. If all distances grew alike, they would grow by 12 %, because $1.39^{1/3} = 1.12$. *But the first peak moves by hardly more than 1 %.* The nearest neighbours stay where they are. There are fewer of them. A warm liquid does not stretch. It gets holes, and an atom that had twelve neighbours now has nine.

All hills get lower too. The order fades sooner, and at the critical point of argon, 150.7 K, liquid and vapour are one.

::: figure fig:rdf-heat {fig=p6-11-heat-the-liquid width=1 interactive=heat-the-liquid}
Argon as a liquid beside its vapour, simulated, at five temperatures. On the web page you set the temperature and see the curve, the density and the neighbours.
:::

::: check chk:rdf-read
1. @fig:rdf-check-read has the curve of an unknown liquid. How large are its molecules, about, and how far away is the first shell?
2. Liquid A has the first valley at 0.05, and liquid B at 0.6. In which one do neighbours change places more often?
3. In a glass the atoms stand where they stood in the liquid. How does the curve of a glass look, beside the one of the liquid?
:::

::: figure fig:rdf-check-read {fig=p6-11-check-read-g width=0.9}
For the first question. The curve is invented.
:::
