---
title: Blue becomes white
---

Now you know the crystal in a lamp, and it is blue. No crystal has a white step, because white is not one height. So where does the white come from? From the yellow that you saw in the opening.

## The yellow powder {#sec:led-powder}

@fig:led-lamp-cut-open shows one of the yellow sticks. Many small chips sit on it in a row, and each of them makes blue light. A yellow layer lies over them. It is a powder of a crystal in a clear glue, and it does two things. Most of the blue light hits a grain and is taken in. The rest slips through between the grains and stays blue.

::: figure fig:led-lamp-cut-open {fig=e1-11-lamp-cut-open width=1}
Above: one stick of a lamp with about a twentieth of its usual current, so that you see the single chips under the yellow layer. Below: a drawing of the layers. Nobody has to cut a lamp open for this.
:::

What does a grain do with the blue light? The usual powder is a crystal of yttrium, aluminium and oxygen, $\ce{Y3Al5O12}$ [@hong2022]. Pure, it does nothing at all. But in the factory a few of the yttrium places are given to another atom, cerium. These guests do the work (@fig:led-phosphor-grain). A guest takes in a blue photon, and one of its electrons goes up. The electron loses a little of its height, and this part becomes warmth. Then it falls the rest of the way, and a yellow photon comes out.

::: figure fig:led-phosphor-grain {fig=e1-11-phosphor-grain width=1}
A guest in the crystal of the yellow powder. It takes one blue photon and gives one yellow photon. The rest of the energy makes the crystal a little warmer.
:::

::: definition def:led-phosphor (Phosphor) {lean="none: a definition, with nothing to prove"}
A **phosphor** is a solid that takes in light of one colour and gives out light of another colour, without getting hot enough to glow.
:::

The name comes from the Greek for "bringer of light". It has nothing to do with the element phosphorus, and there is none in the yellow powder.

Look at what the powder can do and what it cannot. It takes one photon and gives one photon. The new one can have less energy than the old one, but where should it get more from? So it can turn blue into yellow, and it cannot turn yellow into blue.

::: law law:led-longer-only (Only longer) {evidence=lab:led-three-lights lean="none: a fact of experience for lamps in which one photon goes in and one comes out"}
A phosphor of a lamp that takes one photon and gives one photon back gives out light with a longer wave than the light that it takes in.
:::

There are materials that collect two photons and give one back with more energy. They need strong light, and no lamp in your home has them. For your lamp the law holds.

What does it cost? You can compute that without knowing anything about the powder.

::: example ex:led-lost (What is lost on the way to yellow)
A blue photon of 450 nm goes in, and a yellow one of 560 nm comes out. The first has 2.76 eV and the second 2.21 eV (@ex:led-step). The share of the energy that is left is the second divided by the first, and that is the same as
$$ \frac{450}{560} = \qty{0.804}{}. $$
So 80.4 percent of the energy goes on as light, and 19.6 percent becomes warmth. This is so if *every* photon does its work. No better powder can change it. Only two other colours could.
:::

## Two colours that look white {#sec:led-two-make-white}

So blue light and yellow light leave the lamp together. @fig:led-white-from-two shows how much there is of each wavelength: a narrow blue peak and a broad hill that goes from green over yellow to red. Your eye adds them all up, and you say "white".

::: figure fig:led-white-from-two {fig=e1-11-white-from-two width=1}
The light of a white LED: what is left of the blue, and what the powder gives. The two curves are computed from the places and widths in one paper [@hong2022].
:::

::: misconception mis:led-white-is-one-colour (White light is one colour)
You can pick white from a box of paints, so it seems to be a colour like red or blue. In light it is not. There is no wavelength for white. White is what your eye reports when light of several wavelengths comes in together, in the right shares. Many learners do not accept this even after lessons on it [@haagen2019]. You need not believe us. A piece of film with fine lines takes the white of your lamp apart in @lab:led-three-lights.
:::

Then are all white lights the same? For the eye they nearly are. Compare the three in @fig:led-three-lights-three-spectra. Daylight has all colours in about equal shares. A candle has all colours too, but little blue and much red. The LED has a peak, then a valley, then a hill.

::: figure fig:led-three-lights-three-spectra {fig=e1-11-three-lights-three-spectra width=1}
Three lights that you may call white. Daylight and candle are computed as if they came from glowing bodies of 5800 and 1900 kelvin. Real daylight has some gaps, which come from the air and the sun. The LED is the one of @fig:led-white-from-two.
:::

You can see the difference on a coat. A dark blue coat and a black one look alike in the light of a candle, because the candle has hardly any blue that the coat could send back. Colours need their light. A red apple under a lamp with no red in it is a dark apple.

## Warm and cool {#sec:led-warm-cool}

On a shelf in the shop lie two lamps with the same brightness. On one stands *warm white*, on the other *cool white*. The blue chip in both is the same. The difference is the powder: more of it, or one that gives more red, and the light turns golden (@fig:led-warm-white-cool-white).

::: figure fig:led-warm-white-cool-white {fig=e1-11-warm-white-cool-white width=1}
The same blue chip with much powder and with little. The curves are drawn by us to show the idea, and they are not measured.
:::

The number for this is in kelvins, K. It says how hot a glowing body would have to be to give light of that tint. About 2700 K is warm, 6500 K is cool. So the *lower* number is the warmer light. This is upside down, and one gets used to it.

## What the box tells you {#sec:led-box}

Back to the shelf in the shop. The side of the box has a small table, like the one in @fig:led-box-of-a-lamp.

::: figure fig:led-box-of-a-lamp {fig=e1-11-box-of-a-lamp width=1}
The box of a lamp that we made up. Four numbers matter: how bright, how much current it needs, which tint, how long.
:::

Read it in this order.

- *Lumen*, lm, says how bright the lamp is. If you replace an old bulb, compare lumens and not watts. An old bulb of 75 W gave about 1100 lm.
- *Watt*, W, says how much energy it takes in each second. For the same 1100 lm an LED lamp needs about 9 W [@doelighting2021].
- *Kelvin*, K, is the tint.
- *Hours*, h, is the time that the maker expects. With three hours a day, 15,000 hours are nearly 14 years. It is a mean, and no promise for your lamp.

::: example ex:led-bill (Two lamps for a year)
A lamp is on for three hours each day. How much energy does it need in a year, if it is a bulb of 75 W, and if it is an LED of 9 W?

A year has $3 \times 365 = 1095$ such hours. In kilowatt hours the two need
$$ \frac{75 \times 1095}{1000} = \qty{82.1}{} \qquad\text{and}\qquad \frac{9 \times 1095}{1000} = \qty{9.9}{}. $$
The difference is 72 kWh. (A kilowatt hour is 3.6 MJ.) Multiply it by the price on your own bill, and you know what one bulb costs you. @fig:led-bill-of-a-year has two more lamps beside these.
:::

::: figure fig:led-bill-of-a-year {fig=e1-11-bill-of-a-year width=1}
Four lamps with the same light, 1100 lumens, for three hours each day. The first three are computed from the numbers of an energy office [@doelighting2021]. The last one is what the best diodes of 2014 would need [@nobelphysics2014].
:::

You can carry this out of the shop. Where a lamp is on for many hours, the numbers on the box count for much. In a cupboard where it is on for a minute a week, they hardly count at all.

::: check chk:blue-becomes-white
1. A lamp is off, and its sticks are yellow. Why does that not mean that it gives yellow light?
2. Can a red LED with a powder on it make white light? Give a reason.
3. A powder turns blue light of 450 nm into red light of 630 nm. How large is the share that becomes warmth?
4. Two boxes: 800 lm, 8 W, 2700 K and 800 lm, 11 W, 6500 K. Which lamp is brighter, which one needs less, and which one is the golden one?
:::
