---
title: Light comes in packets
---

In a laboratory a piece of sodium lies in a glass bulb without air. A strong lamp shines dark red light on it, all day, and nothing happens. Then comes a lamp so weak that you could hardly read by it, and its light is violet. At once electrons leave the metal. How can a weak lamp do what a strong one cannot?

## The weak lamp wins {#sec:lin-weak-lamp-wins}

@fig:lin-photoelectric-setup shows the bulb. The electrons fly from the metal to a net, and a meter in the wire counts them as a current. The effect has the name [photoelectric effect]{.idx}.

::: figure fig:lin-photoelectric-setup {fig=p1-05-photoelectric-setup width=1}
One metal and two lamps. The strong lamp brings far more energy in each second. Only the light of the weak one frees electrons. The drawing leaves out the battery that helps the electrons to the net.
:::

Suppose for a moment that light pours its energy out evenly, as rain falls on a field. Then a strong lamp should work better than a weak one. A weak lamp should work too, after some time, when an electron has collected enough. Robert Millikan worked this time out for a lamp as weak as one candle, three metres away. An electron would have to wait at least four hours [@millikan1917, p. 232]. In the experiment it does not wait at all.

::: experiment xp:lin-photoelectric (Sodium under one colour after another)
Millikan put cylinders of sodium, potassium and lithium into a tube without air. A knife in the tube, moved by a magnet from outside, cut a fresh face on the metal. Then light of one colour fell on it. He measured the energy of the fastest electrons with a voltage that was large enough to turn them back.

Three facts came out of such work [@millikan1917, pp. 221 to 228]. More light of the same colour frees more electrons, but none of them is faster. Light of a higher frequency gives faster electrons. Below a certain frequency no electron comes out, however strong the lamp is.
:::

A volt is a good measure for the energy of one electron. When a voltage of 1 V pushes an electron, it gives the electron the energy $\const[4]{e} \times \qty{1}{V} = \qty{1.602e-19}{J}$. This energy is one [electronvolt]{.idx}, 1 eV. If 2 V turn the fastest electron back, then it came with 2 eV.

## One straight line {#sec:lin-one-straight-line}

Plot the energy of the fastest electrons against the frequency of the light. You get @fig:lin-millikan-line.

::: figure fig:lin-millikan-line {fig=p1-05-millikan-line width=0.85}
Six measurements on sodium, read by us from the printed graph in [@millikan1917, p. 228], with the line that he drew through them. The dashed line is not measured. It shows what the packets foretell for a metal that holds its electrons more tightly: the same slope, farther to the right.
:::

The points lie on a straight line. It says that light hands its energy over in portions, one portion to one electron. The size of the portion grows in step with the frequency. A part of it pays for leaving the metal, always the same amount, and the fastest electrons keep all the rest. If the portion is smaller than the price, no electron leaves. A second portion does not help, because it comes to another electron or much too late.

Albert Einstein wrote this down in 1905, before anyone had such a line. The slope is the same for every metal, since it belongs to the light. In Millikan's graph the energy rises by 0.4124 eV when the frequency rises by $10^{14}$ Hz. So the slope is $4.124\times10^{-15}$ eV for each hertz, and in joules
$$ \qty{4.124}{}\times10^{-15}\ \mathrm{V\,s} \times \const[4]{e} = \qty{6.61}{}\times10^{-34}\ \mathrm{J\,s}. $$
The value in use today is $\const[4]{h}$. This number is the [constant of Planck]{.idx}, $h$. His slope, with the charge of the electron that we use today, gives a value that is lower by 0.3 percent. He himself printed $6.56\times10^{-34}$ J s for sodium [@millikan1917, p. 210], because his value of $e$ was a little low too.

::: law law:lin-photon (The packet of light) {evidence=xp:lin-photoelectric lean="none: an empirical law"}
Light of the frequency $\nu$ gives and takes energy in packets of one size,
$$ E = h\nu = \frac{hc}{\lambda}. $$ {#eq:lin-photon}
:::

One such packet is a **photon**. The colour fixes the size of the packet. The strength of the lamp fixes how many come in a second. Those are two separate things, and our two lamps differ in both. @fig:lin-strong-and-weak shows them as piles of packets.

::: figure fig:lin-strong-and-weak {fig=p1-05-strong-and-weak width=1}
The packets of the two lamps in @fig:lin-photoelectric-setup. The strong lamp has more of them, and each one ends below the price. The pale part of a violet packet, 1.28 eV, is what the fastest electrons take along.
:::

::: example ex:lin-packet (One packet of blue green light)
How much energy has one photon with the wavelength 500 nm?
$$ E = \frac{\const[4]{h} \times \const[4]{c}}{\qty{500}{nm}} = \qty{3.97e-19}{J} = \qty{2.48}{eV}. $$
For the next photon you need not repeat this. Work out $hc$ once, and you have a short rule: *1240 divided by the wavelength in nanometres is the energy in electronvolts.* Here 1240/500 = 2.48.
:::

Now you can read the end of the line in @fig:lin-millikan-line. The price for leaving the sodium is the packet at 4.39 × 10¹⁴ Hz, which is 683 nm and 1.82 eV. The strong lamp has 720 nm, so its packets have 1240/720 = 1.72 eV. Each is a tenth of an electronvolt too small. A hundred thousand coins of one cent do not open a machine that takes only euros.

This is the price in Millikan's tube. A recent measurement on clean sodium found 2.74 eV [@haridy2026]. Foreign atoms on the face of a metal change the price, but not the slope.

## A mole of packets {#sec:lin-a-mole-of-packets}

A chemist seldom has one molecule. To compare light with a reaction we need the energy of a mole of packets.

::: derivation der:lin-factor (From one packet to a mole of packets) {lean="none: one product of two constants"}
If each particle gets 1 eV, then a mole of particles gets
$$ \const[4]{e} \times \qty{1}{V} \times \const[4]{N_A} = \qty{96485}{J/mol} = \qty{96.485}{kJ/mol}. $$ {#eq:lin-factor}
You have met the digits before. The product of $e$ and $N_\mathrm{A}$ is the charge of a mole of electrons, 96,485 C.
:::

So 1 eV for one particle is the same as 96.5 kJ for a mole. This factor will come back in every chapter on atoms and bonds. Remember it as "a little less than a hundred".

::: example ex:lin-sodium-yellow (The yellow of a street lamp)
Old street lamps with sodium vapour of low pressure shine yellow, at 589.0 nm. One photon has 1239.84/589.0 = 2.105 eV. A mole of them has $2.105 \times 96.485 = 203$ kJ.

Is that much? It takes 243 kJ to split a mole of chlorine molecules into atoms. So no packet of this light can split one, although it is not far from enough.
:::

@fig:lin-packets-by-colour puts more colours beside two bonds.

::: figure fig:lin-packets-by-colour {fig=p1-05-packets-by-colour width=1}
The size of one packet, from infrared at 1000 nm to ultraviolet at 200 nm. The dashed lines are the energies that split $\ce{Cl2}$ and $\ce{O2}$ into atoms, from the heats of formation in [@linstrom2026].
:::

The packet at 493 nm is large enough by a hair for $\ce{Cl2}$. For $\ce{O2}$ you need 240 nm, far in the ultraviolet. That is why the oxygen in a room stays whole under every lamp that is made to light a room.

Two warnings belong to such a comparison. A packet that is large enough may still pass through, because a molecule must first absorb it, and it does not absorb every colour. And a packet may do harm without breaking a bond. It can also start a reaction that makes a new one.

Your own skin is an example. When ultraviolet light meets the [DNA]{.idx} of a cell, two neighbours in the chain can become joined that should not be. @fig:lin-sun-cream shows which packets do it.

::: figure fig:lin-sun-cream {fig=p1-05-sun-cream width=1}
Sunlight at the ground and the DNA of skin, after [@lawrence2018]. The packets grow to the left. The borders are not sharp.
:::

The light from 295 to 320 nm does most of this damage. At longer waves it is less, but it does not stop at the violet edge: the same work found damage from light at 385 to 405 nm. A warm stove sends you more energy than the sky on a cool day in spring, and nobody gets a sunburn from a stove. Its packets are infrared and too small. A sun cream works on the packets one by one. Its molecules or grains take them up or throw them back before the skin does.

## Why light looks smooth {#sec:lin-why-light-looks-smooth}

If light comes in packets, why does a lamp not flicker?

::: example ex:lin-laser (Counting the packets of a pointer)
A laser pointer sends out 1.0 mW, which is $\qty{1.0e-3}{J}$ in each second, at 650 nm. One photon has
$$ E = \frac{\const[4]{h} \times \const[4]{c}}{\qty{650}{nm}} = \qty{3.06e-19}{J}. $$
The number of photons in one second is
$$ N = \frac{\qty{1.0e-3}{J}}{\qty{3.06e-19}{J}} = \qty{3.3}{}\times10^{15}. $$
That is three thousand million million. On the wall, where the beam makes its spot, your eye sees no gaps between them, as your hand feels no single molecules in the wind. Look only at the spot, and never into the beam.
:::

One question stays open. A grating works because light is a wave, spread over many slits. The metal answers as if light were grains. Which is it? In 1917 this still troubled Millikan. His own line fitted Einstein's equation, and yet he called the idea behind it "wholly untenable" [@millikan1917, p. 229], because grains could not explain how light and light make dark. Today both facts stand side by side. Light spreads as a wave tells it to, and it is taken up in whole packets. In @fig:lin-dots-make-bands no one can say where the next dot will come, and yet many dots draw the bands of the wave. Nothing that you can hold in your hand does this, so no picture from daily life fits it completely. Chapter 6 finds the same double nature in the electron.

::: figure fig:lin-dots-make-bands {fig=p1-05-dots-make-bands width=1}
Light behind two narrow slits, simulated on a computer with chance numbers. Each dot is one packet that a screen took up. The curve gives the brightness that two waves make when they meet, as in @fig:lin-wave-meets-wave.
:::

For this chapter one sentence is enough: *a colour is an amount of energy*. So go back to hydrogen. Its atoms give away 1.889 eV, 2.550 eV, 2.856 eV or 3.022 eV at a time, and nothing between. Why these four?

::: check chk:light-comes-in-packets
1. Which has more energy, one photon at 450 nm or one at 900 nm? How many times more?
2. The violet lamp in @fig:lin-photoelectric-setup becomes twice as strong. What changes: the number of electrons, their energy, or both?
3. A bond needs 350 kJ for a mole. What is the longest wavelength whose packets can break it? Can you see this light?
4. A friend says: "Red light has little energy, so a red lamp is always weak." What is wrong?
5. Use @fig:lin-millikan-line. How fast, in eV, are the fastest electrons when light of 10 × 10¹⁴ Hz falls on sodium?
:::
