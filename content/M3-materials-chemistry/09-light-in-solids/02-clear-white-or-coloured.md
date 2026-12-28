---
title: Clear, white or coloured
---

Four percent is not much. You hardly notice what one face of a glass throws back. But a small loss that comes again and again is no longer small. This section counts faces.

## Twenty faces {#sec:lum-twenty-faces}

Think of a cube of clear glass, and beside it the same cube as a fine powder. In the cube the light meets two faces. In the powder it goes from grain to air, from air to grain, and so on, hundreds of times. At each face a few percent turn back, and the slanted faces send the rest to all sides. No light is lost, for the glass takes none. It only comes out in another direction, most of it on the side where it went in. All colours are treated nearly alike. Light of all colours that comes from all sides has a name: *white* (@fig:lum-powder).

::: figure fig:lum-powder {fig=m3-09-glass-and-its-powder width=1}
One glass, two looks. In the block a ray meets two faces. In the powder it meets a face at every step, and it comes back out in any direction.
:::

How many faces does it need? There are two ways to count.

*The simple way* forgets the light that was thrown back. Each face lets the share $1 - R$ pass, so behind $N$ faces there is

$$T_\text{simple} = (1 - R)^N$$ {#eq:lum-simple-stack}

*The better way* remembers it. Light that is thrown back by the tenth face meets the ninth, and a part of it turns again and goes forward. With all this light that goes to and fro, the share is

$$T = \frac{1}{1 + \dfrac{N R}{1 - R}}$$ {#eq:lum-stack}

You derive it in @exr:lum-stack-of-faces. Both are models. They take flat faces that lie square to the light, and real fibres and grains lie at all angles. So use them to see the size of things.

::: figure fig:lum-twenty {fig=m3-09-twenty-faces width=1 interactive=add-more-faces}
What is left behind a stack of faces, by @eq:lum-stack, a model. The index of the fibres is 1.56. Between them there is air, water or oil. The two arrows mark twenty faces.
:::

::: example ex:lum-paper (A stack of fibres with air, water and oil)
*Paper is made of cellulose, with a mean index of about 1.56 [@yang2022cellulose]. What passes twenty faces when air, water or oil lies between the fibres?*

*One face.* Against air the share thrown back is $(0.56/2.56)^2 = 4.8$ percent. Against water, 1.333, it is 0.62 percent. An oil from olives has an index of 1.47 [@chahdoura2023]. Then it is 0.088 percent.

*Twenty faces, the simple way.* Air: $0.9521^{20} = 0.37$. Water: 0.88. Oil: 0.98.

*Twenty faces, to and fro.* Air: $1/(1 + 20 \times 0.0479/0.9521) = 0.50$. Water: 0.89. Oil: 0.98.

*Back.* Twenty faces throw back half of the light when there is air between them. With oil they throw back two percent. The fibres are the same in all three cases, and so is their number.
:::

The step in the index is squared, and this makes the change so large. Oil makes the step six times smaller than air does, 0.09 instead of 0.56. Therefore each face throws back about fifty times less.

## What the fat did {#sec:lum-spot}

Now the bag gives up its secret. The fibres of paper are clear, and air lies between them. The fat went into the gaps and drove the air out. It is a liquid with an index close to that of the fibres. So the light no longer sees the faces. In the spot it goes straight on.

This explains both views at once (@fig:lum-spot). In front of the window you look at the light that *passes*, and through the spot passes more. On the dark table you look at the light that comes *back*, and from the spot comes less. Bright in one view and dark in the other are the same fact, told from two sides. What goes through cannot come back.

::: figure fig:lum-spot {fig=m3-09-spot-from-both-sides width=1}
A cut through paper, with a dry part and an oily part. The dry part sends most light back up. The oily part lets most of it go down. Nothing was added that has a colour.
:::

A wet shirt gets darker for the same reason, and so does wet sand. The water in the shirt dries, the air comes back, and with it the white. The fat does not dry, and the spot stays. In @lab:lum-a-window-in-paper you can see both on one sheet.

Can one make paper that is clear from the start? Yes, by leaving no air in it. One group used a liquid that softened the fibres, so that they ran together. The sheet was 60 µm thick, and 91.5 percent of green light went through [@chen2015paper]. Two faces with an index of 1.56 leave 90.9 percent. So nearly all the loss of this sheet comes from its two outer faces.

## Holes as small as a wave {#sec:lum-pores}

An oxide such as Al₂O₃ is clear as one crystal, and one can buy it as the glass of a watch: this is sapphire. The same oxide as a cup or a plate is white. The plate is a *ceramic*, a solid of many small grains that were made to grow together by heat. Where do its faces come from?

Not from the borders between the grains. There the light goes from oxide to oxide, and the index hardly changes. Two grains of Al₂O₃ that are turned against each other differ by at most 0.008. The share thrown back is then 5 parts in a million. It is the *pores*, small holes full of gas that were left between the grains. At a pore the index steps from 1.77 to 1 and back.

How much harm does a pore do? That depends on its size, compared with the wavelength (@fig:lum-pore).

::: figure fig:lum-pore {fig=m3-09-pore-size-and-colour width=1}
Computed: light of three colours that goes straight through a plate of Al₂O₃ 1 mm thick. One thousandth of the plate is pores. Only the size of the pores changes from left to right.
:::

The plate in the drawing has always the same amount of empty space, one part in a thousand. When the pores are 5 µm wide, they are few, and half of the light goes straight through. Cut the same space into holes of 400 nm, and less than a thousandth is left. Cut it still finer, into holes of 20 nm, and the plate is clear, for 97 percent of the light passes them. (The two outer faces are left out in these numbers.)

So the worst size is about the wavelength of the light itself. A hole that is much smaller than the wave is hardly noticed: the wave feels only the mean of oxide and hole. Between the two, at about 50 nm, the plate does one more trick. It scatters blue light more than red, as the air of the sky does (@sec:cfl-the-sky). It looks bluish from the side and yellowish against a lamp.

This tells the maker of a clear ceramic what to do. The pores must go, down to less than one part in ten thousand, or they must be far smaller than the wavelength. It can be done. In one study, plates 2 mm thick of an oxide with some nitrogen, called AlON, came out of four mixtures. The best had nearly no pores. At its best wavelength, in the infrared, it let 87 percent of the light through. The worst never got above 61 percent, and small pores were left at the borders of its grains [@yang2022alon]. A scale could not tell the four apart. Their densities were 3.69 to 3.70 g/cm³. The eye could.

::: figure fig:lum-ceramic {fig=m3-09-ceramic-without-pores width=1}
Two plates of one oxide. Left with pores, right without. The grains are the same, and their borders are drawn as thin lines, for the light does not notice them.
:::

White can also be a job. A wall paint must hide what is under it with a thin layer. It uses grains with the largest possible step in the index, about as wide as half a wavelength. This story is told in E1 (@sec:glu-white).

## Four reasons for a look {#sec:lum-four}

Now we can sort. When you see a solid, ask two questions. *Do its electrons take the light?* And *how many faces are in the way?*

::: figure fig:lum-four {fig=m3-09-four-reasons-for-a-look width=1}
Four looks and their reasons: what the electrons do, how many faces there are, and one example for each.
:::

- *Clear.* The gap is wider than 3.1 eV, so no visible photon can lift an electron. And there are few faces.
- *White.* The gap is as wide, but the light meets many faces.
- *Coloured.* Some photons are taken. The gap may be smaller than 3.1 eV, or single ions in the solid have steps of their own (@sec:mse-row).
- *A mirror.* Free electrons follow the light and throw it back. This is the metal, and @sec:lum-mirror-edge shows how it works.

The first two differ only in the *build*, and the last two in the *electrons*. This is a useful line. Build can be changed with a liquid, with pressure or with heat, and the substance stays. To change the electrons, you must change the substance.

One more rule follows. A coloured crystal gets paler as a fine powder. The light turns back after a short way, so it has less time to lose its colour to the electrons. Blue crystals of copper sulfate give a powder of a light blue.

::: check chk:lum-frost
::: figure fig:lum-check-frost {fig=m3-09-check-frost-and-ice width=1}
Three layers on a dark plate: a smooth sheet of ice, the same ice as small grains with air, and the same grains with water between them.
:::

1. Which layer looks white from above, and which ones look dark? The index of ice is 1.31.
2. How much does a face between ice and water throw back? Compare it with a face between ice and air.
3. Snow that starts to melt gets grey and glassy. Why?
4. Name two ways to make a white ceramic plate clearer, without a new substance.
:::
