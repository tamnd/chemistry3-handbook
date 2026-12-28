---
title: Four Atoms of Silver
---

Take a film that has just been in a camera, a real film from the time before the phone. Look at it in the dim light of a darkroom. You see nothing. It is as pale as before. And yet the whole picture is there. *Where is it, if nobody can see it?*

## A grain that waits {#sec:lgt-grain}

The film is a thin layer of gelatin with tiny crystals in it. Photographers call them grains. Most of them are silver bromide, a crystal of silver ions $\ce{Ag+}$ and bromide ions $\ce{Br-}$, built like salt.

A grain has two properties that belong together. First, it has a band gap of 2.5 eV [@wikipediasilverbromide2026]. So a photon with less than 496 nm lifts an electron into the empty band, and there the electron can run through the crystal. Second, some of the silver ions have left their places and sit between the others, and these ions move easily [@wikipediasilverbromide2026]. You met such pairs of a hole and a wandering ion in M2. So a photon can set an electron free in a crystal in which a silver ion is already on its way.

::: figure fig:lgt-grain {fig=p9-13-three-views-a-grain-of-silver width=1}
A film in three views. What you see: a pale layer. What the particles do: an electron sits in a trap, and a silver ion comes. What the levels show: the photon lifts an electron over the gap, and the electron falls into the trap.
:::

Somewhere on the surface of the grain is a place where the crystal is not perfect, a corner or a foreign atom. An electron that comes by falls in and stays there for a while. This is a *trap*, like the one in a toy that glows (@ex:aft-trap). Now the place is negative, and it pulls a silver ion. The ion takes the electron:

$$ \ce{Ag+ + e- -> Ag} $$ {#eq:lgt-silver-atom}

One atom of silver sits in the trap. It is a better trap than the bare corner was. So the next electron falls into the same place, and the next ion comes. An electron, an ion, an electron, an ion. The atoms gather in *one* place and not all over the grain (@fig:lgt-atoms-gather). Ronald Gurney and Nevill Mott described this in 1938 [@wikipedialatentimage2026].

::: figure fig:lgt-atoms-gather {fig=p9-13-atoms-gather width=1 interactive=atoms-gather}
A grain takes one photon after the other. Each electron falls into the trap, and each time a silver ion follows it. After four rounds the speck is large enough to be developed. A sketch: a real grain has a billion ions.
:::

And the hole? The electron has left a bromide ion that is short of one. If the electron meets this hole again, everything is as before, and the photon was in vain. A good film has something in its grains that catches the holes.

There is also a race against time. One silver atom by itself does not last. It gives its electron away again, and the ion wanders off. In weak light the second photon comes too late, and the first one has done nothing. So a film needs more light in the dark than its simple rule says.

::: definition def:lgt-latent-image (Latent image) {lean="none: a definition, with nothing to prove"}
A **latent image** is a picture that is in a material and cannot be seen yet. In a film it consists of specks of a few silver atoms on some of the grains. A grain needs a speck of about four atoms or more to be developed [@wikipedialatentimage2026].
:::

## Taken or developed {#sec:lgt-gain}

Four atoms are much too few to see. What comes next happens in the dark, in a bath with a substance that gives electrons, the *developer*. By energy it could turn every grain into silver, but this goes slowly. Only where a speck of silver sits does it go fast. The speck works as a catalyst (@def:cat-catalyst). It takes electrons from the bath and hands them to the silver ions of its own grain, until the whole grain is metal.

So a grain with four atoms of silver becomes black, and a grain with none stays as it was. The light has only *marked* the grain. The silver comes from the crystal, and the electrons come from the bath.

::: example ex:lgt-gain (How much does the bath add?)
*The question.* A grain is a cube with an edge of 0.50 µm. How many silver atoms does it give, and how many times more is this than the four that light made?

*Guess first.* A thousand times, a million times, or more?

*Work.* Silver bromide has the pattern of salt. The distance from a silver ion to a bromide ion is 288.7 pm (@sec:hol-lab-radii). So the small cube has an edge of $2 \times 288.7 = 577.4$ pm, and it holds four silver ions.
$$ \left(\frac{0.50 \times 10^{-6}\ \mathrm m}{577.4 \times 10^{-12}\ \mathrm m}\right)^{3} \times 4 = 2.6 \times 10^{9} $$
Divide by four: the gain is $6.5 \times 10^{8}$.

*Look back.* More than half a billion. A larger grain of 1 µm gives eight times as much, five billion. No other tool of this chapter comes near this. It is the largest gain in this volume, and no photon pays for it.
:::

::: figure fig:lgt-gain {fig=p9-13-gain-of-a-billion width=1}
Atoms of silver in one grain, on a scale of powers of ten. Light makes the first four. The bath makes all the others in the same grain. The numbers are those of @ex:lgt-gain, for a grain of half a micrometre.
:::

A bath can also be left out. Then the light must do the whole work. One film was left in a camera with an open lens for about two days, and at the end one could see the picture on it without any bath [@wikipedialatentimage2026]. This was about 24 doublings too much light, or 17 million times. Compare the two numbers. The bath gives 650 million, the open lens needs 17 million. They need not agree, because an eye sees the picture long before all the silver is there.

::: figure fig:lgt-check-taken {fig=p9-13-check-taken-or-developed width=1}
For @chk:lgt-taken. Four films, one row for each.
:::

::: check chk:lgt-taken
Look at the four films in @fig:lgt-check-taken. A film that shows a picture has been *taken* and *developed*.

1. Which film shows a picture now? Which one has a picture that nobody can see?
2. What comes out of the bath in the case of B, and what in the case of D?
3. Where do most of the electrons come from that turn a grain into silver?
4. Can a longer bath bring a picture out of B? Say why or why not.
:::

## Colours that silver does not see {#sec:lgt-borrowed}

The gap of 2.5 eV has another side. A grain takes blue, violet and ultraviolet light, and nothing else. The first plates of the 19th century saw a little green, and yellow and red hardly at all. On such a plate a yellow flower looks as dark as its leaves.

In 1873 Hermann Wilhelm Vogel found that a plate with a dye in it also saw the colour that the dye takes [@wikipediahwvogel2026]. How can a dye give its colour to a crystal?

Follow the electron. The dye sits on the surface of the grain. It takes a green photon, for example of 550 nm, which is 2.25 eV. This is too little for the gap of the crystal. But the dye is another molecule with other levels. Its lower level lies higher than the full band of the crystal, and its upper level lies a little above the empty band. So the excited dye can hand its electron over (@fig:lgt-dyes). It is a giver in the sense of @sec:nap-loan. After that the electron is in the crystal, and everything goes on as before: trap, ion, atom.

::: figure fig:lgt-dyes {fig=p9-13-dyes-that-lend-colour width=1}
A crystal, and the same crystal with a dye on it. The green photon is too small for the gap. The dye takes it and hands its excited electron to the empty band. The levels of the dye are a sketch.
:::

Look at the three questions again. *Who takes the photon?* The crystal, or a dye that lends it a colour. *What is the first step?* An electron runs, falls into a trap and meets a silver ion. *What makes it large?* A bath that turns a marked grain into silver, up to billions of atoms.

How a film or a bath is made is not told here. Some of the substances are poisonous, and this work belongs to people who have learned it.
