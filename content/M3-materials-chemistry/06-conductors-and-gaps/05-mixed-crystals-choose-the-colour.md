---
title: Mixed crystals choose the colour
---

Gallium nitride has a gap of 3.4 eV. Its light is ultraviolet, and nobody sees it. Indium nitride has a gap of only about 0.7 eV [@talwar2025]. Its light is deep in the infrared, and nobody sees that either. The blue lamp is made of neither. It is made of both.

## A crystal between two crystals {#sec:jnc-mixture}

Gallium and indium stand in the same group. They bring the same number of electrons, so indium in the place of gallium is *not* a dopant. It gives no carrier and takes none. It is larger, and it holds its electrons a little less tightly. You know what two such relatives can do. They share the seats of one crystal in any proportion, or in some, and we call that a solid solution (@sec:fex-solid-solution). Its formula has a letter: $\ce{In}_x\ce{Ga}_{1-x}\ce{N}$. The letter $x$ is the share of the metal seats that indium has taken.

So here is a knob. Turn $x$, and the gap slides from one end to the other. A dopant changes *how many* carriers there are, at one atom in a million or in a thousand. Mixing changes the *gap*, and for this you need many atoms in a hundred. These are two crafts, and a diode uses both of them.

::: figure fig:jnc-family {fig=m3-06-gaps-of-the-family width=1}
Gap against the distance between neighbours for some crystals of one element from group 13 and one from group 15. The coloured band is what an eye can see. A line joins two crystals that can be mixed. The square stands for a gap of a bad kind, which comes further down. The gaps are from [@strehlow1973] and [@talwar2025], and the distances come from the cells in [@wikipedialatticeconstant2026].
:::

Look at @fig:jnc-family. A large gap goes with short bonds, as you know from diamond, silicon and germanium. The red and orange lamps come from the phosphides, and the blue and most of the green ones from the nitrides. Gallium arsenide lies in the infrared. It holds arsenic, which is poisonous when it gets out of the crystal [@ntparsenic2021]. In the lamp it stays locked in, and no diode is broken open.

## The line bends {#sec:jnc-bend}

If you mix half and half, is the gap in the middle? For the edge of the cell the straight line is a good rule (@law:fex-vegard). For the gap it is not. The gap of the mixture mostly lies *below* the line. One uses a line with a bend:

$$
E_\mathrm{g}(x) = (1-x)\,E_\mathrm{A} + x\,E_\mathrm{B} - b\,x(1-x) .
$$ {#eq:jnc-mix}

Here $E_\mathrm{A}$ and $E_\mathrm{B}$ are the gaps of the two ends, and $b$ is one number that fits the measurements, the *bend*. At both ends the last term is zero, and in the middle it is largest, $b/4$.

::: figure fig:jnc-slide {fig=m3-06-slide-the-mixture width=1 interactive=gap-of-a-mixture}
Gap of indium gallium nitride against the share of indium, a model with 3.42 and 0.70 eV at the ends. The two dots are lamps that somebody built [@gorczyca2026]. In the moving picture you choose the share and the bend.
:::

::: example ex:jnc-mixture (How much indium makes blue?)
*Which share of indium gives light of 467 nm?*

*The gap.* $1239.84/467 = 2.655$ eV. That is 0.765 eV below gallium nitride.

*With a straight line.* The whole way is $3.42 - 0.70 = 2.72$ eV. So $x = 0.765/2.72 = 0.28$.

*With a bend.* One study of thin films finds that $b = 1.43$ eV fits its measurements [@talwar2025]. Now $0.765 = 2.72x + 1.43x(1-x)$. Try $x = 0.2$: the right side is $0.544 + 0.229 = 0.773$. That is already a hair too much, so $x = 0.198$.

*Back.* 28 percent or 20 percent? Look at lamps. One blue lamp with 15 percent indium in its thin layer gives 435 nm [@gorczyca2026]. The bend gives 438 nm for this share, and the straight line 412 nm. So the bend is needed.
:::

How sure is the result? Less sure than the two digits look. The same study reads a gap of 1.94 eV from films with half indium. There the bend of 1.43 eV gives 1.70 eV, and a bend near 0.5 eV would fit. Before 2003 people even believed that the gap of indium nitride was near 2 eV, because their crystals were not good enough [@talwar2025]. And there is a green lamp with 25 percent indium that gives 530 nm [@gorczyca2026], where the bend of 1.43 eV says 502. The shining layer in a lamp is only a few nanometres thick, and in this crystal a strong inner field tilts its bands. That makes the photon smaller than the gap. So read @eq:jnc-mix as a map with an error of 0.1 to 0.2 eV. It tells you the direction and the first digit.

## Why green is hard {#sec:jnc-green}

So take a little more indium and you have green, more still, and you have red. On paper that is all. @fig:jnc-green shows what happened in the laboratories.

::: figure fig:jnc-green {fig=m3-06-green-is-hard width=1}
Photons out for 100 electrons in, against the wavelength, for single lamps of indium gallium nitride from papers of 2006 to 2025. The values were collected in [@gorczyca2026]. Each mark is one lamp. Open rings are the tiny lamps of the collection: micro-LEDs, nano-LEDs and nanowires.
:::

Near 450 nm the best lamps turn more than 80 of 100 electrons into photons that get out. Beyond 600 nm it is about 10 or fewer. There are three reasons, and each one is chemistry.

- *The guest is too large.* The cell of indium nitride is about 11.6 percent wider than that of gallium nitride [@gorczyca2026]. A little indium fits in. With much of it the layer is under strain, atoms sit in wrong places, and the indium collects in some spots. At such faults an electron falls without giving light.
- *The inner field grows.* It pulls the electron to one side of the thin layer and the electron hole to the other. They meet less often.
- *The relatives do not help.* From the red side one could come with phosphides. But below about 570 nm their gap becomes one of the bad kind [@jiang2015greengap].

What is the *bad kind*? In some crystals the bottom of the upper band and the top of the lower band do not fit to each other. The two waves have different wavelengths in the crystal, and a photon cannot make up the difference. The electron must wait until a shake of the atoms helps, and mostly something else happens before. Such a gap is called *indirect*. Silicon has one. So silicon takes light and makes good solar cells, but it is a poor lamp. Gallium nitride and gallium arsenide have a *direct* gap, and they glow well. Gallium phosphide has an indirect gap of 2.2 eV. When you mix it with arsenide, the mixture is direct only as long as the share of phosphorus is below 45 percent [@nobelphysics2014background].

So a crystal for a lamp must pass three questions, not one. Is the gap right? Is it direct? Can both an n-type and a p-type side be made? Gallium nitride passed the first two from the start. The third one took until the end of the 1980s. That is a large part of the answer to the riddle of the thirty years.

## From red to white {#sec:jnc-white}

::: figure fig:jnc-timeline {fig=m3-06-from-red-to-white width=1}
A century of light from crystals, by [@nobelphysics2014background] and [@wikipediaoleglosev2026].
:::

@fig:jnc-timeline is worth a slow look. In 1907 somebody saw a crystal glow at the touch of a wire. In the 1920s Oleg Losev studied such light in Russia, and wrote about it. No one could explain it before the bands were known. In 1962 came infrared and red light from junctions. The bright blue one of 1994 turned 2.7 of 100 electrons into photons. That was a sensation then. Today it would be waste.

With blue, white is near. A powder on the blue chip takes a part of the blue photons and gives yellow ones back. Blue and yellow together look white. E1 tells this story, and there you also compute what the powder costs (@ex:led-lost). In a photon of 450 nm there are 2.76 eV, and in one of 560 nm only 2.21. The rest stays in the powder as heat. A blue lamp can feed a yellow powder. A yellow lamp could never feed a blue one. So the photon with the *largest* energy had to come first, and it was the hardest to make.

::: check chk:jnc-mixing
::: figure fig:jnc-check-mix {fig=m3-06-check-mix-a-colour width=1}
The model of @fig:jnc-slide with a bend of 1.43 eV. One line marks the energy of a photon of 520 nm.
:::

1. Read from @fig:jnc-check-mix which share of indium the model gives for 520 nm. Would a real lamp need more or less?
2. Is indium in gallium nitride a donor, an acceptor or neither?
3. Aluminium nitride has a gap of nearly 6 eV [@strehlow1973]. You put some aluminium into gallium nitride. Which way does the light go?
4. Why is a silicon solar cell not a good lamp when you send a current through it?
:::
