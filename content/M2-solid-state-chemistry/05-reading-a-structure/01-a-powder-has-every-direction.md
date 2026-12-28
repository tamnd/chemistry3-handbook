---
title: A Powder Has Every Direction
---

## One crystal is choosy {#sec:pdr-one-crystal}

Put one crystal in a ray of X-rays. The ray has one wavelength, and the crystal stands still. What comes out? Mostly nothing. A stack of planes answers only when it stands at the right angle to the ray (@law:brg-bragg). A crystal that stands anywhere has a few stacks at the right angle by luck, or none.

Now take ten crystals, each turned in its own way. More of them happen to stand right, and each gives its own spot. Then take a powder. In one cubic millimetre there is room for 1,000,000,000 grains with an edge of 1 µm. For each stack of planes there are many grains at the right angle, turned around the ray in all directions. Their spots stand side by side, and they join to a ring.

::: figure fig:pdr-spots-become-rings {fig=m2-05-spots-become-rings width=1 interactive=spots-become-rings}
Salt in a ray, on a screen behind it. The black disc is the ray that went straight through. The turns of the crystals are random numbers from a computer, and a plane answers when it stands within 1.2° of the right angle. Move the number of crystals: the rings come out of the spots.
:::

Look at the third picture. The spots do not fill the screen. They lie on five circles, because salt has five distances between planes that can answer inside this picture. More crystals make the circles closed, but they make no sixth circle. The *place* of a ring belongs to the solid. How well the ring is filled belongs to the powder.

This is why people grind a sample. In a powder with few large grains the rings have gaps, and a line can look weak only because few grains stood right.

## From a ring to a line {#sec:pdr-ring-to-line}

A ring has one number in it: its angle. So nobody needs the whole screen. A detector walks along an arc, from the straight ray outwards, and counts at each angle. When it crosses a ring, the count jumps up.

::: figure fig:pdr-ring-to-line {fig=m2-05-ring-to-line width=1}
A detector walks across the rings and counts. The result is a row of peaks. The angle between the straight ray and the detector is $2\theta$.
:::

Why does the axis say $2\theta$ and not $\theta$? The planes are hit at the angle $\theta$, and the ray leaves them at the angle $\theta$. So it is turned by both together. The planes are inside a grain, and nobody sees them. The turn from the straight ray is what the instrument reads.

::: definition def:pdr-powder-pattern (Powder pattern) {lean="none: a definition, with nothing to prove"}
A **powder pattern** is the number of X-rays that a powder sends out at each angle $2\theta$ to the straight ray, for one known wavelength. Its peaks are called lines. The *place* of a line comes from a distance between planes. The *strength* of a line comes from what sits on these planes.
:::

People say "line", because the rings on a narrow strip of film looked like lines. In this chapter most patterns are drawn from tables that were measured in the 1950s with rays from copper, of 154.05 pm [@swanson1953; @swanson1953a; @swanson1955]. We compute with 154.06 pm, the value of a newer table [@nistxray2026]. The difference changes no digit that you read here.

> **How our patterns are drawn.** A line with the strength 4 stands beside one with 100 like a blade of grass beside a tree. So the height of a peak goes with the *square root* of its strength: a line of strength 25 is drawn half as high as one of 100. When a figure uses the strength itself, its caption says so.

::: safety {}
X-rays harm living tissue, and nobody feels it at the time. The instruments that measured these lines stand in closed housings, and trained people use them. This chapter reads their results. It says nothing about how such rays are made.
:::

## Not a spectrum {#sec:pdr-not-a-spectrum}

A pattern looks like a spectrum. Both are a flat line with peaks. This likeness is a trap, and professionals fall into it too. In 2024 there were 17,723 papers with the words "XRD spectrum" or "XRD spectra". They are about 19 % of the papers that name a spectrum or a pattern of X-ray diffraction, which people shorten to XRD [@casas2026].

::: figure fig:pdr-what-is-on-the-axis {fig=m2-05-what-is-on-the-axis width=1}
Above, a spectrum: the lamp of hydrogen sends out three colours, and the axis is the wavelength. Below, a pattern: one wavelength goes in and the same comes out, and the axis is an angle. The heights of the three colours are drawn by us.
:::

Ask what the axis counts.

- In a *spectrum* many wavelengths come, and each peak says: *this one* was sent out or taken in. The peaks tell about steps of energy inside atoms or molecules.
- In a *pattern* there is one wavelength, before and after. Each peak says: in *this direction* the waves of many atoms agree. The peaks tell about distances between atoms.

The difference has a use. The same powder gives other angles when the wavelength is changed, because the distances are fixed and the angles are not. So an angle means nothing without the wavelength beside it. A list of distances holds for every instrument in the world.

There are instruments that keep the angle fixed and send many wavelengths. They measure the same distances on another axis [@casas2026]. This chapter has one wavelength, and it says so at each figure.

::: check chk:a-powder-has-every-direction
@fig:pdr-check-which-axis shows three curves with peaks. Which one is a powder pattern? Say for each of the three what a peak means.
:::

::: figure fig:pdr-check-which-axis {fig=m2-05-check-which-axis width=1}
For @chk:a-powder-has-every-direction. Curve (a) and curve (c) are invented.
:::
