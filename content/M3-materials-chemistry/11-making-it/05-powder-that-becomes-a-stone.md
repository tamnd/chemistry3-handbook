---
title: Powder that becomes a stone
---

Alumina does not become liquid in a common furnace. And you cannot carve a cup out of a crystal for a few coins. So how did the cup of the first parcel get its form?

It was a powder. The powder was pressed into the form of a cup, and this body was so weak that a thumb could break it. Then it got hot, far below the point where it melts. It came out as a stone, smaller than it went in.

## Joined, and never melted {#sec:rte-no-melting}

::: definition def:rte-sintering (Sintering) {concept=sintering lean="none: a name for a process, with nothing to prove"}
**Sintering** is the process in which a heap of solid grains becomes one solid piece by heat or by pressure, without melting [@wikipediasintering2026].
:::

You know a case of it. Fresh snow is loose. Old snow in a deep heap grows together, and in the end it is the ice of a glacier. Nobody melted it. The weight of the snow above pressed it, and the grains joined.

::: figure fig:rte-sinter-bridges {fig=m3-11-sinter-bridges width=0.65}
Round grains of a metal powder that have grown together where they touched. The bridge between two grains is called a *neck*. Seen by a scanning electron microscope. Photograph: CarloBurkhardtHSPF, 2013, CC BY-SA 4.0.
:::

Look at the picture for a while. The grains are about 14 µm wide and still round, so nothing has flowed. But they do not only touch. Between each two there is a neck, about a third as wide as the grain, and a dark line in it shows where the two grains meet. And between three grains there is a gap with three corners. That is a pore.

## What pays for it {#sec:rte-what-pays}

Nobody glues the grains, and nobody melts them. So why do they not stay as they are?

A surface costs energy (@def:dro-surface-energy), and a powder is nearly all surface. How much is it? A round grain of the width $d$ has the surface $\pi d^2$ and the volume $\pi d^3/6$. Divide one by the other, and then by the density, to get the surface of each gram:
$$ s = \frac{6}{\rho\,d} . $$ {#eq:rte-surface}
Ten times finer means ten times more surface.

::: example ex:rte-drive (How much is there to win?)
*Given.* Alumina with 3.99 g/cm³ and 101.96 g/mol, once as round grains of 0.1 µm, once of 10 µm. Say that the surface costs 1 J/m², a round number that we chose. How much surface energy is in one mole?

*The fine powder.* $s = 6/(\qty{3.99e6}{g/m^3}\times\qty{1e-7}{m}) = \qty{15.0}{m^2/g}$. One mole has $15.0 \times 101.96 = \qty{1533}{m^2}$, the floor of six tennis courts. That costs 1.5 kJ.

*The coarse powder.* The grains are 100 times wider, so all is 100 times less: 0.15 m² for each gram and 15 J for each mole.

*Look back.* 1.5 kJ for each mole is little for a chemist. Most reactions give a hundred times as much. This is why sintering needs heat and patience: not because it goes uphill, but because the slope is so gentle and the atoms sit so firmly. For the coarse powder the slope is nearly flat.
:::

But the bill has a second side. When two grains join, their two surfaces are gone, and one border has come. A border costs something, too. It costs less than two surfaces, or nothing would join at all.

::: figure fig:rte-surface-goes {fig=m3-11-surface-goes-borders-come width=1}
Left: the energy of one mole of the fine powder while its surface is replaced by borders. Right: the same mole without pores, while its grains grow. Computed for round grains of 0.1 µm, with 1 J/m² for a surface and 0.5 J/m² for a border, both chosen.
:::

The left part of @fig:rte-surface-goes shows why a powder joins. The right part shows that the story does not end there. Even without any pore a solid of fine grains has energy to give away, for large grains have less border than small ones. So large grains eat small ones. This makes trouble in the last stage.

## Two ways for the atoms {#sec:rte-two-ways}

The neck needs atoms. From where? It makes a great difference.

*From the surface.* Atoms wander over the outside of the grains into the hollow of the neck. The neck gets thicker, and the powder becomes strong. But the centres of the two grains stay where they were. Nothing shrinks. The pores change their form, and they do not leave.

*From the border.* Atoms leave the border between the two grains and move out into the neck. Now something is missing between the grains, and they come nearer to each other. If this happens at all necks, the whole body shrinks, and the pores get filled.

::: figure fig:rte-two-grains {fig=m3-11-two-grains-one-neck interactive=rte-two-grains-one-neck width=1}
Two grains with a neck of the same width. Left: the atoms came over the surface, and the distance of the centres is the old one. Right: they came out of the border, and the centres are nearer. A model of round grains.
:::

So a body can be strong and still full of holes. For a filter you want just this. For the cup and still more for a clear plate you need the second way, and the art of the ceramist is to help the second way and to slow down the first one.

How much nearer? If the neck has the half width $x$ and the grain the radius $r$, each grain loses a flat cap of the height $h \approx x^2/(2r)$ when we simply cut it off. But the matter of the cap goes into the ring round the neck and makes it wider, so in truth half of the height is enough: $h \approx x^2/(4r)$. For $x = r/2$ this is a sixteenth of the radius. All lengths of the body get shorter by 6 percent.

## How much shorter? {#sec:rte-how-much-shorter}

You can compute the end without knowing one word about the atoms. The balance shows the same mass before and after.

::: derivation der:rte-shrink (From the density to the length) {lean="none: a balance of mass"}
1. Before, the body has the length $L_0$ and the density $\rho_0$, with all its pores counted in. Afterwards it has $L$ and $\rho$.
2. It shrinks equally in all directions, so each volume goes with the cube of the length. This is an assumption.
3. The mass is the same: $\rho_0 L_0^3 = \rho L^3$.
4. Divide and take the third root:
$$ \frac{L}{L_0} = \left(\frac{\rho_0}{\rho}\right)^{1/3} . $$ {#eq:rte-shrink}
5. *Test.* If the density stays, the length stays. If the density doubles, the length is 0.79 of the old one, and not a half.
:::

::: example ex:rte-shrink (The body of 73.0 mm)
*Given.* The pressed body of the first page is 73.0 mm long, and grains fill 55.6 percent of it. In the end all pores are gone. How long is it?

*Work it out.* $L = \qty{73.0}{mm}\times 0.556^{1/3} = \qty{73.0}{mm}\times 0.822 = \qty{60.0}{mm}$.

*Look back.* The guess of 73 mm forgets the pores. The guess of 67 mm sees them, and it does not trust so large a change. In a workshop this goes the other way round: somebody wants 60 mm and must press 73. If the powder was pressed a little less well that day, to 54 percent, the cup comes out as 59.4 mm. For a part that must fit into another one this can be too much. Such a part has to be ground at the end, and it is slow work to grind a solid that hardly anything scratches.
:::

## Three stages {#sec:rte-three-stages}

::: figure fig:rte-density-by-stages {fig=m3-11-density-by-stages width=1}
The density of a body while it sinters, and what its inside looks like. A model. The time axis has no numbers, because they depend on the powder and the heat.
:::

*First the necks.* Contacts become necks. The body gets strong soon, and it shrinks by a few percent only.

*Then the channels.* The pores are still one net of channels that leads to the outside. The channels get narrower. Most of the shrinking happens here.

*Last the bubbles.* At about nine tenths of the full density the channels close, and what is left are single pores, each by itself in the solid. They are the hard part. Such a pore can go only if atoms get to it, and they come easily along the borders. A pore that sits on a border gets smaller. A pore inside a grain has no road, and it stays.

And here the large grains make their trouble. When a border moves on, because one grain eats the other, it can run away from a pore. Then the pore lies inside a grain, for good. So a dense ceramic is the winner of a race: the pores must be gone before the borders run away. A small amount of a foreign oxide at the borders can hold them back, and many good ceramics have such a guest.

How good must it be? For a clear ceramic plate the pores have to be almost all gone, far less than one percent of the volume, because each one throws light aside [@wikipediatransparentceramics2026]. For a coffee cup nobody cares. In the cup of your kitchen a part of the powder even melts, and this melt runs between the grains and becomes a glass. That is a quicker way to close pores, and the price is a glass between all the grains.

## Finer is sooner {#sec:rte-finer-is-sooner}

You now have two reasons to take a fine powder: more energy to win, and shorter ways to go. How much do they give together?

::: derivation der:rte-scale (Two powders, one picture) {lean="none: an argument from scale with stated assumptions"}
1. Take two powders that look the same under two enlargements. All lengths in the second one are $\lambda$ times as large. Ask how much longer it needs to come to the same picture.
2. The volume that must be moved is $\lambda^3$ times as large.
3. The push comes from the curved surface of the neck. It goes with $1/r$ (@eq:crv-kelvin), and it is spread over a way that is $\lambda$ times as long. So the slope that drives each atom is $\lambda^{-2}$ times as large.
4. Let the atoms move *along the border*. The road is a thin sheet that has always the same thickness, some atoms. Its width is $\lambda$ times as large. So what flows in a second is $\lambda\times\lambda^{-2} = \lambda^{-1}$ times as large.
5. Time is volume divided by flow, $\lambda^3/\lambda^{-1} = \lambda^4$. For the size $d$ of the grains:
$$ t \propto d^{\,4} \quad\text{(atoms along the borders).} $$ {#eq:rte-scale}
6. If the atoms go *through the crystal*, the road is as broad as the neck in both directions, and it grows with $\lambda^2$. The same steps give $t \propto d^{\,3}$.
7. *Test.* The simple walk of an atom would give $d^2$. The rest comes from the push, which is weaker for large grains.
:::

We found this law by our own argument of scale. It holds only when the two powders do look the same and when one way of moving does the work.

::: figure fig:rte-grain-size {fig=m3-11-grain-size-and-time width=1}
Time for the same change against the size of the grains, in powers of ten. Both lines are set to one for grains of 1 µm. Computed from @eq:rte-scale.
:::

A powder of 0.5 µm needs a sixteenth of the time of a powder of 1 µm, if the borders are the road. A powder of 0.1 µm needs a ten-thousandth. Or it does the job at a lower heat, and then its grains also grow less.

Then why not always the finest powder? Because fine grains stick together in lumps. Inside a lump all is well, and between the lumps there are holes as large as the lumps themselves. The hole counts, and not the grain. A fine powder is also a danger for lungs, and as the dust of a metal it can explode. So people work with it in closed rooms and not at a kitchen table.

::: figure fig:rte-check-which-powder {fig=m3-11-check-which-powder width=1}
For the question below. Four pressed powders of the same oxide at one scale. Models.
:::

::: check chk:powder-that-becomes-a-stone
1. Put the four powders of @fig:rte-check-which-powder in order. Which one becomes dense first, and which ones keep large pores?
2. A body goes from 60 percent to 95 percent of the full density. By what factor is it shorter?
3. After some time in the heat a body is much stronger, and it is as long as before. Which way did the atoms take?
4. A powder of 2 µm is replaced by one of 0.5 µm. How many times sooner does it come to the same picture, if the atoms move along the borders?
:::
