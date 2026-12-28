---
title: Polyhedra that share
---

A stack with filled holes is one way to look at a crystal. There is a second one. Forget the balls, and draw around each metal ion the body that its neighbours make. The crystal becomes a building set of octahedra and tetrahedra.

## Corner, edge or face {#sec:hol-corner-edge-face}

An octahedron of oxide ions around titanium has six corners. In a crystal each oxide ion belongs to more than one titanium. So the octahedra must hang together somewhere. How can two of them do it?

There are only three ways (@fig:hol-corner-edge-face). They have one corner in common, or two and thus an edge, or three and thus a face.

::: figure fig:hol-corner-edge-face {fig=m2-04-corner-edge-face width=1}
Two octahedra in three ways. The unit is the distance from the middle of an octahedron to its corner. The two middles come closer: 2.00, 1.41 and 1.15.
:::

::: definition def:hol-linked-polyhedra (Linked polyhedra) {lean="none: a definition, with nothing to prove"}
In the picture of [[linked-polyhedra]] each ion of one kind is replaced by the body whose corners are its nearest neighbours. The crystal is described by the shape of the bodies and by what they share. **Linked polyhedra** say the same as the list of atoms, but the eye sees the frame at once.
:::

::: law law:hol-sharing (Sharing brings the middles closer) {lean="none: two right triangles, written out in the text below"}
Let the distance from the middle of an ideal octahedron to its corner be 1. Two octahedra that share one corner have their middles at most 2 apart. With a shared edge the distance is $\sqrt2 = 1.41$, with a shared face $\frac{2}{\sqrt3} = 1.15$. As parts of the first distance these are 1, 0.707 and 0.577.
:::

Where do the numbers come from? The edge of such an octahedron is $\sqrt2$. From the middle to the middle of an edge it is $\sqrt{1-\frac12} = 0.707$, and two octahedra with a common edge lie at twice this. The corners of a face are $\sqrt2/\sqrt3 = 0.816$ from the middle of the face. So the face is $\sqrt{1-\frac23} = 0.577$ from the middle, and again you take it twice.

You have already seen these numbers in the stacks. In the cubic stack the filled large holes of salt share edges. In the hexagonal one those in a column share faces. That was the difference between salt and nickel arsenide.

## Rutile in one sentence {#sec:hol-rutile}

Rutile is one form of titanium dioxide. The white powder in wall paint is often this. Its cell is a box with a square floor, 459.3 pm by 459.3 pm, and it is only 295.9 pm high [@cod9004141]. Titanium sits at the corners and in the middle. All four oxide ions of the cell come from a single number.

::: example ex:hol-rutile (Six distances from one number)
In rutile oxide sits at $(x,x,0)$, and the paper gives $x = 0.3051$. (Here $x$ is a place in the cell, as a share of the edge $a$. It is not the radius of a guest, as in @sec:hol-two-triangles.) How far is oxide from titanium?

*Titanium at the corner.* The distance is along the diagonal of the floor:
$$ \sqrt2\cdot\qty{0.3051}{}\cdot\qty{459.3}{pm} = \qty{198.2}{pm} . $$
There are two of these, on opposite sides.

*Titanium in the middle of the cell.* The differences are $(\frac12-x)\,a = 89.5$ pm twice and $\frac12c = 148.0$ pm:
$$ \sqrt{2\cdot\qty{89.5}{}^2+\qty{148.0}{}^2}\ \text{pm} = \qty{194.7}{pm} . $$
There are four of these.

*Check.* The sum of the radii is $60.5+136 = 196.5$ pm, and the mean of the six distances is 195.9 pm. The cell holds two units TiO₂, so the density is
$$ \frac{2\cdot\qty{79.87}{g/mol}}{\qty{6.022e23}{mol^{-1}}\cdot\qty{6.242e-23}{cm^3}} = \qty{4.25}{g/cm^3} . $$
:::

So titanium has an octahedron, a little bent. Now see what the octahedra share. Along the short edge of the cell they form a chain, and each octahedron shares two opposite edges with the next ones. Then each chain is joined to four other chains, by corners only (@fig:hol-rutile-chains).

::: figure fig:hol-rutile-chains {fig=m2-04-rutile-chains width=1 interactive=rutile-chains}
Rutile as linked octahedra. Left: one chain with shared edges. Middle: a chain with its four neighbours. Right: the crystal from above, where each chain is a square.
:::

That is the whole crystal in one sentence: *chains of octahedra with shared edges, joined at the corners*. Try to say it with coordinates, and you need a table.

## From sharing to the formula {#sec:hol-count-shares}

The picture gives the formula too. You count as in a cell, with shares. An ion that belongs to two octahedra counts half for each. If three octahedra meet in it, it counts one third.

::: example ex:hol-formula (Three formulas without a cell)
*Each corner belongs to two octahedra.* Then each octahedron owns $6\cdot\frac12 = 3$ of its corners, and the formula is MX₃. Rhenium trioxide is built like this [@cod1010031].

*Each corner belongs to three.* The octahedron owns $6\cdot\frac13 = 2$ corners. The formula is MX₂. In rutile you count: each oxide ion touches two octahedra of one chain and one of another. In a layer of cadmium iodide, where all octahedra lie flat side by side and share edges with six others, it is the same number.

*Each corner belongs to six.* It owns $6\cdot\frac16 = 1$. The formula is MX, and this is salt.

*Check with the charges.* Re⁶⁺ and 3 O²⁻, Ti⁴⁺ and 2 O²⁻, Na⁺ and Cl⁻. All sums are zero.
:::

::: figure fig:hol-count-the-shares {fig=m2-04-count-the-shares width=1}
From the sharing to the formula. Count for one corner how many octahedra meet in it.
:::

Look at rutile and cadmium iodide once more. They have the same formula MX₂, the same octahedra and the same share for each corner. And they are different crystals. The formula does not know what is shared, but only how often.

## The price of a face {#sec:hol-price-of-a-face}

In rutile each octahedron shares two of its twelve edges and no face. Is this chance?

Pauling's third rule says no. Two ions with the charge +4 repel each other, and a shared face brings them close. For bare charges the energy goes with one over the distance. Sharing an edge costs $1/0.707 = 1.41$ times as much as sharing a corner, and a face 1.73 times.

In kilojoules, with 195.9 pm from titanium to oxygen, one pair of charges +4 has 5670 kJ/mol with a shared corner, 8020 with an edge and 9830 with a face. Do not take these numbers as real energies. The oxide ions between them weaken the push, and the charges are not full. Take the *order*.

What do the crystals say? Among the linked pairs in 5000 oxides 63 percent share a corner, 27 percent an edge and only 10 percent a face [@george2020].

::: figure fig:hol-share-of-each-link {fig=m2-04-share-of-each-link width=1}
How the pairs of polyhedra in about 5000 oxides are linked [@george2020]. Counted for polyhedra with up to 8 corners only, faces are less than 2 percent.
:::

The rule holds as a trend. And there are crystals that pay the price. In corundum, Al₂O₃, pairs of octahedra share a face [@cod1000017]. Two thirds of the large holes in a hexagonal stack are filled, and no way of filling them avoids all the faces. But look at the distances. In ideal octahedra the two aluminium ions would be 221 pm apart. The record gives 265.5 pm. Both ions have moved away from the shared face, toward the free side. Three oxide ions are now at 186 pm and three at 197 pm.

A sapphire scratches nearly every other stone [@wikipediacorundum2026], and its octahedra share faces. So "less stable" in a rule is a comparison. It is not a verdict.

## One oxide, three buildings {#sec:hol-three-titanias}

Titanium dioxide has more than one structure. As minerals you find three: rutile, brookite [@cod9004137] and anatase [@cod9008213]. All are TiO₂. All are built of octahedra. In each of them an oxide ion belongs to three titanium ions.

::: figure fig:hol-three-titanias {fig=m2-04-three-titanias width=1}
One octahedron of each form with the neighbours that share an edge with it: two in rutile, three in brookite, four in anatase.
:::

| Form of TiO₂ | Shared edges of each octahedron | Nearest Ti to Ti, pm | Density, g/cm³ |
| ----------- | -----: | -----: | -----: |
| rutile | 2 | 296 | 4.25 |
| brookite | 3 | 295 and 306 | 4.13 |
| anatase | 4 | 304 | 3.89 |

The more edges are shared, the lower is the density. Is this a law? With three crystals nobody should say so. It is an observation, and it fits the idea that short distances between titanium ions must be paid for with room at another place.

Three buildings from the same stones have different properties, though a chemical analysis finds no difference. This is why this book asks "which structure?" as soon as somebody says "titanium dioxide".

::: figure fig:hol-check-what-formula {fig=m2-04-check-what-formula width=1}
For the check: two flat nets of squares. A metal ion sits in the middle of each square, an X at each corner.
:::

::: check chk:polyhedra-that-share
1. Two flat nets are drawn in @fig:hol-check-what-formula. Which formula has each of them?
2. Two ideal octahedra with 200 pm from the middle to the corner share a face. How far apart are their middles? What would you expect in a real crystal?
3. Describe rutile in one sentence, and get the formula from the sentence.
:::
