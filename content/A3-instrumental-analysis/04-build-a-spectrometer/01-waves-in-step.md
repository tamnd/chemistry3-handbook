---
title: Waves in Step
---

## What the film does {#sec:grt-what-the-film-does}

Look at the film under a strong microscope. You find what @fig:grt-film shows: straight lines, one beside the other, 500 in each millimetre. We draw it as if light went only between two lines, so the film is a row of slits. The real film is clear everywhere, and its ridges only hold the light back a little. This changes how bright each colour is, but not where it goes. In both cases, from the middle of one slit to the middle of the next one there are 2,000 nm.

::: figure fig:grt-film {fig=a3-04-film-under-a-lens width=0.9}
A piece of the film, a bacterium and a part of a hair, all to one scale. The bacterium is as long as the distance between two slits. The sizes of the hair and of the bacterium are typical values [@bionumbershair2026; @bionumbersecoli2026].
:::

That is small. A hair of 70 µm covers 35 slits. But it is not small for light. Blue light has a wavelength of about 450 nm, and so there is room for four and a half of its waves between one slit and the next. Red light of 650 nm has room for three. This is why the film can tell blue from red: it is a ruler whose marks are only a few waves apart.

::: definition def:grt-grating (Diffraction grating) {lean="none: a definition of a thing, with nothing to prove"}
A **diffraction grating** is a row of many equal slits or lines at equal distances. The distance $d$ from one slit to the next is called the *spacing*.
:::

A grating can let light through, as the film does. It can also be a mirror with fine lines, as in most machines. The rule is the same for both.

## One wave behind another {#sec:grt-two-slits}

Why does each colour go its own way? Take only two slits, and light of one colour that falls straight on them. Behind the slits the light spreads out. Ask for one direction, at the angle $\theta$ from the straight way.

::: figure fig:grt-two-slits {fig=a3-04-two-slits-in-step width=0.9}
Two slits and one direction. The lower wave has a longer way than the upper one. On the left the extra piece is one whole wavelength, and the waves are in step. On the right it is half a wavelength, and they cancel. The waves are drawn along the two ways.
:::

The wave from one slit has a longer way than the wave from the other one (@fig:grt-two-slits). If the extra piece is a whole wavelength, hill falls on hill, and the light is bright. If it is half a wavelength, hill falls on valley, and there is no light in this direction. That waves add in this way is the subject of Volume E3 of Physics 3.0. Here we use it.

::: derivation der:grt-two-slits (From two slits to the rule) {lean="none: a drawing with a right angle, and the fact that whole waves are in step"}
**Step 1.** Draw the two ways, both at the angle $\theta$. The place where you look is far away compared with $d$, so the two ways run side by side.

**Step 2.** From the upper slit draw a line that meets the lower way at a right angle. From this line on both ways are equally long. So the lower wave is behind by the short piece between its slit and this line.

**Step 3.** The piece is a side of a triangle with a right angle. The longest side of the triangle is $d$. The angle opposite the piece is $\theta$, because the line stands at a right angle to the way, as the row of slits stands at a right angle to the straight direction. So the piece is $d \sin\theta$.

**Step 4.** The waves are in step when the piece is a whole number of wavelengths: $0$, $\lambda$, $2\lambda$, and so on. So $d\sin\theta = m\lambda$ with $m = 0, 1, 2, \dots$
:::

And with a third slit, or a hundredth? Each slit has the same distance to its neighbour. So if the second wave is one wavelength behind the first, the third is two behind, and the hundredth is 99 behind. All of these are whole numbers. When two neighbours are in step, everybody is.

::: law law:grt-orders (The rule of the grating) {evidence=lab:grt-own-spectrometer lean="none: a law of nature for waves; its mathematics is der:grt-two-slits"}
Light of the wavelength $\lambda$ falls straight on a grating with the spacing $d$. Behind it the light is bright in the directions $\theta$ with
$$ d\,\sin\theta = m\,\lambda, \qquad m = 0, 1, 2, \dots $$ {#eq:grt-orders}
The whole number $m$ is called the *order*.
:::

Now read the three lamps of the first page again. The order 0 is the straight way. There the extra piece is zero for each colour, so all the colours stay together, and the lamp is white. The first order has blue at the smaller angle and red at the larger one. The rule holds for both sides, so there are two bands.

For the film with $d = 2000$ nm the angles of the first order are

| Colour | blue | green | yellow | red |
| --- | --: | --: | --: | --: |
| Wavelength, nm | 450 | 550 | 600 | 650 |
| $\sin\theta = \lambda/d$ | 0.225 | 0.275 | 0.300 | 0.325 |
| $\theta$ | 13.0° | 16.0° | 17.5° | 19.0° |

From blue to red there are only six degrees. That is not much, and a long box will make more of it.

## How often you see each colour {#sec:grt-how-many-orders}

The rule has a second order, too, with $m = 2$. Is it there? Yes. Whoever looks at the lamp behind its paper, with the rules of @sec:a3-light, and then looks farther to the side, finds a second band. It is wider than the first and mostly weaker.

How many are there? The sine of an angle is never more than 1. So $m\lambda$ cannot be more than $d$, and the largest order is the largest whole number in $d/\lambda$.

::: example ex:grt-four-orders (Four times blue and three times red)
How many orders has blue light of 450 nm behind a film with 500 slits in a millimetre? And red light of 650 nm? What changes with 1,000 slits in a millimetre?

*Blue.* $d/\lambda = 2000/450 = 4.4$, so there are 4 orders. Their angles are 13.0°, 26.7°, 42.5° and 64.2°.

*Red.* $2000/650 = 3.1$, so there are 3 orders, at 19.0°, 40.5° and 77.2°.

*With 1,000 slits in a millimetre* the spacing is 1,000 nm. Blue has $1000/450 = 2.2$, so 2 orders. Red has $1000/650 = 1.5$, so one.

*Is it sensible?* Look at the angles. The second order of blue at 26.7° still lies beyond the first order of red at 19.0°. But the fourth order of blue at 64.2° comes before the third order of red at 77.2°. With violet light of 400 nm this happens one order earlier: its third order at 36.9° comes before the second order of red at 40.5°. From the second order on, the fans lie on each other (@fig:grt-orders). This will be a trouble later.
:::

::: figure fig:grt-orders {fig=a3-04-orders-of-blue-and-red width=1}
The fans of blue light of 450 nm and red light of 650 nm behind a film with 500 slits in a millimetre. The number at each ray is its order. The directions are computed; the other side of the film looks the same.
:::

::: check chk:grt-orders
A film has 600 slits in a millimetre. Green light of 550 nm falls straight on it. Three of the four rays in @fig:grt-check-orders belong to this light. Which one is drawn by mistake?
:::

::: figure fig:grt-check-orders {fig=a3-04-check-count-the-orders width=0.9}
For @chk:grt-orders.
:::

## Why not two slits, but ten thousand {#sec:grt-many-slits}

Two slits already sort the light. Why does the film have so many of them?

Two waves cancel fully only in one direction. A little to the side of it they are nearly out of step, and something is left. So two slits give broad and soft stripes. Blue and green would lie on each other.

Now take fifty slits, and go a little to the side of the bright direction. Neighbours are still nearly in step. But the mistakes add up along the row. If each wave is a fiftieth of a wavelength too late, then slit 26 is half a wavelength behind slit 1, and these two cancel. Slit 27 cancels slit 2, and so on, until nothing is left. A tiny step to the side is enough for darkness.

::: figure fig:grt-one-angle {fig=a3-04-one-colour-one-angle width=1}
Brightness against the direction, for light of 550 nm and slits 2,000 nm apart. With 2 slits the stripes are broad. With 5 they are narrower, and with 50 they are lines. Each curve is drawn with its highest point at 1. Computed for slits that are much narrower than the wavelength.
:::

::: figure fig:grt-dozen {fig=a3-04-slits-by-the-dozen interactive=slits-by-the-dozen width=1}
Add slits and watch the line. In print you see 2, 4, 10 and 30 slits near the first order of green light. In the web edition you choose the number, and a second colour beside the first.
:::

So the direction stays, and the line gets narrow (@fig:grt-dozen). This gives the smallest difference of two wavelengths that a grating can still show as two lines.

::: law law:grt-slits-in-light (The slits in the light decide) {lean="none: a rule for work, which says that two lines are parted when one stands on the first dark direction of the other; its sum is exr:grt-derive-smallest"}
Let $N$ slits of a grating stand in the light. In the order $m$ two colours can be told apart if their wavelengths differ by at least about
$$ \Delta\lambda = \frac{\lambda}{m\,N} . $$ {#eq:grt-smallest}
:::

Look at what stands in this rule, and at what is missing. The spacing $d$ is not in it. What counts is how many slits get light, and not how close they are.

::: example ex:grt-ten-thousand (A twentieth of a nanometre)
A piece of film is 20 mm wide, with 500 slits in a millimetre, and all of it stands in the light. What is the smallest difference near 546 nm in the first order?

$N = 20 \times 500 = 10{,}000$ slits. So $\Delta\lambda = 546/10{,}000 = 0.055$ nm.

*Is it sensible?* This is a fine value. Good machines let through 0.2 to 3 nm [@harveyac21spec]. But nobody sees 0.055 nm with a shoe box. First, your eye is not 20 mm wide. A pupil of 3 mm uses only 1,500 slits, and this gives 0.36 nm. Second, there is a gap at the other end of the box. We will find in @sec:grt-slit-makes-line that the gap spoils the line long before the film does: it leaves 3 nm.
:::

Here is a first part of the answer to the question of the chapter. The cheap film could do some fifty times better than the box in which it sits. It is not the film that you would have to replace first.

::: check chk:grt-half-the-film
You cover half of the film with dark tape, so that only half of the slits get light. What happens to the direction of green light? What happens to the smallest difference, and to the brightness?
:::
