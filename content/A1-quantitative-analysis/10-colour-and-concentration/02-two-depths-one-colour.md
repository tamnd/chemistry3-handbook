---
title: Two Depths, One Colour
---

You have no lamp, no detector and no table of coefficients. You have your eyes. An eye is a bad instrument for "how much". It is a good one for "is there a difference?". Can you measure with an instrument that only says *equal*?

## Equal means equal {#sec:bee-equal}

Go back to the two glasses. From above you look through the whole height of the tea, down to the white paper. The strong tea has $c_1$ and the depth $l_1$, and the thin one $c_2$ and $l_2$. They look the same when they let the same light through, so when their absorbances are equal. It is the same kind of molecule, so the $\varepsilon$ is the same too, and it falls out:

$$ \varepsilon c_1 l_1 = \varepsilon c_2 l_2 \qquad \Longrightarrow \qquad \frac{c_2}{c_1} = \frac{l_1}{l_2} . $$ {#eq:bee-two-depths}

::: example ex:bee-depths (Reading the tea)
The strong tea stands 30 mm high and the thin tea 48 mm, and they look the same. What is the share of the thin one?

$c_2/c_1 = 30/48 = 0.625$. If you had made the thin tea from 100 g of the strong one, there would now be 160 g in the jug: 60 g of water were added. Check the direction: more depth for the same colour means less tea. Yes.
:::

@fig:bee-same-molecules says why. A narrow beam of light goes down through each glass. In the short way the molecules stand close together, in the long way far apart. The beam meets the same number of them.

::: figure fig:bee-same-molecules {fig=a1-10-same-molecules-in-the-way width=1}
A beam through a short glass and through a tall one. Each beam meets 24 molecules, and a photon cannot know how far apart they stood.
:::

Two things about @eq:bee-two-depths are better than they look. First, you did not need to know *any* number about tea. You do not even know which molecules make it brown, and there are many sorts. As long as you only add water, all of them get thinner by the same factor.

Second, the law speaks about light of one colour, and the light from a window has all of them. Why does it work nevertheless? Because you do not compute from a light. You compare. If $c \cdot l$ is the same in both glasses, then $\varepsilon c l$ is the same for red light, and for green, and for blue. Each colour comes through equally in both glasses, whatever its $\varepsilon$ is. So the mixture of colours is the same, and no eye and no camera can find a difference. An instrument that turned the light into a number would have to use one colour (@sec:bee-slit). An eye that says "equal" does not have to.

The other side of this coin is a warning: if the two glasses match in how dark they are but one is more red, then they do *not* have the same thing in them. The method has a warning built in.

## The machine with two tubes {#sec:bee-comparator}

In the nineteenth century people built this into an instrument of brass and glass. Jules Duboscq, a maker of optical instruments in Paris, gave his name to it. Two cups hold the two liquids. Into each cup dips a rod of clear glass with a flat end, and the light goes from a mirror through the liquid and up the rod. When you turn a knob, the cup goes up or down, and the layer of liquid under the rod gets thinner or thicker (@fig:bee-comparator). Prisms at the top bring both lights into one eye, as two halves of a circle. You turn until the line in the middle disappears.

::: figure fig:bee-comparator {fig=a1-10-comparator width=1}
A colorimeter after Duboscq, drawn as a cut. You turn the knob until the two halves of the circle are equal. The two scales give the depths, and @eq:bee-two-depths does the rest.
:::

A museum at the University of Queensland has a later one, made in the United States, with a lamp under the tubes. The liquid in it could be up to 50 mm thick, and the scale is read to 0.1 mm [@uqduboscq]. So the ruler was good to 0.2 percent. The eye was not. This is a pattern that you know from Chapter 1: the reading has more digits than the measurement.

In @fig:bee-match you are the hand on the knob.

::: figure fig:bee-match {fig=a1-10-match-the-depth interactive=match-the-depth width=1}
The left tube has a known solution, 20 mm thick. The right one has the unknown. Move it until the halves of the circle are the same. In print you see three positions: too thin, equal, too thick. In the web edition you choose one of six unknowns and move the depth. The colours are computed for the blue food colour.
:::

## What an eye can see {#sec:bee-eye}

How good is "equal"? Suppose that your eye notices when one half of the circle has 5 percent less light than the other. (This 5 percent is invented. Your own number comes from the lab in @sec:bee-lab-question.) What does this mean for the concentration?

It depends on how dark the glasses are, and the reason is the ruler of @fig:bee-ruler. Light that is 5 percent less means an absorbance that is $-\log_{10} 0.95 = 0.022$ more, at each place on the ruler. If the glass has $A = 1$, then 0.022 is 2 percent of it. If the glass has $A = 0.1$, it is 22 percent. The eye did equally well both times. But a pale colour has little absorbance, and so an equal step on it is a large part of the whole (@fig:bee-eye).

::: figure fig:bee-eye {fig=a1-10-eye-says-equal width=1}
Below: how far off the depth can be before an eye sees it, if the eye notices 5 percent less light. The curve is computed. Above: three pairs whose depths differ by 10 percent. In the pale pair nobody finds a border.
:::

So match dark colours and not pale ones, says the picture. But not black ones: the eye needs some light, and the curve does not know this. The rule from the old laboratories was the same as yours will be: choose the thickness so that the colour is easy to see, and repeat the match many times, from above and from below.

People worked like this for a long time. The history has a small puzzle in it. The museum in Queensland says that the instrument was invented in 1870. Our search gave us earlier years too, and we could not open a paper of Duboscq. So @fig:bee-in-time leaves the year open. From the 1930s and 1940s on a cell with a current took the place of the eye [@harveyac21spec]. The eye had one great virtue that the new instruments lost. It cannot say "0.4137". It can only say "equal", and nobody ever trusted it with four digits.

::: figure fig:bee-in-time {fig=a1-10-colorimeters-in-time width=1}
Five ways to read a colour, in the order in which they came. The years of the law and of the first electric instruments are from [@harveyac21spec]. The year of the colorimeter is left open, as the text says.
:::

::: check chk:bee-which-tea
@fig:bee-check-tea shows four pairs of glasses with tea, from the side. The number in each glass is its share of strong tea.

1. Which pairs look the same from above?
2. In the pair that does not match, which glass is darker from above, and what would you do to make them equal?
3. Somebody pours 50 mL of water into a glass with 100 mL of tea. The glass has straight sides. How does its colour change, seen from above?
:::

::: figure fig:bee-check-tea {fig=a1-10-check-which-tea width=1}
For the check. The glasses are equal and have straight sides.
:::
