---
title: Rings around a bead
---

Think of a flat tray, 12 cm by 12 cm, with an edge. In it lie 200 beads in one layer, each 6 mm wide. Somebody has shaken it a little and set it down. @fig:rdf-rings shows such a tray. In this one a program did the shaking, with random numbers, and its only rule was that two beads cannot overlap.

## Count in rings {#sec:rdf-rings}

Look at the red bead. How far away are the others? You could write 199 distances on a list. It is better to sort them. Draw circles around the red bead, with the radius 2 mm, 4 mm, 6 mm and so on. Now you have rings. Count the *middles* of the beads in each ring.

::: figure fig:rdf-rings {fig=p6-11-rings-on-a-photograph width=1}
A tray with 200 beads, simulated. The rings around the red bead are 2 mm wide. A bead belongs to the ring that holds its middle, the small dot.
:::

The first three rings are empty. No middle can be nearer than 6 mm, because there the two beads would overlap. In the fourth ring, from 6 to 8 mm, there is one bead. The next ones have 0, 4, 2 and 3.

Does the count grow with the distance? It does, and there is nothing interesting in it. A ring farther out is longer, so it has more room (@fig:rdf-chance-ring). We must take this away first.

::: figure fig:rdf-chance-ring {fig=p6-11-chance-in-a-ring width=0.9}
Three rings of the same width. Points were thrown on the sheet at random. The outer ring has more of them only because it is larger.
:::

## Divide by chance {#sec:rdf-divide}

What would pure chance put into a ring? The tray has 200 beads on 14,400 mm². That is $\rho = 0.0139$ beads for each mm². Chance gives each mm² the same share, wherever it is. So a ring with the area $A$ gets $\rho A$ beads. We divide the count by this number.

::: example ex:rdf-tray (One ring)
How many beads would chance put into the ring from 6 to 8 mm?

The area is $\pi\,(8^2 - 6^2) = 88.0$ mm². Times 0.0139 this is 1.22 beads.

We counted one, and $1/1.22 = 0.82$. So here are 0.82 times as many as chance gives. In the ring from 10 to 12 mm there are four, and chance gives 1.92. The ratio is 2.08.

*Look back.* A ratio above one means "more often than by chance", and one under one means "less often". You need no knowledge of the beads for this, only a ruler.
:::

| ring in mm | 0 to 2 | 2 to 4 | 4 to 6 | 6 to 8 | 8 to 10 | 10 to 12 | 12 to 14 | 14 to 16 |
| ------------ | -----: | -----: | -----: | -----: | ------: | -------: | -------: | -------: |
| beads | 0 | 0 | 0 | 1 | 0 | 4 | 2 | 3 |
| by chance | 0.17 | 0.52 | 0.87 | 1.22 | 1.57 | 1.92 | 2.27 | 2.62 |
| ratio | 0 | 0 | 0 | 0.82 | 0 | 2.08 | 0.88 | 1.15 |

Table: Eight rings around the red bead.

This jumps up and down. Is it the structure of the tray? No, it is one bead. Another one has other neighbours. We have to ask many of them.

## Ask many beads {#sec:rdf-many}

@fig:rdf-many-centres has the same count for one bead, for ten beads, and for all 88 beads that are at least 20 mm from the edge. (Nearer to the edge a ring would stick out of the tray.) The jumps go away, and a shape stays.

::: figure fig:rdf-many-centres {fig=p6-11-many-centres width=1}
The ratio in rings of 2 mm. Left: around the red bead. Middle: the mean of ten beads. Right: the mean of 88 beads. All from the tray of @fig:rdf-rings, simulated.
:::

And this shape is worth a look. Up to 6 mm there is nothing. Then comes a peak: beside a bead you find another one 1.5 times as often as by chance. Then there is a valley with 0.7, and after that the ratio stays near one. *Far away a bead knows nothing of the first one.*

::: figure fig:rdf-move-ring {fig=p6-11-move-the-ring width=1 interactive=move-the-ring}
Move the ring outwards. The beads in it are counted, and the count is divided by chance. On the web page you choose the ring and the number of beads that are asked.
:::

Now give the ratio a name. In a real liquid the rings become shells, for the neighbours are on all sides. A shell with the radius $r$ and the thickness $\mathrm{d}r$ has the room $4\pi r^2\,\mathrm{d}r$. With $\rho$ molecules in a unit of volume, chance puts $4\pi r^2\rho\,\mathrm{d}r$ into it.

::: definition def:rdf-g (Pair distribution function) {lean="none: a definition, with nothing to prove"}
Count the molecules in a thin shell with the radius $r$ around one molecule. Take the mean over all molecules and over many moments, and call it $\mathrm{d}n$. The **pair distribution function** is this number, divided by the number that chance gives:
$$ g(r) = \frac{\mathrm{d}n}{4\pi r^2\rho\,\mathrm{d}r}. $$ {#eq:rdf-g}
On a flat tray $2\pi r$ stands in place of $4\pi r^2$, and $\rho$ is the number in a unit of area.
:::

It is a pure number. Zero means "never", one means "as by chance", and 2.5 means "two and a half times as often as by chance". It says nothing about directions and nothing about time. A liquid that runs and a liquid that stands have the same $g(r)$, as long as the distances have the same distribution.

You can also go back. If you know $g(r)$, you know the count. The number of neighbours up to a distance $R$ is the sum over the shells:
$$ n(R) = \int_0^R 4\pi r^2\rho\,g(r)\,\mathrm{d}r. $$ {#eq:rdf-count}

Look at the tray once more. The rule was that two beads cannot overlap. *Nothing in the program pulls one bead to another. But the ratio beside a bead is 1.5.* A number like this asks for a reason. The tray is too full to be counted by hand, so we take something smaller.

::: check chk:rdf-rings
1. @fig:rdf-check-ring has another tray, with one ring that is coloured. Count its beads, and compute the ratio.
2. Somebody has beads of 12 mm and a tray of 24 cm by 24 cm, also with 200 beads. What happens to the curve?
3. A classmate forgets to divide by chance and draws the counts. What does this curve do at large distances?
:::

::: figure fig:rdf-check-ring {fig=p6-11-check-count-a-ring width=0.9}
For the first question. The coloured ring goes from 12 to 14 mm around the red bead. The tray has 200 beads on 14,400 mm².
:::
