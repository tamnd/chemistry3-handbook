---
title: Close, but not equal
---

The pencil on its tip falls, and it has no equal levels and no electrons to fill them. Let us be exact with it. It leaves its place, and still it is no case of the theorem.

## Flat, and still on a top {#sec:brk-top}

In the theorem the curve has a slope at the symmetrical shape. The pencil has none. If it stands *exactly* upright, it does not know where to go, and its curve is flat there. But the flat place is a top. The smallest push is enough, and then the slope grows with each step.

::: figure fig:brk-top-or-valley {fig=f7-12-top-or-valley width=1 interactive=top-or-valley}
Two surfaces with the same symmetry: each looks the same after any turn about its middle. In one the ball lies in a valley, in the other it stands on a top.
:::

So there are two ways to leave a symmetrical shape.

- *With a slope from the start.* Equal levels, unequally filled. This is the theorem, and symmetry tells you when it happens.
- *From a flat top.* All levels are single, and @prop:brk-flat-point holds. Symmetry says that the place is flat. It does not say if it is a valley or a top. You need numbers.

The next three cases are of the second kind, or could be. They can be taken for the first kind, because the result looks the same.

## Two levels that help each other {#sec:brk-help}

How does a flat valley become a top? Take a filled level and an empty one a little higher. Both are single. In the regular shape they have different rows, so they do not mix. Now shift the atoms by $q$. Moves are lost, and both levels may get the same row (@prop:brk-first-row-can-appear). From now on they mix, and the more so the larger $q$ is. Mixing pushes the lower one down (@eq:eig-levels).

::: derivation der:brk-two-levels (When the valley becomes a top) {lean="none: the two levels of a small matrix, and one approximation of a root"}
**Set it up.** The two levels lie at $-\Delta$ and $+\Delta$. The coupling grows with the shift and is $\lambda q$. The spring costs $\tfrac12kq^2$.

**The lower level.** With @eq:eig-levels the two levels are $\pm\sqrt{\Delta^2 + \lambda^2q^2}$. One electron in the lower one gives
$$ E(q) = \tfrac12kq^2 - \sqrt{\Delta^2 + \lambda^2q^2} . $$ {#eq:brk-help}

**Look at the start.** For small $q$ the root is about $\Delta + \dfrac{\lambda^2q^2}{2\Delta}$. So
$$ E(q) \approx -\Delta + \tfrac12\left(k - \frac{\lambda^2}{\Delta}\right)q^2 . $$

**Read it.** There is no term with $q$ to the first power: the curve is flat at the start, as it must be. The bracket is the spring that is left. The mixing makes it softer. If $\lambda^2 > k\Delta$, it is negative, and the valley has become a top.

**Where does the shape go then?** To $q^2 = \dfrac{\lambda^2}{k^2} - \dfrac{\Delta^2}{\lambda^2}$, on both sides. You find it when you set the slope of @eq:brk-help to zero.
:::

::: figure fig:brk-help {fig=f7-12-two-levels-that-help-each-other width=1 interactive=two-levels-that-help-each-other}
The energy of @eq:brk-help for three distances of the two levels, with $\lambda = 1$ and $k = 1$. Far apart: a valley. Nearer: the bottom gets flat. Nearer still: a top with a valley on each side.
:::

Bring the levels together until $\Delta = 0$. Then the root is $\lambda|q|$, and you have the corner of @fig:brk-spring back. So the theorem is the end of a road, and pairs of levels with a small distance lie beside this road. This is why the results look alike. Books call this case the *second-order* or *pseudo* effect of Jahn and Teller.

*The difference is in what you can foretell.* In the theorem the filling is enough. Here you need three numbers, $\Delta$, $\lambda$ and $k$, and symmetry gives none of them. In each molecule there is some empty level above, and you can always tell a story with it [@ceulemans2023]. Without numbers it is only a story.

## Four carbon atoms, and six {#sec:brk-square}

The ring $\ce{C4H4}$ is not a square. It is a rectangle, with two short bonds and two long ones [@wikipediacyclobutadiene2026].

::: figure fig:brk-rectangle {fig=f7-12-square-or-rectangle width=1 interactive=square-or-rectangle}
Four carbon atoms in a square, and the two rectangles that can come from it. The quarter turn carries one rectangle into the other.
:::

A square of four p clouds has one low level, a pair and one high level (@sec:cmb-square). Four electrons fill the low one, and two are left for the pair. *Now it looks like the theorem.* Is it?

::: misconception mis:brk-square-theorem (The square leaves its shape because of the theorem)
**The idea:** the square has a pair of equal levels with room for four electrons, and only two are in it. So it must leave its shape by the theorem of Jahn and Teller.

**What is true:** the theorem asks for equal *states* of all electrons together (@sec:brk-theorem). Two electrons in the pair of a square have no such states. Each of their states is single. We know of no study on this idea, so take it as an easy slip.
:::

You can check it with one product. Two electrons in the pair $\mathrm{E_g}$ of the square make the product $\mathrm{E_g} \times \mathrm{E_g}$. The characters of $\mathrm E$ for the five kinds of turns are 2, 0, −2, 0, 0, and their squares are 4, 0, 4, 0, 0. Take this apart: each of the four rows of one is in it once, and the pair is not in it, since $(8 + 0 - 8)/8 = 0$. So
$$ \mathrm{E_g} \times \mathrm{E_g} = \mathrm{A_{1g}} + \mathrm{A_{2g}} + \mathrm{B_{1g}} + \mathrm{B_{2g}} . $$
Four single rows. No move carries one of these states into another one, and nothing forces two of them to be equal. The square starts flat.

Compare the octahedron. There $\mathrm{E}\times\mathrm{E}$ is $\mathrm{A_1} + \mathrm{A_2} + \mathrm{E}$, with a pair in it. In a square the pair gives no pair. This is why a square is special.

*Why then does the ring leave the square?* The four states lie near each other, because they are the same two electrons in the same two levels. Only the way in which these two avoid each other makes a difference. So $\Delta$ is small, and two states help each other as in @der:brk-two-levels. The page that we read calls it an effect of the second order as well [@wikipediacyclobutadiene2026].

::: remark
The simplest rule for rings puts the two levels of the pair apart in proportion to $q$ and lets both electrons drop into the lower one. Then the energy has a corner, as in the theorem. This rule leaves out that two electrons push each other away. It gives the right end and the wrong reason.
:::

*And benzene?* Six p clouds on a hexagon make levels at $\alpha + 2\beta$, a pair at $\alpha + \beta$, a pair at $\alpha - \beta$ and one at $\alpha - 2\beta$ (@sec:cmb-six). Six electrons fill the lowest and the first pair. The pair is full, so there is no slope. The next level is $2|\beta|$ higher, and this is far. Benzene *could* fall into three short and three long bonds. The mixing helps a little, the bonds push back more, and the regular hexagon stays.

::: figure fig:brk-benzene {fig=f7-12-benzene-stays width=1}
The energy on the way from three double bonds to six equal ones and on to three double bonds at the other places, for a ring of six and for a ring of four. It is the simplest rule for rings with the same spring for each bond. We chose the spring, so that benzene stays. The rule does not foretell it.
:::

In the figure the ring of six has a round valley at the middle, and the ring of four has a corner. The corner is the fault of the simple rule from the remark. But the comparison is right: the distance to the next level decides.

## A crystal that loses its centre {#sec:brk-crystal}

The last example is not a molecule. Barium titanate, $\ce{BaTiO3}$, is a crystal of small cubes. Barium ions stand at the corners of a cube, oxygen ions at the middles of the faces and a titanium ion at the centre. Above about 120 °C the cell is a cube with an edge of 401 pm. Below this temperature one edge gets longer than the two others: at 25 °C they are 399, 399 and 404 pm [@wikipediabariumtitanate2026].

::: figure fig:brk-leans {fig=f7-12-crystal-that-leans width=1 interactive=crystal-that-leans}
A cell of barium titanate. The titanium ion moves out of the middle, toward one of its six oxygen neighbours. The shift is drawn larger than it is.
:::

The titanium ion no longer sits at the middle of the cell. The centre is lost, and with it the rule that forbids an electric moment (@sec:fbd-five). Each cell has one now, along the long edge.

*Is this the theorem?* Count the d electrons of titanium with four positive charges: none. Both shelves are empty. There is nothing that could be filled unequally. So it must be the second kind, a flat top. One possible reason is a mixing as in @der:brk-two-levels, between filled levels of oxygen and empty d levels of titanium. This chapter has no numbers that could test it.

*How many ways?* The place of the titanium ion had 48 moves. A shift toward one face leaves 8. So there are $48/8 = 6$ ways, one for each face (@prop:brk-number-of-ways). A crystal can choose one way in one region and another way in the next. What people do with such crystals belongs to a volume on materials, M2.

::: check chk:brk-close
1. What is the difference between the peak in @fig:brk-hat and the top in @fig:brk-top-or-valley, when you look at the slope right beside the middle?
2. The two levels of @der:brk-two-levels have $\Delta = 2$, $\lambda = 1$ and $k = 1$. Does the regular shape stay? And with $\Delta = 0.5$?
3. A ring of four carbon atoms loses one electron, and three are left. The pair then holds one. Does the theorem speak now?
4. In which way are a pencil on its tip and barium titanate alike? In which way is a copper ion different from both?
:::
