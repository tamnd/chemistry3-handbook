---
title: From a Ruler to Nanometres
---

## The box is a triangle {#sec:grt-the-box}

Here is the box again, seen from above (@fig:grt-box). On the left is the gap between the two cards, and beside it the strip of paper with the millimetres. On the right is the film, and behind it the camera of your phone.

::: figure fig:grt-box {fig=a3-04-box-from-above width=1}
The box from above, without its lid. The light comes from a lamp behind white paper, half a metre from the slit. The camera looks through the film and sees each colour at its own place on the scale. Lengths are to scale, but the slit is drawn too wide. Never the sun, never a laser and never a reflection of them. Not with your eye, not with the film and not with the camera.
:::

White light comes through the gap and meets the film. The film bends each colour by its own angle, and so it enters the camera from the side. The camera does what your eye would do: it looks back along the ray, in a straight line, and sees the colour on the wall of the box, beside the gap. There is no colour on the paper itself. If you lift the lid and look at the strip, it is white.

So each colour has a place $x$ on the scale. The place, the gap and the film make a triangle with a right angle. One short side is $x$, the other one is the length $L$ of the box, and the longest side is $\sqrt{x^2 + L^2}$. The sine of the angle is the side opposite to it divided by the longest side:

$$ \sin\theta = \frac{x}{\sqrt{x^2 + L^2}} . $$

Put this into the rule of the grating with $m = 1$, and the angle is gone:

$$ \lambda = d\,\frac{x}{\sqrt{x^2 + L^2}} . $$ {#eq:grt-scale}

That is the whole scale of your instrument. On its right side stand three lengths: the spacing of the film, which stands on its packet; the length of the box, which you measure once; and the place, which you read.

| Wavelength, nm | 400 | 450 | 500 | 550 | 600 | 650 | 700 |
| --- | --: | --: | --: | --: | --: | --: | --: |
| Place $x$, mm | 61.2 | 69.3 | 77.5 | 85.8 | 94.3 | 103.1 | 112.1 |
| 1 mm is, nm | 6.3 | 6.2 | 6.1 | 5.9 | 5.8 | 5.6 | 5.5 |

The table is for $L = 300$ mm and 500 slits in a millimetre. The whole spectrum that you can see fits on 51 mm of paper, about the width of three fingers.

## How many nanometres is a millimetre? {#sec:grt-nm-per-mm}

Look at the last line of the table. It says how good the scale is. If you read the place wrongly by one millimetre, the wavelength is wrong by about 6 nm.

The number is nearly the same for all colours, so the scale is nearly a straight line (@fig:grt-ruler). Nearly: a millimetre in the red is worth a little less than in the blue. Many people draw a straight line through two known colours, and in the middle this is good enough. At the ends it is not.

::: figure fig:grt-ruler {fig=a3-04-ruler-and-colours width=1}
The wavelength against the place on the scale, for three boxes. The broken line is straight, and it shows how little the curve for 300 mm bends. Computed from @eq:grt-scale.
:::

Two things make the scale finer. You can build a longer box. With $L = 600$ mm each place moves twice as far from the gap, and a millimetre is worth 3 nm. Or you can take a film with more slits in a millimetre. With 1,000 instead of 500 the angles are larger, and a millimetre is worth about 2 nm in a box of 300 mm. But then the red of 650 nm stands at 257 mm, and a box for shoes is not that wide.

::: figure fig:grt-builder {fig=a3-04-box-builder interactive=box-builder width=1}
Build your own box. In print you see three boxes and where the colours stand in them. In the web edition you choose the length and the film, and you see if the colours still fit on a scale of 130 mm.
:::

::: check chk:grt-longer-box
You find a box that is 450 mm long and use the same film. Where does the light of 600 nm stand? Use the table and no new sine.
:::

## Three errors and one number {#sec:grt-own-error}

You read a bright line at 85.1 mm, and the rule says 546 nm. How sure are you? A wavelength without its uncertainty is half a result, so we go through @eq:grt-scale and ask each of the three lengths how well we know it.

::: example ex:grt-own-error (Plus or minus seven)
You read $x$ to 0.5 mm. The length $L = 300$ mm is known to 2 mm, because the film is not flat and the cardboard bends. The spacing of the film is 2,000 nm, and we take it to be right within 1 percent; the packet does not say. What is the uncertainty at 546 nm?

*The place.* One millimetre is worth 5.9 nm. So 0.5 mm make 3.0 nm.

*The length.* Compute the wavelength once with 300 and once with 302 mm. It changes by 3.4 nm.

*The film.* The wavelength is proportional to $d$. One percent of 546 nm is 5.5 nm.

*Together.* The three have nothing to do with one another, so their squares add:
$$ \sqrt{\qty{3.0}{}^2 + \qty{3.4}{}^2 + \qty{5.5}{}^2} = \qty{7.1}{} \text{ nm}. $$
So the result is 546 nm ± 7 nm.

*Is it sensible?* Green light of 539 nm and of 553 nm look much the same to you. So the box is about as good as your feeling for colour, and the number says honestly what you have. Which part would you repair first?
:::

The answer to the last question stands in @fig:grt-errors. The film makes the largest error, and the error grows toward the red. It would be a waste of time to read the ruler more finely. If you read the place ten times better, the 7.1 nm would become 6.4.

::: figure fig:grt-errors {fig=a3-04-three-errors-one-scale width=1}
What the three errors do at each wavelength, and all three together. The film is the largest part for each colour. Computed for a box of 300 mm.
:::

This is a rule for all instruments, and it was in your last two chapters as well. The errors add as squares, so the largest one decides. Work on the largest one. Everything else is polish.

## One line that you know {#sec:grt-known-line}

How can you measure the spacing of the film better than the packet gives it? You need no microscope. You need one light whose wavelength somebody else has measured well.

Atoms send out such light. A lamp with sodium gas of low pressure is yellow, with two lines so near to each other that the box shows one, at 589.3 nm [@sansonetti2005]. A few old street lamps are of this kind. You may look at one from inside the room, through a closed window. If you have none, go on without it. Nobody needs it for the lab, and nobody buys or opens a lamp for it.

::: example ex:grt-known-line (The film tells its own spacing)
In a box of 300 mm the yellow line of sodium should stand at 92.5 mm. You read 93.5 mm. What is the spacing of the film?

Turn @eq:grt-scale around:
$$ d = \lambda\,\frac{\sqrt{x^2 + L^2}}{x} = \qty{589.3}{} \times \frac{\sqrt{\qty{93.5}{}^2 + 300^2}}{\qty{93.5}{}} = 1980 \text{ nm}. $$
So there are 505 slits in a millimetre and not 500. From now on you use 1,980 nm. The scale made from the packet was wrong by 4 nm in the blue and 7 nm in the red (@fig:grt-known).

*Is it sensible?* A difference of 1 percent is what we had allowed for. If you had found 1,800 nm, you would first look for a mistake with the ruler.
:::

::: figure fig:grt-known {fig=a3-04-one-known-line width=1}
A film with 505 slits in a millimetre, taken for one with 500. Broken: what the scale of the packet reads too much. Full: the scale after one known line. The grey band is the uncertainty that is left, from reading two places to half a millimetre each. A model.
:::

And now comes a gift. One known line repairs more than the film. Suppose that you had also measured the length wrongly, 302 instead of 300 mm. Then the spacing that you compute is a little wrong, too, and in such a way that the yellow line comes out right. Near the yellow line the two mistakes cancel. In the whole range of the box not more than 0.2 nm of them is left. What remains is the reading of two places, the one of the known line and the one of your own. Together they make about 4 nm instead of 7.

This is the reason why each laboratory keeps a lamp with known lines beside its best instrument. Do not measure every part of the instrument with great care. Let one thing that is known go through all of it, and correct the whole. You met this idea with weights and with solutions in Volume A1. Here the standard is an atom, and an atom of sodium is the same in each street.

::: check chk:grt-read-the-place
@fig:grt-check-place is a drawn photograph from a box with $L = 300$ mm and a film with 500 slits in a millimetre. Three bright lines stand on the scale. Read the three places and compute the wavelengths, each with its uncertainty.
:::

::: figure fig:grt-check-place {fig=a3-04-check-read-the-place width=1}
For @chk:grt-read-the-place. The scale is in millimetres, with its zero above the slit. The picture is a drawing made from computed places.
:::
