---
title: Spinel, two kinds of places
---

Two red stones among the British crown jewels are no rubies but spinels [@wikipediaspinelgem2026]. You met the family in I2, where chromium and nickel voted for a place (@def:hmp-spinel). There the question was how one ion decides. Now look at the whole crystal. How can one formula fill a stack in two ways, and how do you see from outside which one it is?

## Count the holes {#sec:pvk-count-holes}

In a perovskite the big ion was a member of the stack. In spinel, $\ce{MgAl2O4}$, both metals are small. Only the oxide ions make the stack, the cubic one, and the metals sit in its holes.

The cell is a cube with the edge 808.36 pm [@cod9002044]. This is two stacks of oxide long in each direction, so it holds $8\cdot4 = 32$ oxide ions. For each ball there are two small holes and one large one (@der:hol-two-and-one). So count.

::: figure fig:pvk-one-eighth-one-half {fig=m2-13-one-eighth-one-half width=1}
The holes that the 32 oxide ions of one cell offer, and those that are filled. One box is one hole.
:::

| | Small holes | Large holes |
| -------------- | -----: | -----: |
| offered in the cell | 64 | 32 |
| filled | 8 | 16 |
| share | one eighth | one half |

Eight and sixteen ions for 32 oxide ions: this is AB₂O₄, eight times (@fig:pvk-one-eighth-one-half). Why are only so few of the holes filled? Because the charges are full. Mg²⁺ and two Al³⁺ bring $2+3+3 = 8$, and four oxide ions carry 8 away. No more ions can go in.

*Which* eighth and which half? This is the plan of spinel, and nobody sees it at first sight. Cut the cell into eight small cubes (@fig:pvk-spinel-in-eight-blocks). There are only two kinds of blocks, and they take turns like the fields of a chessboard. In one kind a small hole in the middle is filled, and its four oxide ions sit around it. In the other kind four large holes are filled, and metal and oxygen stand at the corners of a little cube.

::: figure fig:pvk-spinel-in-eight-blocks {fig=m2-13-spinel-in-eight-blocks width=1}
The cell of spinel as eight blocks of two kinds. Left: how they take turns. Middle: a block with one filled small hole. Right: a block with four filled large holes.
:::

Count again with the blocks. Four blocks of the first kind have one small place each in the middle. Four more small places stand at the corners and in the faces of the big cube, eight eighths and six halves. This makes eight. The other four blocks have four large places each, and this makes sixteen.

## The oxide ions can move a little {#sec:pvk-oxygen-moves}

In the stack of Chapter 3 no ball has a choice. In spinel the oxide ion has one. Look at one of them: its neighbours are one metal in a small hole and three in large holes. It can come nearer to the first and go away from the three, or the other way round. The plan of the crystal stays the same.

So the whole crystal has two numbers and not one. The first is the edge $a$. The second says where on the diagonal of the cube the oxide ion sits. It is called $u$.

::: derivation der:pvk-two-distances (Two distances from a and u) {lean="none: two lengths in a cube, by Pythagoras"}
**The places.** Count along the edges, in parts of $a$. Take the small place at $(\frac18,\frac18,\frac18)$. One of its oxide ions sits at $(u,u,u)$, a step further on the diagonal. A large place near it is at $(\frac12,\frac14,\frac14)$.

**To the small place.** The step is $u-\frac18$ along each of the three edges:
$$ d_4 = \sqrt3\left(u-\tfrac18\right)a . $$ {#eq:pvk-small}

**To the large place.** The step is $\frac12-u$ along one edge and $\frac14-u$ along the two others:
$$ d_6 = a\sqrt{\left(\tfrac12-u\right)^2+2\left(u-\tfrac14\right)^2} . $$ {#eq:pvk-large}

**The perfect stack.** For $u = \frac14$ they are $\frac{\sqrt3}{8}a$ and $\frac14a$. These are the holes of a stack with nothing pushed.

**Which way?** If $u$ grows, $d_4$ grows and $d_6$ shrinks. The small hole gets larger at the cost of the large one. At $u = 0.2625$ both distances are equal.
:::

::: example ex:pvk-spinel (Three crystals, two distances each)
*The question.* How large are the two kinds of places in spinel, in magnesium chromite and in magnetite?

*Spinel* has $a = 808.36$ pm and $u = 0.2617$ [@cod9002044]. So
$$ d_4 = \qty{1.7321}{}\cdot\qty{0.1367}{}\cdot\qty{808.36}{pm} = \qty{191.4}{pm} , $$
$$ d_6 = \qty{808.36}{pm}\cdot\sqrt{\qty{0.2383}{}^2+2\cdot\qty{0.0117}{}^2} = \qty{193.1}{pm} . $$

*The three of them.*

| Crystal | $a$, pm | $u$ | Small place, pm | Large place, pm |
| ------------------------ | -----: | -----: | -----: | -----: |
| $\ce{MgAl2O4}$ [@cod9002044] | 808.36 | 0.2617 | 191.4 | 193.1 |
| $\ce{MgCr2O4}$ [@cod1543900] | 832.88 | 0.2612 | 196.6 | 199.3 |
| $\ce{Fe3O4}$ [@cod9000926] | 839.58 | 0.2547 | 188.6 | 206.0 |

*Compare.* In a perfect stack with the edge of spinel the small place would have 175.0 pm. Magnesium needs $57+138 = 195$ pm there. So the oxide ions have moved out of its way, by 16 pm.

*What it says.* In magnetite the small place is the *smallest* of the three, though its cell is the largest. Something small must sit in it. You find out who it is in a moment.
:::

::: figure fig:pvk-oxygen-has-room {fig=m2-13-oxygen-has-room width=1}
Both distances against $u$, drawn for the edge of spinel. The broken line on the left is the perfect stack. The mark shows the measured crystal [@cod9002044].
:::

A warning about $u$. Some papers count from another corner of the cell and write 0.387 where we write 0.262. It is the same crystal. Before you compare two values of $u$, ask where the zero is.

## Normal, inverse and all between {#sec:pvk-normal-inverse}

A spinel has one small and two large places for each formula. There are three metal ions, A²⁺ and two B³⁺. Who sits where?

- *Normal:* A in the small place, both B in the large ones. Square brackets show the large places: $\ce{Mg[Al2]O4}$.
- *Inverse:* one B in the small place, A and the other B in the large ones. For magnetite this is $\ce{Fe^{3+}[Fe^{2+}Fe^{3+}]O4}$.
- *Between:* a part of the small places holds B. Let $x$ be this part. Then $x = 0$ is normal and $x = 1$ is inverse. If the ions were thrown in by chance, a third of all metal ions would be A, so one third of the small places would hold A, and $x = \frac23$.

Most real crystals lie between. In the spinel of our record $x = 0.22$ at room temperature. The same authors heated it and measured again, and at the highest temperature they found 0.35 [@cod9002044]. Heat brings disorder, as always, and it pushes toward two thirds.

Now to the number $u$. An A²⁺ ion is mostly larger than B³⁺. If it sits in the small place, it pushes the oxide ions away, and $u$ is large. If the smaller B³⁺ sits there, $u$ is small. So $u$ should tell the two orders apart (@fig:pvk-normal-to-inverse).

::: figure fig:pvk-normal-to-inverse {fig=m2-13-normal-to-inverse width=1}
The number $u$ of ten spinels, from a table of O'Neill and Navrotsky [@oneill1983]. The broken line at 0.2555 is the border that they give for spinels of A²⁺ and B³⁺.
:::

For eight of the ten the side of the line fits. Nickel ferrite and nickel aluminate stand on the wrong side: they are counted as inverse, and their $u$ is a little too large. So $u$ is a good hint and no proof. The proof needs a method that sees the ions themselves. X-rays do it badly for magnesium beside aluminium, since both ions have ten electrons.

And why is one spinel normal and the other inverse? In I2 you saw that the d electrons vote and that their vote often is not enough (@law:hmp-site-preference). Size votes, charge votes, and heat blurs the result. Nobody has one simple rule that is always right.

::: figure fig:pvk-check-write-the-filling {fig=m2-13-check-write-the-filling width=1}
For the check: three spinels. Fill in the empty fields.
:::

::: check chk:spinel-two-kinds-of-places
1. Fill in the table of @fig:pvk-check-write-the-filling: which ions sit in the small place, and which in the two large ones?
2. In a cell of a spinel all small and all large holes are filled by mistake in a drawing. Which formula would this be?
3. In magnetite the small place has 188.6 pm. Fe³⁺ with four neighbours has a radius of 49 pm, Fe²⁺ has 63 pm, and oxide 138 pm. Who sits there?
:::
