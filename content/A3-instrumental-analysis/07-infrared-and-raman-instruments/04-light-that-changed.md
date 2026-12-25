---
title: Light That Changed
---

To see a bond vibrate you send it infrared light with the right number of waves. That sounds sensible. The next instrument sends green light, which has about ten times too much energy for any vibration. The molecule does not take it. And still the vibration is found, to a few wavenumbers.

## A photon that pays, and one that does not {#sec:ift-pays}

Look in your mind into the closed instrument. There a green laser shines into a clear liquid. (The lid stays shut, because this light harms the eye, @rem:ift-closed-laser, also when it is thrown to the sides.) Nearly all the light goes straight through. A small part, less than one photon in a thousand, is thrown to the sides. This is *scattering*, and because of it you can see a beam in a dusty room, or a blue sky.

Now sort the scattered light by colour. Nearly all of it is exactly as green as before. The photon met a molecule and went off in another direction, no richer and no poorer. But about one photon in a million of them is not the same green [@wikipediaramanscattering2026]. It is a little yellower. It has *less* energy than it came with.

Where is the rest? In the molecule. It vibrates now, and it did not before. The photon has paid for it.

::: figure fig:ift-three-things {fig=a3-07-three-things-light-can-do width=1}
The two lines at the bottom of each panel are a molecule at rest and one that vibrates. The arrows show the energy of the photon that comes and of the one that goes. Not to scale.
:::

::: definition def:ift-raman (Raman scattering) {lean="none: a definition"}
**Raman scattering** is scattering in which the light that comes out has another wavenumber than the light that went in, because the molecule has taken up or given off energy of its own, mostly of a vibration. The difference is the *Raman shift*.
:::

It is named after Chandrasekhara Venkata Raman, who saw it in 1928 [@wikipediaramanscattering2026].

The third panel of @fig:ift-three-things is the opposite case. If the molecule vibrates already, the photon can take this energy along, and it comes out bluer. That is rarer still. For a vibration of $\qty{992}{cm^-1}$ only about one molecule in 120 vibrates at 25 °C.

::: pitfall pit:ift-dashed-line (The broken line is no level)
The broken line at the top of @fig:ift-three-things is not a state in which the molecule sits. The photon is not taken up and sent out later, as with a glowing dye. It all happens in one go. Therefore any colour will do. In a glow the light must fit to a jump of the molecule, and in scattering it need not.
:::

::: figure fig:ift-millions {fig=a3-07-raman-in-millions width=1}
How rare is one in a million? Each dot of the field stands for a thousand scattered photons, and only one of the million has changed.
:::

One in a million, and of light that is itself only a small part of the beam. Is that not hopeless? Count. A beam of one milliwatt, which is weak, brings $2.7 \times 10^{15}$ green photons in each second. If one in ten thousand is scattered, and of these one in a million has changed, there are still 270,000 changed photons in each second. A good detector counts them one by one.

In the days of Raman there was no laser. He had a mercury lamp and photographic plates, and a record took hours or days [@wikipediaramanspectroscopy2026]. Today the hard part is to get rid of the million unchanged photons. A filter takes them out before a grating sorts the rest. And here the grating is back, by the way. Its colours fall side by side on a detector with a thousand small fields, so again all are measured at once, though without a sum.

## Where does the line stand? {#sec:ift-place}

What the molecule keeps does not depend on the laser. It is the energy of its vibration. So count the light in waves per centimetre and subtract:
$$\tilde\nu_\mathrm{out} = \tilde\nu_\mathrm{laser} - \Delta\tilde\nu, \qquad\text{with}\qquad \tilde\nu = \frac{\qty{10000000}{nm\,cm^-1}}{\lambda}.$$ {#eq:ift-raman-place}

::: example ex:ift-shifted-green (Where to look)
*The question.* A vibration has $\qty{1602}{cm^-1}$. Where does its line stand with a green laser of 532 nm, and where with one of 785 nm?

*Green.* $10{,}000{,}000/532 = \qty{18797}{cm^-1}$. Minus 1602 leaves 17,195, and that is 581.6 nm. The line is 49.6 nm away from the laser, in the yellow.

*Near infrared.* $10{,}000{,}000/785 = \qty{12739}{cm^-1}$. Minus 1602 leaves 11,137, or 897.9 nm. That is 112.9 nm away.

*Look back.* In nanometres the two distances have nothing in common. In waves per centimetre they are the same. That is why nobody draws a Raman spectrum over nanometres. The axis is the shift, and the laser stands at zero.
:::

## Two lights, two sets of lines {#sec:ift-two-lights}

Do we now have the same spectrum twice, once in the infrared and once with a laser? Look at two molecules.

Benzene is one of them. It burns easily, it can cause cancer, and over a long time it raises the risk of leukemia [@pubchem2026; @ncibenzene2024]. Nobody works with it at home or at school, and here it is a list of numbers.

::: figure fig:ift-same-bond {fig=a3-07-same-bond-two-spectra width=1}
Lines of benzene and of carbon dioxide that were seen with each of the two lights. Upward: infrared. Downward: Raman. Places from tables [@shimanouchi1972], heights not shown.
:::

No line of the upper side stands on the lower side. The two lights do not see the same things at all.

The reason lies in what each of them holds on to. Infrared light pulls at charges. It gets a grip only if the vibration moves the centre of the positive charge against that of the negative one (@sec:ifr-silent). Raman light looks at something else: whether the cloud of electrons becomes easier or harder to push while the bond stretches. When carbon dioxide breathes, both oxygen atoms go out and in together. The charges stay in balance, and the infrared sees nothing. But the cloud gets larger and smaller, and Raman light sees it. When one oxygen comes closer while the other goes away, it is the other way round.

For a molecule with a centre, as these two have, it is a strict rule that no vibration shows in both. @der:see-mutual-exclusion has the reason. Other molecules may show the same vibration twice, but mostly with different strength.

This has a use that a chemist likes. Water takes away infrared light with both hands, but its bonds are strong in charge and weak in Raman light. So what is dissolved in water, or a piece of living tissue, is often easier to see with Raman [@wikipediaramanspectroscopy2026]. And visible light passes through glass. So one can look at a powder *in its closed bottle*. In the infrared a wall of glass is as black as a door.

## The glow that hides it {#sec:ift-glow}

Raman light has one great enemy, and you know it from Chapter 5. Some substances glow. They take up light and send out a wide band of other colours. A Raman line gets one photon in a million, and only of the scattered ones. If one molecule in a million is a dye that glows well, the glow can be the brighter of the two.

::: figure fig:ift-glow {fig=a3-07-glow-covers-raman width=1}
The same sample with two lasers. Left, the glow is so high that the lines drown in its noise. Right, the glow is much weaker, and four lines stand on it.
:::

Can you not subtract the glow? You can subtract its mean. You cannot subtract its noise. If 10,000 photons of the glow arrive, they scatter by 100, and a line of 100 photons is lost in this, however well you know the mean.

So one takes light that does not make the dye glow. A dye takes up green light and hardly any deep red, and nearly none in the infrared. But there is a price. Scattered light becomes much weaker with longer waves: it goes as the *fourth power* of $1/\lambda$.

::: example ex:ift-blue-or-red (The price of the red)
*The question.* How much more Raman light does a laser of 532 nm give than one of 785 nm, with the same number of watts? And against 1064 nm?

*Compute.* $(785/532)^4 = 4.7$, and $(1064/532)^4 = 2^4 = 16$.

*In words.* With 785 nm you wait almost five times as long for the same light, and with 1064 nm sixteen times.
:::

::: figure fig:ift-choose-laser {fig=a3-07-choose-the-laser width=1 interactive=choose-the-laser}
A model of one sample with four lasers. Blue is the line, orange the glow under it. The scale goes in steps of ten. In the moving figure you choose the laser and how strongly the sample glows.
:::

Which laser is the best, then? The question has no answer without the sample. In the model of @fig:ift-choose-laser the green laser gives the most light in the line, and still the line drowns. At 1064 nm the glow is gone, and so is most of the line. The best is in between, at 785 nm. For a sample that does not glow, the green one wins. In practice many instruments have two or three lasers, and lasers of 785 and 1064 nm are common for samples from living things, because of the glow [@wikipediaramanspectroscopy2026].

::: figure fig:ift-check-raman {fig=a3-07-check-raman-or-infrared width=1}
Three samples. Which of the two instruments would you ask first?
:::

::: check chk:ift-raman
Look at @fig:ift-check-raman. The salt of line 1 has an ion of several atoms, as sulfate has.

1. Put a cross in one box of each line, and give a reason in one sentence.
2. In line 1 somebody has taken table salt, NaCl. What do the two instruments say now?
3. The bottle of line 3 is brown. What could go wrong with a green laser?
:::
