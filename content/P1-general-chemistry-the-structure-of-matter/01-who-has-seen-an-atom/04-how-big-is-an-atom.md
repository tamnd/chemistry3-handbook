---
title: How big is an atom?
---

You know now how many atoms are in a mole. You also have a piece of copper on the table, and a balance. That is enough to find the size of an atom of copper. No microscope is needed.

The idea is a school class. Suppose that 25 pupils stand in a hall of 50 m², and they stand evenly. Then each has a room of 2 m². You divide the whole room by the number of heads. It works without a look at any single pupil.

## Divide the block

::: derivation der:ato-room-of-an-atom (The room of one atom) {lean="none: one division, and the choice of a cube"}
Take one mole of an element as a solid. Let $M$ be its mass for one mole and $\rho$ its density.

1. The density is the mass for each cubic centimetre. So the volume of the mole is $M/\rho$.
2. In this volume there are $N_\mathrm{A}$ atoms, and they are all alike. Each has the same share of the volume:
$$ V_1 = \frac{M}{\rho N_\mathrm{A}}. $$ {#eq:ato-room}
3. Think of the share as a small cube. Its edge is $\sqrt[3]{V_1}$.

Check the units: grams per mole, divided by grams per cubic centimetre and by one per mole, leaves cubic centimetres.
:::

::: example ex:ato-copper (The room of a copper atom)
Copper has the density 8.96 g/cm³ [@pubchem2026], and one mole of it weighs 63.55 g [@ciaaw2026]. How large is the room of one atom?

$$ V_1 = \frac{M}{\rho N_\mathrm{A}} = \frac{\qty{63.55}{g/mol}}{\qty{8.96}{g/cm^3} \times \const[4]{N_A}} = \qty{1.178e-23}{cm^3}. $$

The edge of a cube with this volume is $\qty{2.28e-8}{cm}$. That is 0.228 nm, or 228 pm. A nanometre (nm) is a millionth of a millimetre, and a picometre (pm) is a thousandth of a nanometre.
:::

So a line of atoms one centimetre long has about 44 million of them. @fig:ato-room-of-an-atom shows what we did.

::: figure fig:ato-room-of-an-atom {fig=p1-01-room-of-an-atom width=1}
Cut each edge of a cubic centimetre of copper into 44 million equal parts. Each small cube is then the room of one atom. The two small pictures are enlarged so much that no part of the large cube could be drawn beside them to the same scale.
:::

Is that right? The distance between atoms in copper can be measured in a different way, with X-rays. Two neighbours stand 255.6 pm apart [@swanson1953a]. We have 228 pm, which is 11 percent less. The cause is our cube. Real atoms do not stand in square rows like boxes in a store. They lie like oranges on a market stall, each in the hollow between others, as in @fig:ato-boxes-and-oranges. Oranges in hollows fill the space better, so the same spheres need less room. The size is right, and the shape of the room is a makeshift.

::: figure fig:ato-boxes-and-oranges {fig=p1-01-boxes-and-oranges width=1}
Sixteen equal balls, stacked in two ways. In the hollows they need less height, because the gaps are smaller. In copper the next sheet also lies in the hollows of the one behind it. For balls that are 255.6 pm wide, the room of one is then as large as a cube with an edge of 228 pm.
:::

And what if you do not trust the value of $N_\mathrm{A}$? Then take the one that we found from Perrin's grains, 18 percent too large. The room comes out 15 percent too small. But the edge is a cube root, and it is only 5 percent too small. The size of an atom is hard to get badly wrong.

## Heavy is not large

One atom of gold weighs more than seven times as much as one of aluminium. How much larger is it? Guess, and then look at @fig:ato-mass-and-room.

::: figure fig:ato-mass-and-room {fig=p1-01-mass-and-room width=1}
Three metals. The bars show the mass of one mole, and the squares show one face of the room of an atom, all to one scale. The rooms come from the densities 2.70, 8.96 and 19.3 g/cm³ [@pubchem2026].
:::

It is not larger at all. The edge of the room is 255 pm for aluminium and 257 pm for gold. The heavy metal is dense because its atoms are heavy, and not because they are packed more closely. This holds in the whole periodic table: the heaviest atoms have more than 200 times the mass of the lightest, and all of them are a few tenths of a nanometre wide. Why does so much more mass bring so little more size? Keep the question. Chapter 8 of this volume takes it up.

## Back to the foil

Now the first question of the chapter has an answer. You began with 10 cm of foil and halved it. How many cuts, until the piece is as long as one atom? @fig:ato-halving-foil is a ruler that counts them.

::: figure fig:ato-halving-foil {fig=p1-01-halving-foil width=1 interactive=halve-the-foil}
Every cut is one step to the right, and a step is a half. The strip has 10 cm at the start. After 28 cuts it would be 0.37 nm long, after 29 cuts 0.19 nm, and that is less than the room of one atom of aluminium. On the web page you can make the cuts yourself.
:::

Twenty-eight cuts. The opening picture has eight of them. Many people guess thousands or millions. Halving is much faster than it feels, because each cut takes away half of all that is left.

What happens at the twenty-ninth? The piece would be shorter than one atom. An atom does have parts, and Chapter 4 of this volume opens it. But a part of an atom is not aluminium any more. The foil is over.

::: estimate est:ato-foil-layers (How many atoms thick is kitchen foil?)
Weigh a piece of foil. We suppose a square of 30 cm by 30 cm that weighs 4.0 g. Your foil may be a little thicker or thinner.

*The thickness.* The volume is $4.0/2.70 = 1.48$ cm³. Divide it by the area of 900 cm². The foil is $1.65\times10^{-3}$ cm thick, or 16.5 µm.

*The layers.* One room of aluminium is 255 pm, which is $2.55\times10^{-4}$ µm. So the foil has $16.5/(2.55\times10^{-4}) = 65{,}000$ atoms from one side to the other.

A balance and a ruler have counted atoms through a sheet of metal.
:::

## How thin can a thing be?

There is a second road to the same end, and people went along it long before Perrin. Do not cut the thing shorter, spread it thinner. If matter had no smallest pieces, you could spread it as thin as you want.

Gold can be beaten into astonishingly thin leaves. In 1857 Michael Faraday gave the numbers of the trade: 2000 leaves, each a square of $3\tfrac{3}{8}$ inches, weigh 384 grains together [@faraday1857]. That is 24.9 g on 14.7 m², enough to cover the floor of a small room. Divide by the density of gold, and each leaf is 88 nm thick. @fig:ato-gold-leaf counts the layers.

::: figure fig:ato-gold-leaf {fig=p1-01-gold-leaf width=1}
Gold leaf from the side. On the left the whole leaf of 88 nm, in stripes of ten layers. On the right one stripe, and each square is the room of one atom. In real gold each layer is shifted, so that its atoms lie in the hollows of the layer below.
:::

There are about 340 layers. This is thin, but the end is still far off. Oil goes further.

In 1774 Benjamin Franklin told what he had seen on a windy day at the pond of Clapham, now a part of London. He dropped a little oil on the rough water, "not more than a tea spoonful". The waves went flat at once around it, and the calm grew until it covered "perhaps half an acre", which was "as smooth as a looking-glass" [@franklin1774]. How thick the oil was he does not say. We can say it, because we know what to divide. A teaspoon holds about 5 mL, and half an acre is about 2000 m². So the oil lay
$$ \frac{5\times10^{-6}\ \text{m}^3}{2000\ \text{m}^2} = \qty{2.5e-9}{}\ \text{m} = \qty{2.5}{}\ \text{nm} $$
thick. That is as thick as ten atoms of gold. Molecules of oil have long chains, with about 18 atoms of carbon in a row, and such a chain is some 2 nm long. So the oil had spread until it was about one molecule thick, as in @fig:ato-oil-on-a-pond. The spoon, the edge of the calm and the evenness of the layer are all rough. The order of size is right, and it lay on a pond in 1774.

::: figure fig:ato-oil-on-a-pond {fig=p1-01-oil-on-a-pond width=1}
A teaspoon of oil on a pond. Half an acre is a round patch about 50 m wide. From the side the oil is one row of molecules. Each is drawn with one zigzag chain and a round end that holds on to the water. A real molecule of a kitchen oil has three such chains.
:::

::: remark rem:ato-oil-pond (Leave the pond in peace)
This is a story to calculate with, and not one to repeat. Oil does harm to a pond, because insects that take their air at the surface can no longer do so.
:::

## A drop of water

Water has a density too, so @eq:ato-room works for its molecules. One mole of water weighs 18.02 g and fills 18 cm³. The room of one molecule is $3.0\times10^{-23}$ cm³, and the edge is 0.31 nm.

::: example ex:ato-drop (The molecules in a drop)
A drop from a tap is about 0.050 mL. It weighs 0.050 g. How many molecules does it have?

$$ N = \frac{\qty{0.050}{g}}{\qty{18.02}{g/mol}} \times \const[4]{N_A} = \qty{1.67e21}{}. $$
:::

Nobody can feel a number like $1.67\times10^{21}$. Try it by size. @fig:ato-drop-to-molecule goes into the drop, and each picture shows a hundredth of the width of the one before.

::: figure fig:ato-drop-to-molecule {fig=p1-01-drop-to-molecule width=1}
Into a drop of water. Each window is a hundred times narrower than the one before. One of Perrin's grains lies in the water, so that you see something in the second and third window. The fourth window looks into the water beside the grain.
:::

Or do it the other way round and let the drop grow. When it is as large as the Earth, one of its molecules is 0.9 m wide.

Now look at your first prediction. A glass of water has 250 g. That is $8.4\times10^{24}$ molecules. The water of the Earth weighs $1.4\times10^{21}$ kg [@williams2024], nearly all of it in the oceans, and this fills $5.6\times10^{21}$ glasses. So there are 1500 times more molecules in one glass than glasses in the sea. Suppose that you could mark every molecule in a glass, pour it into the sea and wait until the oceans are well mixed. Any glass that you fill then, on any coast, has about 1500 of the marked ones in it.

::: pitfall pit:ato-no-edge (Where an atom ends)
We found the room that an atom takes among its neighbours. An atom has no skin at that distance. It is soft at the edge, and in other company the same atom takes a little more or less room. So "the size of an atom" always needs the words "measured how?". Two tables with different numbers can both be right.
:::

You have the number, the mass and the size. Your friend looks at the results and nods slowly. "It fits," she says. "But I asked you to *show* me one."

::: check chk:how-big-is-an-atom
1. Iron has the density 7.87 g/cm³, and one mole weighs 55.85 g. How large is the room of one atom, and what is its edge?
2. You halve a strip of 20 cm in place of 10 cm. How many more cuts do you need to reach one atom?
3. Why does a mistake of 10 percent in the density change the edge of the room by only about 3 percent?
4. A piece of kitchen foil is folded once. Does the room of an atom change? Does the thickness, counted in atoms?
5. "Gold is so dense because its atoms are pressed together more closely." What do the numbers say?
:::
