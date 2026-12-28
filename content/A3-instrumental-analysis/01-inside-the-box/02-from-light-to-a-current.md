---
title: From light to a current
---

Hold on to one photon of green light. It has left the lamp, it went through the cup without meeting a molecule of the dye, and it passed the slit. Now it hits a grey piece of silicon and is gone. How can a thing that is *gone* be counted?

## One photon, one electron {#sec:ins-one-photon}

In a crystal of silicon each electron sits in a bond between two atoms. A photon with enough energy can lift one electron out of its place. The electron can then move through the crystal, and the empty place, which one calls a *hole*, can move too. Left to themselves the two would soon find each other again, and nothing would be seen outside. So the crystal is built with an electric field in it. The field pulls the electron to one side and the hole to the other side, and through the wire outside runs one charge (@fig:ins-photon-electron).

::: figure fig:ins-photon-electron {fig=a3-01-one-photon-one-electron width=1}
What happens in a photodiode, in three moments. A photon arrives. It lifts one electron out of a bond and leaves a hole. The field parts the two, and one charge has gone round the outer wire. A drawing; in a real crystal as thick as this page, some four hundred thousand atoms lie one behind the other.
:::

A **photodiode** is a crystal built in this way. It is the detector in most of the instruments of this volume, and millions of them sit side by side in the camera of a phone.

*Two charges have moved, the electron and the hole. Does each photon give two charges to the wire?* No. The electron goes a part of the way and the hole goes the rest. Together they make up one charge that has crossed once.

Not every photon has luck. Some are thrown back at the surface, some go through without meeting an electron, and some pairs find each other before the field has parted them. The share that succeeds is the *yield* of the detector. We write $q$ for it, a number between 0 and 1.

::: law law:ins-one-for-one (One electron for one photon, or none) {evidence=xp:lin-photoelectric lean="none: a law of nature; its content is that one photon frees one electron or none"}
A stream of $N$ photons each second gives a photodiode the current
$$ i = q\,N\,e , $$ {#eq:ins-current}
where $q$ is the yield of the diode for this wavelength and $e = \qty{1.602e-19}{C}$ is the charge of an electron.
:::

The law says something that is easy to miss. The current counts photons. It does not ask how much energy each of them brought. A violet photon brings much more than a red one, and it too frees one electron.

::: example ex:ins-one-microwatt (How large is the current?)
A weak lamp sends \qty{1.0}{\micro W} of light with \qty{500}{nm} on a photodiode. The diode catches 7 of 10 photons. What current flows?

*Solution.* First the photons. One of them has the energy
$$ E = \frac{hc}{\lambda} = \frac{\qty{6.626e-34}{J.s} \times \qty{2.998e8}{m/s}}{\qty{500e-9}{m}} = \qty{3.97e-19}{J} . $$
In each second \qty{1.0e-6}{J} arrive, so $N = \qty{1.0e-6}{}/\qty{3.97e-19}{} = \qty{2.52e12}{}$. Then the current:
$$ i = \qty{0.7}{} \times \qty{2.52e12}{}\ \unit{s^{-1}} \times \qty{1.602e-19}{C} = \qty{2.8e-7}{A} = \qty{0.28}{\micro A} . $$

*Check.* It goes in one line as well. The energy of the photon in electronvolts is $1240/500 = 2.48$. One watt would give $1/2.48 = \qty{0.403}{A}$ if no photon were lost, and seven tenths of this are \qty{0.28}{A}. For a millionth of a watt it is \qty{0.28}{\micro A}.
:::

A quarter of a millionth of an ampere is a small current, but no instrument has trouble with it. The number of photons is the real surprise. A *weak* light still brings millions of millions of them in a second. As long as there are so many, the current looks as smooth as water from a tap.

## The same power, another colour {#sec:ins-colour}

Now keep the power of the light at one microwatt and change its colour. What happens to the current?

Red photons carry less, so there must be more of them. From \qty{400}{nm} to \qty{700}{nm} the number of photons grows by the factor $700/400 = 1.75$ (@fig:ins-count).

::: figure fig:ins-count {fig=a3-01-count-the-photons width=1}
Photons each second in one microwatt of light. The line is straight and goes through zero, because the energy of a photon is $hc/\lambda$.
:::

Then comes the yield, and it has a mind of its own. Silicon answers from about 190 to \qty{1100}{nm} [@wikipediaphotodiode2026]. In the violet the light is caught so near the surface that many pairs are lost there. Beyond \qty{1100}{nm} a photon has too little energy to lift an electron, and the crystal is as clear as glass. In between lies a broad hill (@fig:ins-yield).

::: figure fig:ins-yield {fig=a3-01-yield-by-colour width=1}
The yield of a diode by colour. A model: the shape is that of silicon, and the numbers are invented for this page.
:::

This is why an instrument never compares blue light with red light by the current. The lamp, the grating and the detector are different for each colour. It compares *the same colour with and without the sample*. In the ratio $P/P_0$ the yield stands above and below the line and drops out. Most of what is wrong with a detector drops out in the same way, if it does not change between the two readings. Keep this sentence. A large part of the art of measuring is to let your ignorance drop out.

## When there is hardly any light {#sec:ins-multiplier}

A sample that glows faintly sends out a millionth of the light of @ex:ins-one-microwatt. Now $i$ is \qty{0.28}{pA}, less than the leakage of a good diode. A larger diode does not help, because it leaks more. We need another idea.

Catch the electron *in a vacuum*, pull it hard, and let it crash into a metal plate. It knocks out several new electrons. Pull these on to the next plate, and each of them knocks out several more. A tube with such a row of plates is a **photomultiplier** (@fig:ins-stairs).

::: figure fig:ins-stairs {fig=a3-01-multiplier-stairs width=1}
A photomultiplier. One photon frees one electron at the first layer, and at each of ten plates one becomes four. After ten plates there are $4^{10}$, about a million. A model with round numbers.
:::

::: example ex:ins-million-fold (A million for one)
The light is \qty{1.0}{pW} at \qty{500}{nm}. The first layer of the tube frees an electron for 2 of 10 photons. Then come ten plates, and each of them makes four electrons of one. What is the current at the end?

*Solution.* The number of photons is a millionth of that in @ex:ins-one-microwatt: \qty{2.52e6}{} each second. The first layer frees $0.2 \times \qty{2.52e6}{} = \qty{5.0e5}{}$ electrons. The plates multiply by $4^{10} = \qty{1.05e6}{}$. So
$$ i = \qty{5.0e5}{} \times \qty{1.05e6}{} \times \qty{1.602e-19}{C} = \qty{8.5e-8}{A} . $$
This is \qty{85}{nA}, and any simple meter can read it. A diode with $q = 0.7$ would have given \qty{0.00028}{nA}.

*Check.* The tube catches *fewer* photons than the diode, 2 of 10 and not 7. It wins all the same, because it multiplies before any wire or chip has added its own trouble.
:::

Real tubes multiply up to a hundred million times. Each plate stands about a hundred volts above the one before it, so that the whole tube is at about a thousand volts [@wikipediaphotomultiplier2026]. This is dangerous, and it is one reason why nobody opens such a box. The other reason protects the tube. If daylight falls on it while it is switched on, its own flood of electrons can destroy it [@wikipediaphotomultiplier2026]. So an instrument with such a tube has a shutter that closes before the lid opens.

## Dark is not zero {#sec:ins-dark}

Close the shutter. No light can reach the detector. What does it show?

It does not show zero (@fig:ins-dark). In a crystal the warmth of the room lifts an electron out of its bond now and then, with no photon at all. In the tube the warm first layer throws out an electron now and then. The wire cannot tell such an electron from one that a photon has freed. What flows without light is the *dark current*. It grows with the temperature, and this is why the best detectors are cooled [@wikipediaphotomultiplier2026].

::: figure fig:ins-dark {fig=a3-01-dark-is-not-zero width=1}
The reading of a detector for five minutes with the shutter shut, then two minutes with a faint light. A model. The whole step is the light; what lies under it belongs to the box.
:::

You see two things in the picture. There is a *height*, which you can subtract. And there is a *tremble* that you cannot subtract, because you do not know which way it will go in the next second. The height is a matter for @sec:ins-empty-readings. The tremble has a chapter of its own, the next one.

::: check chk:from-light-to-a-current
1. In @fig:ins-check-current one lamp shines on a diode. A grey glass that lets through half of the light comes between them. The dark current is \qty{2}{nA}, and the reading before was \qty{42}{nA}. What does the meter show now?
2. Two lamps have the same power. One is blue, \qty{450}{nm}, and one is red, \qty{675}{nm}. A diode has the same yield for both. Which lamp gives the larger current, and by what factor?
3. A detector has a yield of 0.5. What does this say about *one* photon?
4. Why does the yield of the detector not appear in an absorbance?
:::

::: figure fig:ins-check-current {fig=a3-01-check-current width=0.95}
For the check question. The second meter has no number yet.
:::
