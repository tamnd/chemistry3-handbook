---
title: The Lines of a Plate
---

## The first letter {#sec:lok-first-letter}

Here is the first letter. A little of the plate was ground to a powder and lay in the beam of a copper tube with the wavelength 154.06 pm [@nistxray2026]. (Such a tube stands in a closed machine and belongs to people who were trained for it. You will only ever need its paper.)

::: figure fig:lok-lines {fig=m3-03-lines-of-alumina width=1}
The pattern of alumina. The places are computed from the cell, and the heights were measured [@swanson1960]. As in M2, the height is drawn as the root of the strength, so that weak lines can be seen. The first four strong lines carry their angle.
:::

The four marked lines stand at 25.58°, 35.15°, 37.78° and 43.36°. If you have a card with these numbers on it, you can compare them, and you are done in a minute. That is what laboratories do. They have a file with a long row of cards, and a program looks through it. But where do the four numbers come from? If you know that, you can also say how far off a line may be.

## From the cell to the angle {#sec:lok-cell-to-angle}

You have done this for cubes. There one edge is enough (@eq:pdr-distance). The cell of alumina is no cube. Seen from above it is a rhombus with the edge $a$ and the angle 120°, and it stands high: $a = \qty{475.8}{pm}$ and $c = \qty{1299.1}{pm}$ [@swanson1960]. In M2 you have met the crystal under its name corundum.

::: figure fig:lok-cell {fig=m3-03-cell-of-alumina width=1 interactive=cell-of-alumina}
The cell of alumina, from measured places [@cod1000017]. Six layers of oxygen lie one above the other. Between two layers there are holes for aluminium, and two out of three of them are filled. Turn it, and the layers show themselves. The balls are drawn small, to let you look through.
:::

Now for the planes. Those that lie flat like the layers have the numbers 0 0 *l*. Their distance is $c$ divided by *l*, and the edge $a$ has no say in it. Those that stand upright have the numbers *h k* 0, and here $c$ has no say. All others lean, and both edges count:

$$\frac{1}{d^2} = \frac{4}{3}\,\frac{h^2 + hk + k^2}{a^2} + \frac{l^2}{c^2}$$ {#eq:lok-distance}

The first part is the upright share and the second the flat one. The factor 4/3 and the term *hk* are there because the edges meet at 120° and not at a right angle. Test it with a plane that you can see: 1 1 0 cuts the rhombus along its short diagonal, and its planes are half an edge apart. The formula gives $1/d^2 = 4 \times 3/(3a^2)$, so $d = a/2$. Good.

::: example ex:lok-first-lines (Four lines from two edges)
*Can the plate be alumina? Compute where its first four strong lines must stand, for 0 1 2, 1 0 4, 1 1 0 and 1 1 3. Then compute the density as a second test.*

*Work it out.* For 0 1 2 the upright part is $\tfrac43 \times 1/475.8^2 = \qty{5.890e-6}{pm^{-2}}$ and the flat part is $4/1299.1^2 = \qty{2.370e-6}{pm^{-2}}$. The sum is $8.260 \times 10^{-6}$, and its root turned over gives $d = \qty{347.9}{pm}$.

Bragg's law says $\sin\theta = \lambda/2d = 154.06/695.9 = 0.2214$, so $\theta = 12.79°$, and the line stands at the double, 25.58°.

The three others go the same way:

| Planes | Distance in pm | Line at |
| --- | ---: | ---: |
| 0 1 2 | 347.9 | 25.58° |
| 1 0 4 | 255.1 | 35.15° |
| 1 1 0 | 237.9 | 37.78° |
| 1 1 3 | 208.5 | 43.36° |

Table: The first four strong lines of alumina, computed from its cell.

*The density.* The base of the cell is $a^2 \sin 120°$, so the cell has $475.8^2 \times 0.8660 \times 1299.1 = \qty{2.547e8}{pm^3}$. That is 2.547 × 10⁻²² cm³. In it are six times $\ce{Al2O3}$, with $6 \times 101.96/(6.022 \times 10^{23}) = \qty{1.0159e-21}{g}$. The quotient is 3.99 g/cm³.

*Look back.* The lines agree with the letter to 0.01°. So the plate *can* be alumina. Is it? The density of a real piece is lower if it has holes in it, and no line tells you about the holes. Weigh the plate and measure its volume: if you find 3.7 where the crystal has 3.99, then some 7 percent of the plate is air @eq:spo-porosity.
:::

How near must a line be? The edges are good to about a thousandth. One thousandth more in the distance moves the line at 43.36° by 0.05°. Then there is the powder itself: when it lies a little too high in the holder, all lines move together. So a rule for this chapter: *four lines, each within a tenth of a degree, and no strong line missing.* One line that fits is nothing. Somewhere in the file there is always a solid with a line at 35.2°.

## Almost the same row {#sec:lok-almost}

Chromium oxide, $\ce{Cr2O3}$, builds the same crystal, with somewhat larger ions. So it has the same row of lines, one for one, and each stands at a smaller angle. The first is at 24.5° and not at 25.6° [@swanson1955a]. A glance at the shape of the pattern, and you would call it alumina.

::: figure fig:lok-check-alumina {fig=m3-03-check-is-it-alumina width=1}
For @chk:lok-is-it-alumina. Three patterns from measured lines [@swanson1960; @swanson1955a; @swanson1953]. The broken marks stand where alumina has its first four strong lines.
:::

::: check chk:lok-is-it-alumina
1. Which of the three patterns in @fig:lok-check-alumina is alumina?
2. One of the others has the same crystal with larger ions. Which one, and how do you see it?
3. The third pattern has a line near 43.1°, only a fifth of a degree away from a line of alumina. Why is this no hint of alumina?
4. For planes 0 0 *l* of alumina, which *l* gives the first line, and at which angle? (Use that only every sixth gives a line.)
:::

## Broad lines, small crystals {#sec:lok-broad}

A second laboratory sends a pattern of another white powder. The lines stand at the same angles, and each of them is broad, more hill than line. Did somebody work badly?

Perhaps, but there is a better reason. In M2 you saw that a line is sharp because many planes agree (@sec:pdr-few-planes). A small crystal has few planes, so its line is broad. The width of a line at half of its height, with the instrument's own part taken away, is about

$$\beta = \frac{\qty{0.9}{}\,\lambda}{L\cos\theta}$$ {#eq:lok-line-width}

where $L$ is the size of the crystals and $\beta$ is an angle in *radians* (@law:pdr-width). It is the same law as there. We write it down again because you will need it three times.

::: figure fig:lok-narrow {fig=m3-03-narrow-and-broad width=1 interactive=narrow-and-broad}
One line of alumina, at 35.15°, for crystals of 10, 40 and 200 nm. This is a model from @eq:lok-line-width, and the area below each curve is the same. Slide the size, and see when the line stops getting narrower for the eye.
:::

::: example ex:lok-line-width (How large are the crystals?)
*The line at 35.15° is 0.2° broad at half of its height, after the part of the instrument was taken away. How large are the crystals?*

*Work it out.* First turn degrees into radians: $\beta = 0.2 \times \pi/180 = 0.003491$. Then take half of 35.15° for $\theta$: $\cos 17.575° = 0.9533$. So

$$L = \frac{\qty{0.9}{} \times \qty{154.06}{}}{\qty{0.003491}{} \times \qty{0.9533}{}} = \qty{4.17e4}{pm} = \qty{42}{nm}.$$

*Look back.* Two traps are in this sum. The angle must be in radians, or you get 0.7 nm, a crystal of a few atoms. And it is $\theta$, half of what stands on the axis. A last doubt: "small" means the size of one crystal and not of a grain of the powder. A grain that you can see may be a heap of a million small crystals.
:::

For crystals of 200 nm the width is 0.04°. When the machine adds 0.1° of its own, everything above 100 nm looks alike. So the method works for small crystals and is blind for the large ones. A plate with grains of some micrometres gives sharp lines, and they say "larger than that" and nothing else.

## The hill of a glass {#sec:lok-hill}

Suppose the first letter had shown no line at all, and one soft hill.

::: figure fig:lok-glass-hill {fig=m3-03-glass-has-a-hill width=1}
Quartz and silica glass, both $\ce{SiO2}$. The lines of quartz are measured [@swanson1954]. For the glass only the place of the top is measured [@benmore2021]; the shape of the hill is a model.
:::

That is an answer too. In a glass each silicon atom has its four oxygen atoms, as in quartz, but the pattern never repeats. There are no planes. What is left is one usual distance between neighbouring groups, about 411 pm, and it gives a hill round 21.6°.

Now a warning. A hill says "no crystal". It does not say which glass. And in a mixture the hill is easy to miss: ten percent of glass in a plate of crystals lies low and wide below the lines, and an eye that looks for lines looks past it. For this chapter remember the sentence the other way round: *a pattern with lines does not say that all of the sample is crystal.*

So the first letter of the plate gives you this: there is a crystal in it with the cell of alumina, and its crystals are larger than about 100 nm. It says nothing yet about glass between the grains, about a percent of something else, and about holes.
