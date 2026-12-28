---
title: A gap has a colour
---

Warmth lifts an electron over the gap only now and then. Light does it in one stroke. One photon meets one electron, and either the photon has enough energy for the whole gap, or it goes on its way.

## The edge {#sec:mse-edge}

Send white light into a crystal of cadmium sulfide. Its gap is 2.42 eV. A blue photon of 2.8 eV has more than enough. It vanishes, and an electron and an electron hole are born. A red photon of 1.9 eV has too little. For this photon there is no seat to lift an electron to, because in the gap there are no levels. It passes as if nobody were there.

So the light is cut in two. All that is above the gap is stopped, and all that is below it goes through (@fig:mse-edge-step). Compare this with a dye. A dye takes *one bite* out of the light, because it has a few single levels. A band has levels without a break, so once the energy is enough, it is enough for all larger energies too.

::: definition def:mse-absorption-edge (Absorption edge) {concept=absorption-edge lean="none: a definition of a word, with nothing to prove"}
The **absorption edge** of a solid is the place in the spectrum where the absorption begins. Light with a longer wave passes, and light with a shorter wave is stopped.
:::

Where is the edge? A photon with the wavelength $\lambda$ has the energy $hc/\lambda$ (@eq:fla-packet). Put it equal to the gap, and take the numbers into the units that we use:

$$ \frac{\lambda}{\text{nm}} = \frac{1240}{E_\mathrm{g}/\text{eV}}. $$ {#eq:mse-edge}

::: figure fig:mse-edge-step {fig=m2-08-edge-in-the-spectrum width=1}
What a crystal of cadmium sulfide does with white light. Everything to the left of 512 nm is stopped. The step is drawn a little soft, and the colour of the square is computed from what is left.
:::

Now you can take out your prediction. For cadmium sulfide the edge lies at $1240/2.42 = 512$ nm. Violet, blue and the first part of green are gone. What is left is the rest of the green, the yellow, the orange and the red. To the eye this sum is *yellow*. If you wrote "blue, because it takes blue", you mixed up what the solid keeps and what it gives back. The eye gets the rest.

And a powder? The light runs through many small grains, is thrown back at their faces and comes out again. On its way it loses the same part. A powder without colour is white, as you know from salt and sugar, and a powder of cadmium sulfide is yellow.

## From colourless to black {#sec:mse-row}

::: example ex:mse-edges (Four stones, four edges)
*Where are the edges of diamond (5.47 eV), zinc blende (3.54 eV), gallium phosphide (2.22 eV) and silicon (1.12 eV), and what does the eye see?*

*Divide.* $1240/5.47 = 227$ nm, $1240/3.54 = 350$ nm, $1240/2.22 = 559$ nm and $1240/1.12 = 1107$ nm.

*Compare with the eye.* It sees from about 400 to 700 nm. The first two edges lie in the ultraviolet. No visible light is stopped, so diamond is colourless and a powder of zinc blende is white.

*Gallium phosphide.* The edge lies in the middle. Violet, blue and green are gone, and yellow, orange and red are left. We expect orange.

*Silicon.* The edge lies in the infrared. Every visible photon has more than 1.12 eV, and all are stopped. No visible light gets through.

*Back.* This is the row of @fig:mse-opening, and it was one number that changed: colourless, white, orange, grey. For infrared light with more than 1107 nm the silicon would be as clear as a window.
:::

Why is silicon grey and shiny, and not black like soot? A solid that takes light so strongly also throws a good part of it back at its smooth face, like a metal does. Grind it, and the shine is lost.

::: figure fig:mse-gaps {fig=m2-08-row-of-gaps width=1}
Ten gaps as bars, with the visible light as a coloured belt. A bar that ends below the belt stops all colours. A bar that ends above it stops none. The squares have the computed colours. Gaps from [@strehlow1973; @wikipediazincsulfide2026].
:::

| Solid | Gap, eV | Edge, nm | What people see |
| ------------------ | ------------ | ------------ | ------------------ |
| Ge | 0.665 | 1865 | grey, shiny |
| Si | 1.12 | 1107 | grey, shiny |
| CdSe | 1.72 | 721 | at the edge of red |
| GaP | 2.22 | 559 | orange |
| ZnTe | 2.25 | 551 | red |
| CdS | 2.42 | 512 | yellow |
| ZnSe | 2.67 | 464 | yellow |
| GaN | 3.39 | 366 | colourless |
| ZnS, zinc blende | 3.54 | 350 | white |
| C, diamond | 5.47 | 227 | colourless |
| NaCl | 8.97 | 138 | colourless |

The gaps and most of the colours stand side by side in one old table with more than a thousand entries [@strehlow1973]. Read the row from below to above. A gap that shrinks takes first the violet, then the blue, then the green. What is left goes from white over yellow, orange and red to black.

Now look for the colour that is *not* there. No gap makes a solid blue. For blue, the solid must let the short waves pass and stop the long ones. But a photon that is good enough to lift an electron cannot become too good. So when you see a blue or a violet crystal, something else is at work. The next section says what.

The rule has rough borders. Zinc telluride should be orange by its edge, and the table calls it red. In a thick piece the light goes a long way, and then even the weak foot of the step takes its part. So trust the rule to the next neighbour in the row, and not to the shade.

::: informal (When the two ends do not lie one above the other)
In silicon the top of the valence band and the bottom of the conduction band belong to *different* waves (@sec:rtb-reading). Light can hardly change the wave of an electron, so a photon needs the help of a shake of the crystal at the same moment. This happens seldom. The absorption then begins gently, and it takes a much larger energy until it is strong. Gallium phosphide is of this kind too [@wikipediagalliumphosphide2026]. This is one reason why its clear crystals look so mild beside the strong yellow of cadmium sulfide.
:::

## Mix two crystals {#sec:mse-mixed}

What if you need an orange, and no solid has the right gap? You can put two kinds of atoms on the same places. Cadmium sulfide and cadmium selenide have the same net. A crystal can hold sulfur on some of the places and selenium on the others, in any share. Painters use such crystals: with more selenium the colour goes from yellow over orange to red [@wikipediacadmiumpigments2026].

::: figure fig:mse-mixed {fig=m2-08-yellow-orange-red width=1}
Mixed crystals with sulfur (light) and selenium (dark) on the same places. The gap is taken on a straight line between the two ends, which is a model. The colours are computed from the edges.
:::

Here is the surprise. A mixed crystal has *one* edge, somewhere in the middle. It does not have the edge of the sulfide and the edge of the selenide side by side. The band belongs to the whole crystal, and each wave runs over many places and feels the mean of them. If you shake the two *powders* together, each grain keeps its own bands, and you get two edges.

The same warning holds here: these colours are for looking at. The compounds are poisonous, above all as dust, and paints with cadmium are not for children [@wikipediacadmiumpigments2026].

## Short bonds, wide gaps {#sec:mse-short-bonds}

Why has diamond such a wide gap and germanium a narrow one? They have the same net, the same number of electrons and the same kind of bond. The length differs. From the cell you get it with one line, because in this net the bond is a quarter of the long diagonal of the cube, $\tfrac{\sqrt3}{4}a$.

::: figure fig:mse-net-gap {fig=m2-08-gap-and-net width=1}
The gap against the length of the bond for eleven solids with the net of diamond. Dark: one element. Blue: an element of group 13 with one of group 15. Orange: one of group 12 with one of group 16. Gaps from [@strehlow1973; @wikipediazincsulfide2026], cells from [@wikipedialatticeconstant2026].
:::

Follow the dark points in @fig:mse-net-gap. Carbon has 154 pm and 5.47 eV, silicon 235 pm and 1.12 eV, germanium 245 pm and 0.665 eV, and grey tin 281 pm and nearly nothing. When the atoms are closer, the link between them is stronger. The orbitals that hold the atoms together go down, those that push them apart go up, and the stretch between them gets wider.

Now go straight up. Silicon, gallium phosphide and zinc blende have bonds of nearly the same length, 235 or 236 pm. Their gaps are 1.12, 2.22 and 3.54 eV. Here the length cannot be the reason. In silicon both atoms are equal. In gallium phosphide the phosphorus holds its electrons more firmly than the gallium, and in zinc blende the difference is larger still. The full band then sits mostly on one kind of atom and the empty band on the other, and to lift an electron you must take it from the atom that holds it firmly to the one that holds it loosely. You have met this chain in @exr:rtb-two-kinds.

So two dials set the gap: how short the bonds are, and how unlike the atoms.

Two of the blue points are compounds of arsenic, and these are known to cause cancer [@ntparsenic2021]. For you they are points in a graph.

::: check chk:mse-colour-of-gap
::: figure fig:mse-check-colour {fig=m2-08-check-colour-of-a-gap width=1}
The light that a solid with a gap of 2.0 eV lets pass.
:::

1. Where is the edge of the solid in @fig:mse-check-colour, and which colour do you expect?
2. A friend has a deep blue crystal and says: "It has a gap of 2.7 eV, because this is the energy of blue light." What is wrong?
3. Indium arsenide has the same net as gallium phosphide, with a longer bond. Is its gap larger or smaller? What does it look like?
4. A mixed crystal of germanium and silicon is grey, whatever the share. Why can you say this without a measurement?
:::
