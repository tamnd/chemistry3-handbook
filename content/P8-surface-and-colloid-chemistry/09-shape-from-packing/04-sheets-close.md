---
title: Sheets close
---

A sheet of paper lies flat and is content with its edge. A sheet of lipids is not. Along its edge the tails look into the water. What can a sheet do about it? It has no more molecules to put there. But it can do away with the edge altogether.

## Edge or bend {#sec:pck-edge-or-bend}

Think of a round disc of a bilayer in water (@fig:pck-disc-becomes-bag). It bends to a dish, the dish to a cup, the cup to a bag with a small mouth, and then the mouth closes. At the end there is no edge at all, and some water is caught inside. Such a closed bag is a **vesicle**.

::: figure fig:pck-disc-becomes-bag {fig=p8-09-disc-becomes-bag width=1}
Four moments: disc, dish, cup and bag, cut in the middle. The whole sheet keeps its number of molecules, although a cut shows more of them in one than in another. The edge, in orange, gets shorter, and the bend gets stronger.
:::

The bag has paid for this. Its sheet is bent everywhere, and a sheet does not like to be bent: outside, the heads are too far apart, and inside they are too close.

::: definition def:pck-bending-energy (Bending energy) {lean="none: a definition, with nothing to prove"}
A thin sheet is bent with the two curvatures $c_1$ and $c_2$, measured along two directions at a right angle. The **bending energy** of a piece with the area $A$ is
$$ E = \tfrac12\,\kappa_\mathrm{b}\,(c_1 + c_2)^2 A , $$ {#eq:pck-bending}
if the flat sheet is the one without any tension. The **bending stiffness** $\kappa_\mathrm{b}$ is an energy.
:::

For a common lipid the measured stiffness lies between 2.1 and $11\times10^{-20}$ J, and it depends on the way of measuring [@zabalaferrera2023]. That is 5 to 27 $k_\mathrm{B}T$. We take 20 $k_\mathrm{B}T$ as a round number.

::: example ex:pck-bag (What does a bag cost?)
*The question.* How much energy does it take to bend a sheet to a closed ball with the radius $r$?

*The way.* On a ball both curvatures are $1/r$, so $(c_1+c_2)^2 = 4/r^2$. The area is $4\pi r^2$. Together
$$ E = \tfrac12\,\kappa_\mathrm{b} \cdot \frac{4}{r^2} \cdot 4\pi r^2 = 8\pi\kappa_\mathrm{b} . $$
With 20 $k_\mathrm{B}T$ that is about 500 $k_\mathrm{B}T$.

*Look back.* The radius has gone away. *A small bag and a large one cost the same.* The small one is bent more, the large one has more sheet to bend (@rem:lip-size). A red cell pays no more than a bag that is a hundred times smaller.
:::

And the edge? It costs an energy for each nanometre, and we call it $\Lambda$. For a pure common lipid it was measured on holes that close, 40 pN with an error of 7 [@leomil2021]. A force of 40 pN is the same as $40\times10^{-21}$ J for each nanometre, so nearly 10 $k_\mathrm{B}T$ per nanometre.

::: theorem thm:pck-bag-or-disc (Bag or disc) {lean="none: a model with two energies, for a thin sheet with one stiffness"}
A flat disc with the radius $R$ has the edge energy $\Lambda$ for each length, and its sheet has the bending stiffness $\kappa_\mathrm{b}$. Let it bend evenly, as a piece of a ball, with the same area at all times. Then

- the closed bag has less energy than the disc if $R > R_1 = 4\kappa_\mathrm{b}/\Lambda$;
- between them stands a hill of energy as long as $R < 2R_1$. For a larger disc the way goes downhill from the beginning.

The bag has the radius $R/2$.
:::

::: derivation der:pck-bag-or-disc (One number for the way) {lean="none: algebra with the area of a cap"}
Take a disc that is bent to a piece of a ball with the radius $\varrho$. Its area stays $\pi R^2$. We follow the bend with the number $x = (R/2\varrho)^2$, which is 0 for the flat disc and 1 for the closed bag.

*The bend.* With $c_1 = c_2 = 1/\varrho$ it costs $\tfrac12\kappa_\mathrm{b}\,(4/\varrho^2)\,\pi R^2 = 8\pi\kappa_\mathrm{b}\,x$.

*The edge.* A piece of a ball with the area $2\pi\varrho h = \pi R^2$ has the height $h = R^2/2\varrho$. The square of the radius of its mouth is $2\varrho h - h^2 = R^2(1-x)$. So the edge costs $2\pi R\Lambda\sqrt{1-x}$.

*The sum* is
$$ E(x) = 8\pi\kappa_\mathrm{b}\,x + 2\pi R\Lambda\sqrt{1-x} . $$ {#eq:pck-disc-to-bag}
At $x=1$ it is $8\pi\kappa_\mathrm{b}$, and at $x=0$ it is $2\pi R\Lambda$. The bag is lower if $R\Lambda > 4\kappa_\mathrm{b}$. At the beginning the slope of $E$ is $8\pi\kappa_\mathrm{b} - \pi R\Lambda$. It goes uphill as long as $R\Lambda < 8\kappa_\mathrm{b}$. The area of the bag gives $4\pi r^2 = \pi R^2$, so $r = R/2$.
:::

Put in the numbers: $R_1 = 4 \times 20/9.7 = \qty{8.2}{nm}$. The smallest bag that pays has a radius of about 4 nm. *But the sheet itself is 4 nm thick!* Such a bag would have no inside. Here the picture of a thin sheet has come to its end, and the honest answer is: a bag can be nearly as small as you can draw it, and the price of the edge is not what forbids it. Lipids that are asked to make the smallest bags have their packing against them and not their edge.

::: figure fig:pck-edge-or-bend {fig=p8-09-edge-or-bend interactive=pck-edge-or-bend width=1}
Energy on the way from the disc to the bag, for three sizes. The middle disc would win but has to cross a hill. On the website you choose the size and the price of the edge.
:::

The hill matters, too. For a disc with the radius $R$ between $R_1$ and $2R_1$ it is $8\pi\kappa_\mathrm{b}(1-R/2R_1)^2$ high. At $R_1$ that is a quarter of 500, about 126 $k_\mathrm{B}T$, and no knock of the heat gets over it. *So a small sheet can stay open though the bag is better, and grows at its edge until the hill is gone.* A soap with one tail that sits in the edge makes $\Lambda$ smaller. Then even large sheets stay open.

## Bags, small and large {#sec:pck-bags}

::: example ex:pck-lipids (How many molecules are in a bag?)
*The question.* A bag has the outer radius 50 nm, and its sheet is 4 nm thick. Each lipid takes 0.65 nm² (our own round number). How many lipids are there?

*The way.* Outside there are $4\pi\,(50)^2 = \qty{31400}{nm^2}$ and inside $4\pi\,(46)^2 = \qty{26600}{nm^2}$. Divided by 0.65 that is 48,300 and 40,900, together about 89,000.

*Look back.* The two layers are not equal. The outer one has 18 percent more molecules. In a bag with the radius 12.5 nm the outer layer needs *twice* as many. There the lipids inside are squeezed and those outside are stretched, and a lipid with a small head likes to sit inside.
:::

::: figure fig:pck-size-of-bags {fig=p8-09-size-of-bags width=1}
Bags on a ladder of sizes, from 25 nm to a red cell, with the molecules in the outer layer for each one in the inner layer. The large ones do not notice that they are bent.
:::

How tight is a bag? Volume B1 has the filling times for a ball of 1 µm (@law:lip-filling), and they go with the radius. For our bag of 50 nm divide them by 20 (@fig:pck-leaky-or-tight). Water is inside after half a millisecond and urea after 0.4 s. Glucose needs 16 hours, and a sodium ion about four months.

::: figure fig:pck-leaky-or-tight {fig=p8-09-leaky-or-tight width=1}
What goes through the wall of a bag with a radius of 50 nm, and how long it takes until inside and outside are alike. The times come from the numbers of Volume B1.
:::

So a bag keeps salt and sugar apart from the water outside and lets water pass. This is why life could build on it. How cells use it is the matter of Volumes B1 and B10, and carriers for medicines belong to Volume B12.

::: check chk:pck-sheets
1. Why does a rod not close to a ring to get rid of its two ends? What would it cost? Is there a length at which it pays?
2. $\Lambda$ falls to a quarter because soap sits in the edge. What becomes of $R_1$?
3. Two bags with a radius of 30 nm run together to one. How much bending energy is won?
4. Why does the ball in @ex:pck-bag have the same price at each size, but the edge of a disc has not?
:::
