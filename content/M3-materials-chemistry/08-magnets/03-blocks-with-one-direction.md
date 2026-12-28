---
title: Blocks with one direction
---

Now there is a riddle. At room temperature the atoms of iron agree almost completely. So each nail in a box should be a strong magnet. It is not. A new nail lifts no other nail and does not care where north is. Where has the agreement gone?

## The price of a field outside {#sec:dom-price-of-a-field}

The answer came from Pierre Weiss in the years 1906 and 1907, long before anybody could see it [@wikipediamagneticdomain2026]. The agreement is there, but only within blocks. Each block has one direction, and its neighbour has another one. Over the whole nail the directions cancel.

::: definition def:dom-domain (Domain) {lean="none: a definition, with nothing to prove"}
A **domain** is a region of a crystal in which all moments point the same way. The thin layer in which the direction turns from one domain to the next is called a domain wall.
:::

Why should a crystal cut itself into blocks? Exchange would like one direction for all. But a piece of iron with one direction has a field around it, and a field in space is stored energy. Somebody must have paid for it.

::: figure fig:dom-one-block-or-four {fig=m3-08-one-block-or-four width=1}
The same crystal with one block, two blocks and four. With more blocks the field outside gets smaller, since it finds a short way back. The number of walls grows.
:::

Look at the first crystal in @fig:dom-one-block-or-four. Its field leaves at the top and comes back at the bottom, and it fills much space on its way. Cut the crystal into two blocks with opposite directions. The field that leaves one block can enter the next one at once. It does not go far, and little space is filled. With four blocks still less remains.

So the energy outside asks for many blocks. Each wall has a price too, because the moments in it do not point with their neighbours. The price of the walls asks for few. The crystal stops where one more wall costs as much as it saves.

::: example ex:dom-how-many-blocks (A cube of iron cuts itself)
*Question.* A cube of iron has an edge of 1 cm. Into how many slabs should it cut itself, and how thick is one?

*One block.* With one direction the field of a cube costs $\mu_0M_\mathrm{s}^2/6$ for each cubic metre. For iron with 2.15 T this is $\qty{6.1e5}{J/m^3}$, so 0.61 J for the cube.

*Many slabs.* With $n$ slabs the field reaches only as far as a slab is thick, so its energy falls about as $1/n$. A wall in iron costs $\qty{2.6e-3}{J/m^2}$ [@skomski2001], so a wall through the cube costs $\qty{2.6e-7}{J}$. Together, in joules:
$$ E(n) = \frac{\qty{0.61}{}}{n} + \qty{2.6e-7}{}\,n. $$

*The best number.* The two terms are equal at the lowest point, so $n = \sqrt{0.61/2.6\times10^{-7}} \approx 1500$. One slab is about 7 µm thick, and the energy has fallen from 0.61 J to less than one thousandth of a joule.

*Look back.* The rule with $1/n$ is rough, and real iron has cleverer patterns that hide their ends. But the size is right: domains are mostly 1 to 100 µm wide [@wikipediamagneticdomain2026].
:::

Here the two arms from the last section meet. Exchange has a short arm, so it rules inside the blocks. The field has a long arm, so it rules the pattern of the blocks. That is why both are right, each at its own scale.

## Inside a wall {#sec:dom-inside-a-wall}

What does the border between two blocks look like? You might draw one row of atoms that points up and the next that points down. Then each atom at the border would stand against a neighbour with the full price of exchange.

There is a cheaper way. Let the direction turn in many small steps, like a line of people in which each one looks a little farther to the right. If the turn of 180° is shared by $N$ steps, the price of one step falls as $1/N^2$. There are $N$ steps, so the sum falls as $1/N$. Ten times as many steps, a tenth of the price.

::: figure fig:dom-wall-between-blocks {fig=m3-08-wall-between-blocks width=1}
A wall between two domains. From left to right each moment turns by a small angle. The drawing has 13 atoms, a wall in iron has more than a hundred.
:::

Then why does the wall not become endless? Because of the crystal. In each crystal some directions are cheap for the moments and others are dear. An atom in the middle of the wall points along a dear one, and a wide wall has many of these atoms. Again one energy stands against another. In iron the directions differ only a little in price, and the wall is about 40 nm wide, some 150 atoms. In Nd₂Fe₁₄B one direction is much cheaper than all others, and the wall is only 4 nm wide [@skomski2001]. Keep this difference in mind. It will decide who gets the job.

## What a stroke does {#sec:dom-what-a-stroke-does}

Now bring a magnet near the nail. In its field the blocks that point the right way are cheaper than the others. So the walls move. The good blocks grow and the bad ones shrink. No atom changes its place. At a moving wall one atom after the other turns, and that is all.

::: figure fig:dom-field-moves-walls {fig=m3-08-field-moves-walls width=1 interactive=field-moves-walls}
A piece of iron in a field that gets stronger from left to right. The blocks along the field grow at the cost of the others.
:::

Soon most of the nail points one way. It has a north end and a south end of its own, and it lifts the next nail. This is the second nail of our opening. When the magnet is gone, the price of the field outside comes back. Now the walls move the other way, and the nail cuts itself into blocks again.

But it does not come back completely. A real crystal has faults, borders and foreign grains, and a wall likes to rest on them. When it rests on a grain, the wall is a little smaller there, and a smaller wall costs less. So some walls stay where the field has brought them. A nail that was stroked with a magnet, always in one direction, is a weak magnet afterwards. It remembers a little.

::: figure fig:dom-nail-before-and-after {fig=m3-08-nail-before-and-after width=1}
A nail in three states: new, on a magnet, and after it was taken away. In the last one the walls have stopped on foreign grains, and one direction leads by a little.
:::

Now the phenomenon has two halves, and the names of two kinds of materials follow from them. In a *soft* magnet the walls run back with ease, and it forgets. In a *hard* magnet they are held, and it remembers. Hard and soft do not mean here what a scratch would tell. The words are old: hardened steel does keep more than soft iron.

::: figure fig:dom-check-why-nothing {fig=m3-08-check-why-nothing width=1}
For the first question below. Two pieces of iron with their domains. The widths can be measured on the drawing.
:::

::: check chk:blocks-with-one-direction
1. In @fig:dom-check-why-nothing, which piece pulls nothing, and which one is a magnet? What share of its full strength has it?
2. A piece of iron with one direction is cut into smaller and smaller crumbs. The energy of the field falls with the volume, that of a wall with the area. Which one wins in the end, and what does it mean for the crumb?
3. Somebody says: "In a new nail the atoms point anywhere, and the magnet lines them up one by one." Which half of this is wrong?
:::
