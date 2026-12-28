---
title: One line for all shapes
---

Few catalysts are sold as flat slabs. They come as beads, as little rods, as rings. Do we have to do the whole sum again for each of them? For the bead we do it once, because it is short. After that you will see that it was hardly needed.

## The bead and the rod {#sec:pel-sphere-and-rod}

In a bead, the shells get smaller on the way to the middle. A shell at the distance $r$ has the area $4\pi r^2$. This changes the account a little and the answer a little.

::: derivation der:pel-sphere
*Step 1, one shell.* What comes in through the outer side of a thin shell, minus what goes out through its inner side, is used up in it:
$$ D_\mathrm{eff}\,\frac{\mathrm{d}}{\mathrm{d}r}\!\left(4\pi r^2\,\frac{\mathrm{d}c}{\mathrm{d}r}\right) = k\,c\,4\pi r^2 . $$

*Step 2, a trick.* Look at $u = r\,c$ in place of $c$. From $c = u/r$ you get $r^2\,\mathrm{d}c/\mathrm{d}r = r\,\mathrm{d}u/\mathrm{d}r - u$. Differentiate once more. Two terms cancel, and $r\,\mathrm{d}^2u/\mathrm{d}r^2$ is left. So
$$ D_\mathrm{eff}\,\frac{\mathrm{d}^2u}{\mathrm{d}r^2} = k\,u . $$
This is the balance of the slab, @eq:pel-slab-balance, with $u$ in the place of $c$.

*Step 3, the curve.* In the middle $u = 0$, because $r = 0$ there. Of the two exponentials only their difference does this, so $u$ is proportional to $\sinh(r/\text{reach})$. The bead has the radius $r_0$ and sees $c_\mathrm{s}$ at its outside:
$$ \frac{c}{c_\mathrm{s}} = \frac{r_0}{r}\,\frac{\sinh(r/\text{reach})}{\sinh(r_0/\text{reach})} . $$ {#eq:pel-sphere-profile}

*Step 4, the share.* As before, take the slope at the outside, multiply it by the area and by $D_\mathrm{eff}$, and divide by $\tfrac43\pi r_0^3\,k\,c_\mathrm{s}$. The volume of a bead divided by its surface is $r_0/3$, so $\varphi$ is a third of $r_0/\text{reach}$. With it,
$$ \eta_\mathrm{eff} = \frac{1}{\varphi}\left(\frac{1}{\tanh 3\varphi} - \frac{1}{3\varphi}\right) . $$ {#eq:pel-sphere-share}
:::

For a long rod the sum goes the same way. It needs a function that is not on your calculator, and we had a program do it.

## Volume over surface {#sec:pel-volume-over-surface}

Why did we divide the volume by the surface? Think of a large $\varphi$, where only a skin works. The skin is one reach thick, whatever the body looks like. So
$$ \text{share that works} = \frac{\text{skin}}{\text{body}} = \frac{\text{surface}\times\text{reach}}{\text{volume}} = \frac{\text{reach}}{L} = \frac1\varphi . $$
With $L$ as volume over surface, every body ends on the line $1/\varphi$, and with a small $\varphi$ every body begins at 1. The two ends agree by themselves. Only the bend in the middle can differ. The idea comes from Rutherford Aris, who wrote about it in 1957 [@davis2003].

::: figure fig:pel-volume-over-surface {fig=t6-09-volume-over-surface width=1}
Three bodies with the same volume over surface $L$. The slab has half the thickness $L$, the rod the radius $2L$, the sphere the radius $3L$.
:::

A sphere may be three times as thick as you would think from the slab (@fig:pel-volume-over-surface). It has its door on all sides, and most of its stuff lies near the door.

How well do the bends agree?

::: figure fig:pel-three-shapes-one-line {fig=t6-09-three-shapes-one-line width=1}
Left: slab, rod and sphere against half their thickness or their radius. Right: the same three against volume over surface.
:::

On the right side of @fig:pel-three-shapes-one-line you need good eyes to see three lines. The largest gap lies near $\varphi = 1.6$. There the formula of the slab gives 16 percent more than that of the sphere. For a rod the gap is at most 12 percent.

Compare this with what you know about $D_\mathrm{eff}$, a factor of three. So here is the rule for daily work: *for any form, take $L$ as volume over surface and use $\tanh\varphi/\varphi$.* When you need better than that and have good numbers, use the formula of the sphere.

::: example ex:pel-four-beads (One stuff, four sizes)
*The question.* Our bead has $k = \qty{1}{s^{-1}}$ and $D_\mathrm{eff} = \qty{1.0e-9}{m^2/s}$, so the reach is 31.6 µm. Which share works in beads of 4, 2, 1 and 0.2 mm?

*The sum for 4 mm.* $L = \qty{2000}{\micro m}/3 = \qty{667}{\micro m}$, and $\varphi = 667/31.6 = 21.1$. The $\tanh$ in @eq:pel-sphere-share is 1, so $\eta_\mathrm{eff} = (1 - 1/63.2)/21.1 = 0.047$.

*The others* go in the same way.

<!-- chb:allow H003 one table: four sizes of one model bead -->
| width | $\varphi$ | $\eta_\mathrm{eff}$ | work of one gram, 4 mm = 1 |
| :-- | --: | --: | --: |
| 4 mm | 21.1 | 0.047 | 1 |
| 2 mm | 10.5 | 0.092 | 1.97 |
| 1 mm | 5.27 | 0.178 | 3.81 |
| 0.2 mm | 1.05 | 0.652 | 14.0 |

*Look back.* Here are the "nearly four times" of the first page. In the bead of 4 mm less than a twentieth of the catalyst earns its place. And the grains of 1 mm are no triumph either: more than four fifths of them still sleep.
:::

## A real one {#sec:pel-a-real-one}

So far each number of a bead was ours. Here is a measured one. A group of chemists put an enzyme into soft beads and let it take the colour from a red dye in water [@ahmedi2015]. The beads were about 3.2 mm wide. An enzyme is a catalyst, a soft bead full of water has pores, and the dye must wander in. It is our case.

::: example ex:pel-dye-in-beads (A dye and an enzyme)
*What the study gives.* The enzyme in the beads made the dye pale at 0.598 of the speed of the same enzyme free in the water. In our words, $\eta_\mathrm{eff} = 0.598$. The rate constant without the hindrance was $\qty{1.4e-3}{s^{-1}}$. From these two the authors computed a modulus of 1.215 and $D_\mathrm{eff} = \qty{2.7e-6}{cm^2/s}$.

*Check their sum.* Put 1.215 into @eq:pel-sphere-share. With $3\varphi = 3.645$ and $\tanh 3.645 = 0.9986$ you get
$$ \eta_\mathrm{eff} = \frac{1.0014 - 0.2743}{1.215} = 0.598 . $$

*Check the size.* $D_\mathrm{eff} = \qty{2.7e-10}{m^2/s}$, so the reach is $\sqrt{2.7\times10^{-10}/(1.4\times10^{-3})} = \qty{0.44}{mm}$. The modulus says that $L$ is 1.215 reaches, 0.53 mm. A sphere has three times this as its radius, so it is 3.2 mm wide, as they say.

*Look back.* Be careful with the first agreement. The modulus was *computed* from 0.598 with this same formula. So it had to come back, and it is no proof that the model is right. A proof would need beads of a second size. What the numbers do tell us is the scale: a slow reaction, seven hundred times slower than our invented one, forgives a bead of 3 mm, and six tenths of it work.
:::

::: check chk:pel-one-line-for-all-shapes
1. A little cube has edges of 3 mm. How large is its $L$? How wide is a sphere with the same $L$?
2. A long rod and a bead have the same width of 2 mm and the same stuff, and the reaction is fast. Which one does more for each gram, and by how much?
3. Use the formula of the slab for the beads with the enzyme, $\varphi = 1.215$. What do you get, and how far off is it?
:::
