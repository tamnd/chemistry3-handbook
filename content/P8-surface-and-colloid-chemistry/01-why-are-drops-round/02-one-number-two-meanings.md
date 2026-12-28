---
title: One number, two meanings
---

In a table the tension of water stands as 72.0 mN/m. That is a force for each metre. A page further back it was 72.0 mJ/m², and that is an energy for each square metre. Is this one number or two? And if a surface has only a price, how can it pull at anything?

## A film that pulls {#sec:dro-a-film-that-pulls}

A frame of wire shows it. Three sides are fixed, and the fourth side is a thin wire that can slide. A film of soap solution fills the frame.

::: figure fig:dro-sliding-wire {fig=p8-01-sliding-wire width=1}
A soap film in a frame. The lower wire can slide. The film would like to be smaller and pulls the wire up. A small weight holds it in its place.
:::

Look at @fig:dro-sliding-wire. Without the weight the wire slides up, the film gets smaller and the wire arrives at the top. With a weight that is too large, the wire slides down until the film tears. With one certain weight the wire stays where you leave it. It does not matter whether the film is short or long at that moment.

The last sentence is the strange one. A spring pulls harder when it is longer. A film does not. We know the reason from @fig:dro-trade-places-at-the-edge: a larger film has more molecules at its edge, and the edge itself is the same as before.

Now let the wire go down by a small way $x$. The weight does the work $Fx$. The film has become larger, and this costs $\gamma$ for each square metre. How much area is new? The wire has the length $L$, so one face of the film grows by $Lx$. But a film has two faces.

::: figure fig:dro-film-has-two-faces {fig=p8-01-film-has-two-faces width=1}
The same film cut through and drawn much too thick. There is water between two edges, one in front and one at the back. Each edge pulls at the wire with its own share.
:::

Both faces of @fig:dro-film-has-two-faces grow, so the new area is $2Lx$. The film is thin for us, but for a molecule it is a wide sea. A film of 1 µm has room for about 3000 molecules of water from face to face. The two edges do not know of each other. (In Chapter 9 a film gets so thin that they do.)

The work of the weight pays for the area:

$$ Fx = \gamma\cdot 2Lx \qquad\text{so}\qquad F = 2\gamma L. $$ {#eq:dro-wire}

The way $x$ has dropped out. That is the same as saying that the force does not depend on the length of the film.

::: definition def:dro-surface-tension (Surface tension) {lean="none: a definition of a measured quantity"}
The surface tension $\gamma$ is the force with which one edge of a liquid pulls at a line, divided by the length of the line:
$$ \gamma = \frac{F}{L}. $$
The force lies in the surface and stands at a right angle to the line. A film has two edges, so it pulls with $2\gamma L$.
:::

This is the definition that P1 Chapter 14 has given. @def:dro-surface-energy looked like another one. @eq:dro-wire shows that they cannot differ for a liquid: if one is right, the other one follows from the work of the weight.

::: example ex:dro-wire (A wire on a film)
Water with sodium oleate, the soap of olive oil, has a tension of 25.0 mN/m [@maxwell1911]. A film of it hangs in a frame, and the wire is 10.0 cm long. Which mass holds the wire, if we count the mass of the wire too? What does it cost to pull the wire down by 5.0 mm?

*Force.* $F = 2\gamma L = 2\times\qty{0.0250}{N/m}\times\qty{0.100}{m} = \qty{5.00e-3}{N}$, or 5.00 mN.

*Mass.* $m = F/g = \qty{5.00e-3}{N}/(\qty{9.81}{m/s^2}) = \qty{5.10e-4}{kg}$. This is half a gram, the mass of a small paper clip.

*Work.* $Fx = \qty{5.00e-3}{N}\times\qty{5.0e-3}{m} = \qty{2.5e-5}{J}$.

*Second way.* The new area is $2\times\qty{0.100}{m}\times\qty{0.0050}{m} = \qty{1.0e-3}{m^2}$, ten square centimetres. At 25.0 mJ for each square metre it costs $\qty{2.5e-5}{J}$. The two agree, as they must.
:::

## Two units {#sec:dro-two-units}

::: figure fig:dro-two-units-one-number {fig=p8-01-two-units-one-number width=1}
One step of the wire, counted twice. On the left it is a force times a way. On the right it is an area times a price. Both squares have the same size.
:::

A joule is a newton times a metre. So a joule for each square metre is a newton for each metre:

$$ 1\,\frac{\mathrm{J}}{\mathrm{m^2}} = 1\,\frac{\mathrm{N\,m}}{\mathrm{m^2}} = 1\,\frac{\mathrm{N}}{\mathrm{m}}. $$ {#eq:dro-two-units}

The number 72.0 may carry either unit. Take the one that fits the question. For a drop, a fog or a film that grows, count joules for each square metre. For a wire, a tube or the leg of an insect that stands on water, count newtons for each metre of the line where the edge ends.

| You ask | Think of $\gamma$ as | You need |
| ------------------------------ | ------------------------------ | ------------------------------ |
| What does it cost to make this? | energy for each square metre | the new area |
| How strongly does it pull here? | force for each metre | the length of the line |
| Which way does it go by itself? | energy for each square metre | the area before and after |

Table: The same number for three kinds of question.

A warning about solids. In a liquid new molecules come up from the inside when the surface grows. In a solid they cannot. If you stretch the surface of a piece of metal, the same atoms stay there and stand further apart. So for a solid the price of a new surface and the pull of the old one can be two different numbers. In this volume the word tension is for liquids. For solids we say surface energy.

::: pitfall
Do not forget to count faces. A film in a frame and a soap bubble have two. A drop, a bubble of air in water and the top of a glass of water have one. This factor of 2 is the most common slip in the sums of this chapter.
:::

## Why does it pull sideways? {#sec:dro-why-sideways}

One thing may still trouble you. The missing neighbours of a molecule at the top are the ones *above* it. The tension pulls *along* the surface. How can a lack above make a pull to the side?

The trouble goes away if you do not ask about one molecule. Draw a line down through the liquid, and ask how the left half acts on the right half. There are two parts. Molecules that are a small way apart attract each other. Molecules that touch push each other away. Deep in the liquid these two are in balance. A push comes only from the nearest neighbours that touch, and it is about equally strong in all directions. The attraction reaches further. Near the top the molecules have lost the ones above, so they are pressed together less, and the push gets weaker in all directions. But to the left and to the right the attracting neighbours are nearly all still there. So close to the edge, in a layer of only a few molecules, attraction to the side wins over the push. The left half pulls the right half [@marchand2011].

So the lack is above, and the balance that it upsets is the one to the side. The pull sits in the last few layers of molecules. This is why a film of 1 µm pulls as strongly as the edge of a lake.

## A ladder of tensions {#sec:dro-ladder-of-tensions}

::: figure fig:dro-ladder-of-tensions {fig=p8-01-ladder-of-tensions width=1}
The tension of eight liquids. Each step to the right on the axis is a factor. Nitrogen at 77 K, oleate at the temperature of the old table, triolein at 20 °C, the others at 25 °C. Data from [@webbook2026], [@jasper1972] and [@maxwell1911].
:::

@fig:dro-ladder-of-tensions puts eight liquids on one line. They fall into groups, and each group has its own kind of bond.

At the bottom stands liquid nitrogen with 8.9 mN/m. Its molecules have only the weak force that all molecules have, and little of it. Then come the liquids that burn, and the oils, from 18 to 35. Triolein is the main fat of olive oil. Its molecule is more than fifty times as large as a molecule of water, and still its tension is only half as high. What counts is not how large a molecule is. It is how much energy sits in each square metre of its edge.

Water is far above them, at 72. No oil and no alcohol comes near. Each molecule of water is small and has up to four hydrogen bonds, so there are many bonds under each square metre.

Then there is a wide gap, and far to the right stands mercury with 485. (Mercury is a poison that harms the nerves [@atsdrmercury2024], so its number comes from a table here and never from a lab at home.) A metal is held together by electrons that belong to all atoms. There is no good side that an atom could keep in the liquid. This has nothing to do with the weight of mercury: carbon disulfide is denser than water, and its tension is only 32 mN/m [@maxwell1911].

What do you gain from the number 72? Compare it with things you know. One square metre of water surface costs 72 mJ. With this energy you can lift an apple of 100 g by 7 cm. That is not much. A surface becomes important only when there is a great deal of it, or when the thing beside it is small. How small? The next section asks a drop.

::: check chk:dro-number-two-units
1. A soap film is twice as long as another one in the same frame. Which of the two pulls the wire harder?
2. A ring of thin wire lies on water, and you lift it. A skin of water comes up with it, on the inside and on the outside of the wire. How many times $\gamma$ times the length of the ring do you have to pull?
3. Is a tension of 25 dyn/cm in an old book large or small? (1 dyn is $10^{-5}$ N.)
4. Which has the higher tension at the same temperature: a liquid with large molecules that hardly attract each other, or a liquid with small molecules that hold each other strongly? Which numbers would you look up?
:::
