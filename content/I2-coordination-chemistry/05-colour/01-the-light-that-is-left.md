---
title: The Light That Is Left
---

Colour begins with a lamp. That sounds too simple to be said. But a ripe tomato in a dark room is not red, and in the light of a lamp that sends no red it is nearly black. So let us look at the light first and at the stones later.

## What goes in and what comes out {#sec:hue-in-and-out}

::: figure fig:hue-three-views {fig=i2-05-white-light-and-a-glass width=1}
White light goes through a coloured solution, in three views. One part of the light does not come out. It ends at a complex whose gap fits the energy of the packet.
:::

White light is a mixture. A glass prism or a wet lawn in the sun can spread it out, and then you see a rainbow. The colours that we call by names are parts of it, from violet at 400 nm to deep red at 700 nm. (@fig:fla-ruler-of-colours has a ruler for them.) Before it and behind it there is more light, but our eyes do not take it.

Now put something in the way. A packet of light can go through, or it can end there. If it ends, its energy goes into the thing that took it. In a complex an electron goes from the lower shelf to the upper one. Then the packet is gone. A moment later the electron comes down again, and in most complexes the energy has become heat: the ligands shake a little more. No light of another colour comes out at the side. A few things do send out light of their own. Ruby is one of them, and @sec:hue-windows comes back to it.

So a coloured solution makes no colour. It only takes some light away. What you call its colour is the rest.

This is a dull sentence with large consequences. It says that you will see everything *except* what the complex is doing.

## A bite out of the rainbow {#sec:hue-bite}

::: figure fig:hue-bite {fig=i2-05-bite-out-of-the-rainbow width=1}
The answer to the prediction. Above, the light of the lamp. In the middle, how much is taken at each wavelength: a band with its top at 500 nm. Below, the light that is left. The square shows the computed colour of this rest for a human eye.
:::

We draw the light that is taken as a hill over the wavelength. Such a hill is called a band. Its upright axis is the absorbance. Look at the lowest strip: the hill has bitten a dark piece out of the rainbow. Violet and some blue are left on one side of it. Yellow, orange and red are left on the other.

What does an eye make of violet, yellow, orange and red together? It makes one colour, a pink that leans to red. There is no green in it, and no blue-green. If you chose "blue-green", you gave the solution the colour of the light that it *takes*. This is the most common mistake of all with colours, and the lab in @lab:hue-water-before-screen lets you catch it with your own eyes.

How do we know which colour the eye will see? There is a table for it. People were asked, one after another, to mix three lamps until the mixture looked the same as a given light. From such answers a standard table for the mean human eye was made in 1931, and a handy formula for this table was published in 2013 [@wyman2013]. All the coloured squares in this chapter are computed with it: take the lamp, take away the band, add up what is left as the eye would do it. We have measured none of these colours with an instrument. Your screen or your printer changes them a little, too. Trust "pink" and do not trust the exact pink.

::: figure fig:hue-move {fig=i2-05-move-the-bite width=1 interactive=move-the-bite}
One band, 80 nm wide, moved through the rainbow from violet to red. Each column has the light that is left and two squares, for a thin and for a thick layer. On the screen you can move the band yourself.
:::

Walk through @fig:hue-move from left to right. A bite in the violet leaves yellow. A bite in the green leaves purple. A bite in the orange leaves blue, and one in the red leaves blue-green. When the band stands at 690 nm, most of it lies where the eye hardly sees, and the rest is nearly white.

::: definition def:hue-complementary-colour (Complementary colour) {lean="none: a word for what an eye sees"}
Take a narrow part out of white light. The colour of the rest is the **complementary colour** of the part that was taken out. The two together give white again. Blue and yellow are such a pair, and so are green and purple.
:::

::: figure fig:hue-wheel {fig=i2-05-wheel-of-colours width=1}
A wheel for a first guess. Colours that lie opposite each other are complementary. The list on the right shows three pairs with their computed colours.
:::

The wheel is handy, and you should have it in your head. Use it as a first guess, for *one* band that is not too broad. It fails when there are two bands, and this happens all the time.

## Green needs two bites {#sec:hue-green}

Here is a little puzzle for the moving figure. Try to find a place for the band that gives a good green.

You will not find one. We let a program try 5382 positions of the three sliders, for the place, the width and the thickness, and not one of them gave a green. The eye wants green light without red and without blue. Red lies at one end of the rainbow and blue at the other. One bite can take one end. To take both ends you need two.

::: figure fig:hue-green {fig=i2-05-green-needs-two-bites width=1}
Take blue, and yellow is left. Take red, and blue-green is left. Take both, and the middle is left: green.
:::

So when you see a green solution or a green stone, you know something about its spectrum at once: light is missing at both ends. Leaves do it like this. So does emerald. Keep this in mind. A solution that has only one hump in the middle of the rainbow is never green.

## No way back {#sec:hue-no-way-back}

You can compute the colour from the spectrum. Can you compute the spectrum from the colour? The question matters, because a chemist often has only the colour. He sees something yellow and would like to know what it takes away.

::: law law:hue-one-way (A spectrum gives one colour, a colour does not give a spectrum) {lean="none: a statement about eyes and lamps, seen with an example"}
For a given lamp, each spectrum of the light that is left gives one colour for the eye. The other way round, one colour can come from many different spectra.
:::

The reason is in how the eye works. The standard eye reports only three numbers for a light, one for each kind of receiver. A spectrum has as many numbers as you care to measure, let us say one for each nanometre, and that is 300. You cannot get 300 numbers back from three.

And you have seen the example a thousand times. The yellow on the screen of a phone holds no yellow light worth speaking of. It is a red light and a green light side by side, too small to be seen apart (@fig:hue-screen). The yellow of a solution that takes blue is made of green, yellow, orange and red light all together. Your eye says "yellow" both times, and it has no way to know better.

So a colour is a poor witness, as we said in Chapter 1 for other reasons. It can speak *against* something: a pink solution has not lost only its red light. But it cannot name the band. For this you need the spectrum.

::: figure fig:hue-check-colour {fig=i2-05-check-what-colour width=1}
For @chk:hue-what-colour. Three spectra. The hills show what is taken away.
:::

::: check chk:hue-what-colour
@fig:hue-check-colour shows what three solutions take away from white light.

1. Which colours do you expect for A, B and C?
2. For which of the three is the wheel of colours of no use?
3. A fourth solution is yellow. Does it have the spectrum of A? Give a reason.
4. Somebody dims the lamp to one half. Do the hills change?
:::
