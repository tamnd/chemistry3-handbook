---
title: A mirror of layers
---

Laue could compute where spots may be. But his rule allowed many more spots than the plate showed. Why were some of them missing? This was the question that Bragg took to the river [@bragg1922]. His answer was a picture: a crystal is a stack of mirrors.

The son had the idea, and the father built the instrument (@fig:brg-father-and-son). From the end of 1912 they worked on crystals together.

::: figure fig:brg-father-and-son {fig=s14-03-father-and-son width=0.75}
William Henry Bragg, the father, and William Lawrence Bragg, the son, in 1915. In that year they got the Nobel Prize together. The son was 25. Portraits: Nobel Foundation, *Les Prix Nobel*, 1915, public domain.
:::

## Layers that reflect {#sec:brg-layers-that-reflect}

The ions in salt stand in flat layers, one above the other, all at the same distance. Each layer reflects a little of the X-rays, as a window reflects a little light, and lets the rest through to the next layer. @fig:brg-layers-as-mirrors shows three layers.

::: figure fig:brg-layers-as-mirrors {fig=s14-03-layers-as-mirrors width=1}
One beam and three layers. Each layer sends a little of the beam out at the angle at which it came in. The angle is measured from the layer.
:::

One layer gives next to nothing. Thousands of layers can give a strong beam, but only if their waves are in step. Are they? The ray that goes down to the second layer has a longer way. Follow it in @fig:brg-the-longer-way.

::: figure fig:brg-the-longer-way {fig=s14-03-the-longer-way width=1}
The lower ray goes farther by the two marked pieces, one on the way in and one on the way out. For the third layer it is twice as much, and so on.
:::

If the two pieces together are one whole wavelength, then the second layer is late by one wave, the third by two, the fourth by three. All of them are in step. The crystal reflects. Turn the crystal by one degree, and the pieces are a bit longer. The second layer is a little out of step, and each layer below it a little more. Somewhere in the depth there is a partner for each layer that puts it out. The beam is gone.

So a crystal is a strange mirror. A mirror at home reflects at each angle. This one reflects only at a few. Turn it yourself in @fig:brg-layers-in-step.

::: figure fig:brg-layers-in-step {fig=s14-03-layers-in-step width=1 interactive=layers-in-step}
Three angles for the same crystal and the same rays. At which of them does the counter jump? On the web page you turn the crystal with a slider.
:::

::: misconception mis:brg-photo-of-atoms (An X-ray picture of a crystal is a photo of the atoms)
The spots are not atoms. A spot is a *direction* in which the waves are in step. A counter that turns gives a list of angles, and nothing in the list looks like an atom. The atoms are found by thinking, as in @sec:brg-from-an-angle-to-a-distance: which pattern of layers gives these angles and no others? We found no study on how learners read such pictures. A picture of a hand and a picture of a crystal have the same name, though, and @fig:brg-photo-or-list shows how different they are.
:::

::: figure fig:brg-photo-or-list {fig=s14-03-misconception-photo-of-atoms width=1}
What many people expect from an X-ray picture of salt, and what comes out of the instrument.
:::

## An instrument that turns {#sec:brg-an-instrument-that-turns}

@fig:brg-spectrometer is the instrument of the father. It has no photographic plate.

::: figure fig:brg-spectrometer {fig=s14-03-spectrometer width=0.62}
The X-ray spectrometer of William Henry Bragg. The brass tube on the right is the chamber that measures the rays. The round table in the middle carries the crystal. Photograph: Science Museum London / Science and Society Picture Library, CC BY-SA 2.0.
:::

A tube sends X-rays through a slit on the crystal. The crystal stands on a table that turns. The reflected beam goes into a chamber with a gas, 15 cm long and 5 cm wide [@bragg1913a]. X-rays make ions in the gas, so that a current can flow. The stronger the beam, the larger the current. @fig:brg-crystal-meter has the parts with their names.

::: figure fig:brg-crystal-meter {fig=s14-03-first-crystal-meter width=1}
The instrument from above. When the crystal turns by an angle, the chamber must turn by twice that angle. Why?
:::

Now they turned the table step by step and read the current. @fig:brg-salt-against-angle shows what the current does for rock salt.

::: figure fig:brg-salt-against-angle {fig=s14-03-salt-against-angle width=1}
Rock salt with rays of 110 pm. We computed the angles; the heights are only drawn. A real curve has some reflection of a second wavelength between the peaks, because a tube gives more than one.
:::

For most angles there is nothing. Then the current jumps, at 11.2°, at 23.0° and at 35.8°. The first is the angle where the second layer is late by one wave. At the second angle it is late by two, and at the third by three.

::: check chk:brg-half-way
At 11.2° the second layer is late by one wave. At some angle between 11.2° and 23.0° it is late by one and a half waves. What does the counter show there, and why?
:::

## One step further: from an angle to a distance {#sec:brg-from-an-angle-to-a-distance}

@fig:brg-angle-table puts the three angles in a table. For each one we take the sine and look at the number.

::: figure fig:brg-angle-table {fig=s14-03-angle-table width=1}
Three angles, three sines. Compare the second and the third sine with the first.
:::

The angles do not grow in equal steps, but the sines do: 0.194, 0.391, 0.585. They stand as 1 to 2 to 3. That was the sign for Bragg that he had the right picture. It has a simple reason. In @fig:brg-the-longer-way, each marked piece is the side opposite the angle $\theta$ in a right triangle. (This Greek letter has the name theta.) The long side of that triangle is the distance $d$ of the layers. So each piece is $d \sin\theta$ long, and there are two of them.

::: law law:brg-bragg (The rule of Bragg) {evidence=xp:brg-one-distance lean="none: an empirical law"}
A stack of layers at the distance $d$ reflects waves of the wavelength $\lambda$ only at the angles $\theta$ for which
$$ n\lambda = 2d\sin\theta, \qquad n = 1, 2, 3, \dots $$ {#eq:brg-bragg}
The angle is measured from the layer. The number $n$ tells by how many whole waves each layer is late.
:::

How do we know that it holds? Take real measurements.

::: experiment xp:brg-one-distance (Three angles, one distance)
In 1953 a laboratory measured salt with rays from copper, and it used the rule with $n = 1$ for each peak. The first three peaks of the cube face gave 282.1 pm, 141.0 pm and 94.0 pm [@swanson1953]. Now multiply by 1, by 2 and by 3. You get 282.1, 282.0 and 282.0. Three peaks at three angles give one and the same distance. For $\ce{KCl}$ they give 314.6, 314.6 and 314.7 [@swanson1953a].
:::

The rule has a limit. When a crystal has only a few layers, its peaks get broad, because no layer far below is there to put the others out.

::: example ex:brg-first-angle (The angles of rock salt)
Rays with $\lambda = \qty{110}{pm}$ fall on a cube face of rock salt. The layers are $d = \qty{282}{pm}$ apart. At which angles does the salt reflect?

For the first reflection $n = 1$:
$$ \sin\theta = \frac{110}{2 \times 282} = \qty{0.195}{}. $$
That is an angle of 11.2°. For $n = 2$ the sine is 0.390, and the angle is 23.0°. For $n = 3$ the sine is 0.585, and the angle is 35.8°.
:::

::: example ex:brg-backwards (Backwards)
The same rays fall on a clear crystal with no label. The first reflection stands at 10.1°. How far apart are its layers?
$$ d = \frac{\lambda}{2\sin\theta} = \frac{110}{2 \times \qty{0.1754}{}} = 314\ \mathrm{pm}. $$
Rock salt has 282 pm, so this is not rock salt. A table of measured crystals has 315 pm for $\ce{KCl}$ [@swanson1953a]. The angle has only three digits, and that explains the last 1 pm.
:::

The second example is the work of Bragg in small. An angle goes in, and a distance comes out. The distance is smaller than a thousandth of a wave of light.

@fig:brg-three-views shows the way in three views: what you see, what the particles do, and what the symbols say.

::: figure fig:brg-three-views {fig=s14-03-three-views-crystal-and-spots width=1}
A cube of salt in three views.
:::

::: check chk:brg-find-the-distance
@fig:brg-check-find-the-distance shows the curve of a crystal with rays of 110 pm. Read the angle of the first peak. How far apart are the layers?
:::

::: figure fig:brg-check-find-the-distance {fig=s14-03-check-find-the-distance width=1}
For @chk:brg-find-the-distance. Sines: 0.17 for 10°, 0.26 for 15°, 0.34 for 20°.
:::
