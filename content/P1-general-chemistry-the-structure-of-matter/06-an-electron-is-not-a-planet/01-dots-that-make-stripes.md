---
title: Dots that make stripes
---

Is an electron a grain or a wave? You have good reasons to say "a grain". It has a mass and a charge, and Chapter 4 counted electrons one by one. A grain flies through one slit or through the other. Keep this in mind, and look at what the screen says.

## One electron, one dot {#sec:orb-one-dot}

::: experiment xp:orb-two-slits (One electron at a time)
In 2013 a group in Nebraska made two slits in a thin wall, each 50 nm wide, with 280 nm from one to the other [@bach2013]. They sent electrons at the wall that had been speeded up by 600 V. The source was so weak that about one electron in a second was counted. An electron needs less than a millionth of a second for the metre from the source to the screen, so there was never more than one on the way.

Three things came out.

1. Each electron makes one dot. There are no half dots and no smeared ones.
2. The first dots have no order. In two hours they grow into stripes.
3. A mask covers one of the slits, and the electrons can use only the other. Then there are no stripes.
:::

Set the first fact against the other two. One dot for one electron is what a grain does. But two streams of grains behind two slits make two heaps, and where the heaps meet they add up. They never cancel. With grains, a second open slit cannot make a place *emptier* than it was before. On this screen it does.

You know something that can do it. In @sec:lin-two-waves-meet two waves of light met, and hill on valley gave darkness. @fig:orb-one-dot-at-a-time tests this idea. Let a wave leave both slits. Compute how strong the two waves are together at each place of the screen, and compare the curve with the count of the dots.

::: figure fig:orb-one-dot-at-a-time {fig=p1-06-one-dot-at-a-time width=1 interactive=one-dot-at-a-time}
On the left the experiment from above, not to scale. On the right what the screen has after 6235 electrons, counted in narrow strips. **Simulated.** The black curve is computed from two waves. It has its hills where the second wave has an extra way of 0, 1 or 2 wavelengths.
:::

So we need both words, and each has its own job. **The wave says how often a place is hit. The electron lands as a whole, in one place.** For the crowd you can say a great deal: two of the stripes, the place of the gaps, the height of each hill. For the next electron you can say only what is likely. It is like the die of question 3, with one difference. The die has six faces with equal chances. Here a wave deals out the chances, and at some places the chance is zero.

Two easy ways out are closed. "The electrons push each other into stripes" fails, since there is only one on the way. "The electron breaks in two, and one half goes through each slit" fails, since nobody has found half a dot. Which slit did it use, then? The experiment has no answer. When only one slit is open you know the way of each electron, and there are no stripes. When both are open you have the stripes, and no way that you could draw as a line. The word "path" has lost its meaning here, and this is the debt from Chapter 5.

Light did the same to us in Chapter 5. It spreads as a wave and it is taken up in whole packets. So an electron is not stranger than a photon. Both are neither grains nor waves from daily life, and both obey the same rule.

## How long is the wave? {#sec:orb-how-long}

A wave has a length. Which length belongs to an electron? Louis de Broglie found the answer at his desk, before anyone had seen a stripe made by electrons. Whole numbers rule the energies in the atom, he argued, and where else in physics do whole numbers rule? In waves that meet themselves, as on a string [@broglie1929]. So he gave each moving electron a wave.

::: law law:orb-de-broglie (The wave of a moving thing) {evidence=xp:orb-nickel lean="none: an empirical law"}
A thing with the mass $m$ and the speed $v$ has the wavelength
$$ \lambda = \frac{h}{m v}. $$ {#eq:orb-de-broglie}
:::

Here $h$ is the constant of Planck from @sec:lin-one-straight-line, the same number that sets the size of a photon. The product $mv$ is called the [momentum]{.idx}. Read the formula with your hands: *the faster and the heavier, the shorter the wave.*

The test came out of an accident. In April 1925 a bottle of liquid air blew up in an American laboratory. Clinton Davisson and Lester Germer had been shooting electrons at a piece of nickel there, and the blast broke their glass tube. Air got to the hot metal and covered it with oxide. They cleaned the nickel by heating it for a long time, went on with their work, and got different results. The heating had changed the metal. Before it was a crowd of tiny crystals. Now it had about ten large ones [@davisson1927, p. 706].

::: experiment xp:orb-nickel (Electrons on a crystal of nickel)
Davisson and Germer then took one large crystal, with a face on which the atoms stand in straight rows, 215 pm from row to row. A beam of slow electrons falls straight on the face, and a small box on an arm collects those that come back at each angle (@fig:orb-nickel-beam). At 40 V there is only a weak hump. With more voltage it grows, and at 54 V the electrons come out in a sharp beam at $50^\circ$. At 66 V it has gone again [@davisson1927, pp. 716 to 717].
:::

::: figure fig:orb-nickel-beam {fig=p1-06-nickel-beam width=1}
On the left the experiment from the side. On the right the face of the crystal, cut across the rows, and much larger. The thick piece is the extra way from one row to the next. The rows below the face are not to scale.
:::

A row of atoms does with electrons what a row of slits does with light. So we can use the rule of the grating, @eq:lin-grating, and ask whether the number is right.

::: example ex:orb-54-volts (Does the wavelength fit the angle?)
A voltage of 54 V gives an electron the energy 54 eV. All of it is motion, $\tfrac{1}{2}m_\mathrm{e}v^2$, so
$$ v = \sqrt{\frac{2 \times \qty{54}{eV}}{\const[5]{m_e}}} = \qty{4.36e6}{m/s}. $$
This is 1.5 percent of the speed of light. The wavelength is
$$ \lambda = \frac{\const[5]{h}}{\const[5]{m_e} \times \qty{4.36e6}{m/s}} = \qty{167}{pm}. $$
The grating says at which angle the waves from all rows arrive hill on hill:
$$ \sin\theta = \frac{\lambda}{d} = \frac{167}{215} = 0.777, \qquad \theta = 51^\circ. $$
The box found the beam at $50^\circ$.
:::

Nothing in this sum was adjusted. One side has a voltage, the mass of the electron and the constant $h$, which came from light. The other side has a crystal and an angle. They agree to about one part in a hundred. Go the other way and the angle gives $215 \times \sin 50^\circ = 165$ pm. In the data lab of this chapter you do the same with more voltages and other faces.

The same steps work for any voltage, so do them once and keep a short rule. The speed grows with the square root of the voltage, and the wavelength goes down in the same way. *1226 divided by the square root of the volts is the wavelength in picometres.* For 100 V this is 1226/10 = 123 pm. For the 600 V of the two slits it is 50 pm. Compare it with the 280 nm between the slits, more than five thousand times as much. The angle from one stripe to the next is only 0.01 degrees. So the group had to enlarge the picture before anyone could see a stripe in it.

## Why a ball makes no stripes {#sec:orb-why-a-ball}

The formula of de Broglie, @eq:orb-de-broglie, does not ask what the thing is. It has a place for every mass. So what about you, or a ball?

::: example ex:orb-ball (A thrown ball)
A ball of 100 g flies at 10 m/s. Its wavelength is
$$ \lambda = \frac{\const[4]{h}}{\qty{0.100}{kg} \times \qty{10}{m/s}} = \qty{6.6e-34}{m}. $$
A proton is $1.7\times10^{-15}$ m wide. The wave of the ball is shorter by eighteen powers of ten.
:::

To see stripes you need slits, and they may not be too far apart for the wave. No slit can be narrower than an atom, and the ball does not fit through it either. So the wave of a ball changes nothing that anyone could ever measure, and you may go on to say that a ball has a path. @fig:orb-wave-of-a-thing puts some waves on one scale with some things.

::: figure fig:orb-wave-of-a-thing {fig=p1-06-wave-of-a-thing width=1}
Wavelengths above, sizes below. Each mark is ten times the one before. A long piece of the scale is cut out on the left. The electron of 54 V has a wave as long as an atom is wide. $\ce{C60}$ is a molecule of 60 carbon atoms in a beam [@venugopalan2012].
:::

In between, the border is a question of skill. In 1999 a group in Vienna sent molecules of $\ce{C60}$ through a grating with 100 nm from slit to slit, and found stripes [@venugopalan2012]. Their wavelength was 2.8 pm. Such a molecule has about 700 times the mass of a hydrogen atom, and a model of it would fill your hand. It still lands in stripes.

For chemistry one line of the figure matters most. An electron with the energies that occur in an atom has a wave of one or a few hundred picometres, and an atom is about as wide. So inside an atom the wave is not a small correction, as it is for a ball. It is the main thing. What does a wave do when you lock it into a room that is hardly longer than itself?

::: check chk:dots-that-make-stripes
1. Somebody stops the experiment of @fig:orb-opening after 7 electrons. Can he tell whether there are stripes? What can he say about electron number 8?
2. You raise the voltage from 100 V to 400 V. What happens to the wavelength of the electrons, and do the stripes move together or apart?
3. A friend says: "The stripes come from the electrons pushing each other away, since they all have a negative charge." Which fact of the experiment answers this?
4. A proton and an electron have the same speed. Which has the longer wave, and how many times longer? A proton has 1836 times the mass.
5. An electron does not run along a wavy line. What waves, then, and what does the wave tell you?
:::
