---
title: Light from a crystal
---

For a hundred years a lamp was a hot thing. A flame is hot, and so is the wire in an old bulb. If you want more light from a wire, you make it hotter, until it melts. The lamp of the opening does something else. It makes light without a glow, from a crystal as small as a grain of salt.

::: remark rem:led-from-zero-light (From zero: light in portions)
Light is a wave, and the length of the wave is its colour. Blue light is near 450 nm, green near 530 nm, yellow near 580 nm and red near 650 nm.

Light comes in portions called photons, and the shorter the wave, the more energy one photon has.
:::

@fig:led-three-kinds-of-lamp shows the three kinds of lamp that you may still find at home. In the bulb a thin wire is heated until it glows. In a tube, straight or folded, a gas with a little mercury makes light that the eye cannot see, and a white powder on the glass turns it into light that it can see. In the third kind a crystal shines. It is called a light-emitting diode, LED for short.

::: figure fig:led-three-kinds-of-lamp {fig=e1-11-three-kinds-of-lamp width=1}
Three ways to make light from a current. The drawings show the part that shines; the crystal is drawn much too large.
:::

## An electron falls down a step {#sec:led-step}

In a metal the electrons can move freely. In glass they cannot move at all. The crystal of an LED lies between the two. Its electrons may be on a lower floor or on an upper floor, and between the floors there is nothing on which they could stand. This empty height is the *step* (@fig:led-step-in-a-crystal).

::: figure fig:led-step-in-a-crystal {fig=e1-11-step-in-a-crystal width=1}
The two floors of a crystal. The current brings electrons to the upper floor on one side and takes them away from the lower floor on the other. Where both meet, an electron falls down, and one photon comes out.
:::

The current lifts electrons to the upper floor and leaves empty places on the lower one. In the middle they meet. An electron falls into an empty place, and the energy of the fall leaves the crystal as one photon. One electron, one step, one photon.

So the height of the step decides the colour. A high step gives a photon with much energy, and that is blue light. A low step gives red. If the step is lower still, the light is infrared, and no eye sees it. The lamp in a remote control works like this.

We measure the step in electronvolts, eV. One electronvolt is the energy that an electron gets from a battery of one volt. Then one number does all the work. Divide 1240 by the energy in eV, and you get the wavelength in nm. Divide 1240 by the wavelength, and you are back at the energy.

::: example ex:led-step (From a wave to a step)
How much energy has one photon of blue light with a wavelength of 450 nm? And one of greenish yellow light with 560 nm, the middle of what the powder in @sec:led-powder gives?
$$ \frac{1240}{450} = \qty{2.76}{} \qquad\text{and}\qquad \frac{1240}{560} = \qty{2.21}{}. $$
The blue photon has 2.76 eV and the yellow one 2.21 eV. So a blue LED needs a step of about 2.8 eV. It cannot shine on a battery cell of 1.5 volts, because such a cell gives each electron only 1.5 eV.

Now the other way. A crystal has a step of 1.9 eV. What is its colour?
$$ \frac{1240}{\qty{1.9}{}} = 653 $$
The wave is 653 nm long, and the light is red.
:::

Try it with other heights in @fig:led-height-to-colour.

::: figure fig:led-height-to-colour {fig=e1-11-height-to-colour width=1 interactive=step-to-colour}
Four steps and the light that comes from them. The wavelength is 1240 divided by the height in eV.
:::

Who chooses the height? The chemist does, with the atoms of the crystal. Gallium and nitrogen make a crystal with a step of 3.4 eV, and its light is ultraviolet. If some of the gallium atoms are replaced by indium, the step gets lower, and the light comes down into the blue [@nobelphysics2014background].

## Thirty years for one colour {#sec:led-blue}

Red LEDs are old. They came at the end of the 1950s, and green ones followed. It was known early what was missing: without blue there is no white. But blue needs a high step, and the crystal that has it would not grow well enough. Many laboratories tried without success.

@fig:led-why-blue-was-hard tells the story. In 1986 Isamu Akasaki and Hiroshi Amano grew a good crystal of gallium nitride, on a thin layer of another crystal. Shuji Nakamura found a way of his own. In 1992 bright blue light was there, and in 2014 the three of them received the Nobel Prize in Physics [@nobelphysics2014]. The colour that was missing is now in most white lamps and in most screens.

::: figure fig:led-why-blue-was-hard {fig=e1-11-why-blue-was-hard width=1}
From red to blue took more than thirty years [@nobelphysics2014].
:::

## Where the energy goes {#sec:led-energy}

A glowing wire gives all kinds of waves at once, and most of them are too long for the eye. You feel them as warmth. Of 100 parts of energy that go into a bulb, only about 4 come out as light. The best white LEDs of 2014 gave back more than 50 [@nobelphysics2014background]. @fig:led-energy-of-a-lamp compares them. (You may read 10 parts for the bulb in other places [@doelighting2021]. It depends on what one still counts as light.)

::: figure fig:led-energy-of-a-lamp {fig=e1-11-energy-of-a-lamp width=1}
Of 100 parts of energy, how many become light [@nobelphysics2014background]? The LED is one of the best of 2014, made in a laboratory. A lamp from the shop lies lower.
:::

An LED gets warm too, because the part that does not become light becomes warmth. It is little, but it all sits in a tiny crystal. So the crystal lies on metal, which carries the warmth away.

Is it safe to look into it? The bright point of an LED is small, and one looks longer than one should. Nobody looks from near into a bare LED or into the light of a phone. Look at what the lamp shines on.

## The old lamp with mercury {#sec:led-broken-lamp}

Many homes still have a fluorescent tube or a folded one, which was sold as an energy saving lamp. It has up to about 5 mg of mercury in it. An old fever thermometer had about a hundred times as much [@poisoncontrolcfl2026]. As long as the glass is whole, no mercury comes out. An LED lamp has none.

::: pitfall pit:led-broken-tube (When a tube or an energy saving lamp breaks)
A little mercury goes into the air of the room at once. So the poison centre gives this order [@poisoncontrolcfl2026]: everybody leaves the room, the windows are opened, and a heating or cooling that blows air is switched off. After 15 minutes an adult picks up the pieces with stiff paper, sticky tape and damp paper towels. No broom, and no vacuum cleaner at first. Everything goes into a jar or a bag that closes tightly, and out of the house. Then the hands are washed. The waste office of your town knows where the bag goes. The centre says that the danger from one broken lamp is small. @fig:led-broken-lamp has the order in pictures.
:::

::: figure fig:led-broken-lamp {fig=e1-11-broken-lamp width=1}
The order after an old tube has broken, as the poison centre gives it [@poisoncontrolcfl2026]: first out, then air, then wait, then pick up.
:::

::: check chk:light-from-a-crystal
1. A crystal has a step of 2.3 eV. How long is the wave of its light, and which colour is it?
2. Why does a crystal with a step of 1.2 eV look dark, although it is shining?
3. Bulb and LED give the same light. Which one can you touch after an hour, and where did the energy of the other one go?
4. An old energy saving lamp falls on the floor and breaks. What comes first: the vacuum cleaner, the window or the dustpan?
:::
