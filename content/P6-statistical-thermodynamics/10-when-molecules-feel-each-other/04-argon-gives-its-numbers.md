---
title: Argon gives its numbers
---

Until now you went from the pair to the gas. But nobody has ever put two argon atoms on a balance. What you have is the gas. Can you walk the road backwards?

## Three numbers from nine {#sec:vir-three-numbers}

You know nine values of $B(T)$, and you look for $d$, $\lambda$ and $\varepsilon$ of @eq:vir-square-well. Each of them has its own place in the curve.

- *The hot end* tells the size. There the hill is low, and $B(T)$ comes near $b$.
- *The zero* tells the depth, if the width is known. There the hill is as large as the hole.
- *The cold end* tells depth and width apart. There a deep and narrow valley wins much more than a flat and wide one.

You can do this with a pencil, and the data lab of this chapter does. A program does it by trying: it changes the three numbers until the squares of the nine misses have the smallest sum. It finds 0.304 nm, 1.69 and 96 K. We use the rounder numbers 0.307 nm, 1.70 and 93 K, for they fit nearly as well.

::: example ex:vir-argon-well (Nine numbers back)
With 0.307 nm, 1.70 and 93 K the well gives these values, in cm³/mol:

| $T$ in K | 100 | 150 | 200 | 273.15 | 300 | 400 | 500 | 600 | 700 |
| ------------- | -----: | ----: | ----: | -----: | ----: | ---: | ---: | ---: | ---: |
| the well | −182.6 | −86.2 | −48.0 | −21.4 | −15.4 | −0.9 | 7.3 | 12.6 | 16.2 |
| the table | −182.7 | −86.3 | −48.0 | −21.2 | −15.2 | −0.8 | 7.0 | 11.9 | 15.1 |

*Check one of them.* At 100 K the factor is $\mathrm{e}^{0.93} = 2.535$. The hill is $3.913\times1.535 = 6.005$ times the hole, and $36.49\times(1 - 6.005) = -182.6$.

*Look back.* Seven of the nine agree within 0.3. The two hottest are too high, by 0.7 and 1.1. @fig:vir-misfit shows the misses one by one.
:::

::: figure fig:vir-three-from-nine {fig=p6-10-three-numbers-from-nine width=1}
The nine points for argon [@nistgas2026], and the curve of the valley with straight walls.
:::

::: figure fig:vir-misfit {fig=p6-10-misfit-of-the-well width=1}
What the well gives, less what the table gives. In the heat the well misses in one direction only.
:::

Look at the way of the misses. They are not spread by chance. They grow with the temperature. This is a message. In a hot gas the atoms run into each other harder, and they come a little closer than 0.307 nm. A real wall gives way, and ours does not. So the measured $B(T)$ falls behind the well. *A miss with a pattern tells you what the model has left out.*

## A smooth curve with two numbers {#sec:vir-smooth}

A wall that gives way has the curve of P1 (@mod:sti-well). Here we write it in the form that most tables use:
$$ u(r) = 4\varepsilon_\mathrm{p}\left[\left(\frac{\sigma_\mathrm{p}}{r}\right)^{12} - \left(\frac{\sigma_\mathrm{p}}{r}\right)^{6}\right]. $$ {#eq:vir-smooth}
At the distance $\sigma_\mathrm{p}$ the energy is zero, and $\varepsilon_\mathrm{p}$ is the depth of the valley. (Other books write both letters without the index.) The lowest point is at $\sqrt[6]{2}\,\sigma_\mathrm{p}$, and this is the $r_0$ of P1. For this curve there is no short formula for $B(T)$. A program adds up the shells of @eq:vir-b-of-t.

::: example ex:vir-smooth-curve (Two numbers for nine)
Our fit has $\sigma_\mathrm{p} = \qty{0.3486}{nm}$ and $\varepsilon_\mathrm{p}/k = \qty{118}{K}$. The nine values are −180.6, −88.2, −49.7, −22.0, −15.6, −0.4, 8.1, 13.4 and 17.0 cm³/mol.

*Compare.* The largest miss is 2.1, at 100 K. The well did better. But the well had three numbers to turn, and this curve has two.

*The valley.* Its lowest point lies at $\sqrt[6]{2}\times\qty{0.3486}{nm} = \qty{0.391}{nm}$.
:::

@fig:vir-smooth-square shows the two energies side by side, and the two curves of $B(T)$. The energies look unlike. The curves of $B(T)$ lie almost on each other.

::: figure fig:vir-smooth-square {fig=p6-10-smooth-or-square width=1}
Left: two pair curves for argon, one with corners and one without. Right: the $B(T)$ of both. The points are from [@nistgas2026].
:::

## What a fit does not say {#sec:vir-fit-hides}

This should worry you. Two valleys that look so unlike give the same gas. How much do the nine numbers say about the valley?

::: example ex:vir-two-wells-one-fit (A narrow valley and a wide one)
Choose the reach $\lambda$ yourself, and let the program find the other two numbers.

| $\lambda$ | $d$ in nm | outer edge in nm | $\varepsilon/k$ in K | mean miss in cm³/mol |
| ----: | ----: | ----: | ----: | ----: |
| 1.60 | 0.296 | 0.473 | 115 | 1.5 |
| 1.70 | 0.305 | 0.519 | 94 | 0.4 |
| 1.80 | 0.313 | 0.564 | 77 | 1.5 |

The deepest valley is half as deep again as the flattest, and still each of the three gives all nine values within 3 cm³/mol. The mean miss is the root of the mean square.

*Look back.* A narrow valley must be deep, and a wide one may be flat. The gas feels the room of the valley times its bonus, and not the two by themselves.
:::

::: figure fig:vir-fit-hides {fig=p6-10-what-a-fit-hides width=1}
The three valleys of the example, and what they give for the nine points. From the right side nobody would guess how different the left side is.
:::

So what may you believe? The size, to about 3 % among wells with straight walls. (The smooth curve has another wall, and its number is 0.349 nm.) The depth, only together with the width. That the wall is steep and most of the pull comes from less than two diameters: yes. *The shape of the valley: no.* A curve $B(T)$ is one number for each temperature, and in each of them the whole valley is added up.

The shape comes from other work. Two beams of atoms cross in a vacuum, and a detector counts how many are turned by which angle (@fig:vir-beam). Atoms that pass at different distances are turned by different angles, so the angles tell the shape. A computer can also compute the energy of two atoms from their electrons. For argon this gives a lowest point at 0.376 nm and a depth of 1.19 kJ/mol, which is 143 K times $R$ [@patkowski2010]. (We read the summary of this paper.) Our smooth fit has 0.391 nm and 118 K. It misses the distance by 4 % and the depth by 17 %, though it gives back the gas so well. *A good fit is no proof of the numbers in it.*

::: figure fig:vir-beam {fig=p6-10-what-a-beam-adds width=1}
Three atoms fly past a fourth one at different distances, computed with our smooth curve. Near ones bounce off, middle ones are pulled in a little, and far ones hardly turn.
:::

::: check chk:vir-boyle
1. @fig:vir-check-boyle has $B(T)$ for three gases. For each of them, at which temperature does it look ideal at low pressure?
2. Which of the three has the deepest valley?
3. Two gases have valleys with the same depth and the same $\lambda$, but one has the larger atoms. What is the same in their curves, and what is not?
:::

::: figure fig:vir-check-boyle {fig=p6-10-check-boyle width=0.9}
For the first two questions. Three gases from the tables [@nistgas2026], with their names taken off.
:::

You have a size and a pull for argon. Van der Waals had a size and a pull for each gas in 1873. Are they the same two?
