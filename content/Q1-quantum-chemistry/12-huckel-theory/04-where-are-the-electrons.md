---
title: Where are the electrons?
---

Until now you used the levels. Each level also has its function, a list with one number for each atom. In these lists stand the answers to two questions of every chemist. Where is the charge? And which bonds are short?

## The charge at an atom {#sec:huc-charge}

An electron in the function $\psi_j$ is at atom $r$ with the probability $c_{jr}^2$. You know this from Chapter 7: the squares add up to one, because the overlaps are zero here. Add up over all electrons, and you have the number of electrons at the atom:
$$ q_r = \sum_j n_j c_{jr}^2, $$ {#eq:huc-charge}
where $n_j$ is 0, 1 or 2, the number of electrons in level $j$. Each carbon atom brings one electron. So its charge is $1 - q_r$ in units of the elementary charge.

Do it for the allyl cation. The lowest function has the coefficients ½, $1/\sqrt 2$ and ½. Two electrons are in it, so the three atoms have 0.5, 1 and 0.5 electrons. The plus charge sits at the two *ends*, a half on each, and the middle atom has none. The two drawings of P1 with the plus sign on the left or on the right say the same, but you need both of them to see it (@sec:lew-two-drawings).

## The order of a bond {#sec:huc-bond-order}

For the bonds you do not square a number, you multiply two neighbours.

::: definition def:huc-bond-order (Bond order in the cloud) {lean="none: a sum of products of coefficients"}
For two neighbours $r$ and $s$ the *bond order* of the cloud is
$$ p_{rs} = \sum_j n_j c_{jr} c_{js}. $$ {#eq:huc-bond-order}
It is 1 for the second bond of ethene. The frame adds one more bond, which is not counted here.
:::

A product is positive if both atoms have the same sign in $\psi_j$. Then the electron binds them. If the signs are opposite, the electron pushes them apart, and the product is negative (@fig:huc-squares-of-numbers).

::: figure fig:huc-squares-of-numbers {fig=q1-12-squares-of-numbers width=1}
Butadiene with its two filled functions. Squares give the electrons at an atom, products give the bond. The second function has a sign change in the middle, and it takes away there a part of what the first one has built.
:::

For butadiene the filled functions have the coefficients (0.372, 0.602, 0.602, 0.372) and (0.602, 0.372, −0.372, −0.602). The outer bond gets $2(0.372 \cdot 0.602 + 0.602 \cdot 0.372) = 0.894$. The middle one gets $2(0.602^2 - 0.372^2) = 0.447$. So two bonds are nearly double, and the middle one is almost half a double bond. Nobody told the table where the double bonds are. It found them.

There is a test that costs one line. The cloud has the energy $\sum_r q_r\,\alpha + 2\sum p_{rs}\,\beta$, where the second sum runs over the bonds. For butadiene $2(0.894 + 0.447 + 0.894) = 4.47$, as it should be. For benzene all six bonds are equal, and $2 \cdot 6 \cdot p = 8$ gives $p = 0.667$ without a single coefficient.

@fig:huc-bonds-of-naphthalene has a molecule with four different bonds. In P1 you would draw three pictures for it, and two of the three have a double bond between C1 and C2. The model gives this bond the highest order. The measured lengths follow: 137.0 pm for this bond and 141 or 142 pm for the others [@nistgeometry2022].

::: figure fig:huc-bonds-of-naphthalene {fig=q1-12-bonds-of-naphthalene width=1}
Naphthalene. The thickness of a line grows with the bond order from the model, and the number beside it is the order. On the right the lengths that were measured, in picometres.
:::

## Blue azulene {#sec:huc-azulene}

Naphthalene is white and smells of old moth balls. Azulene has the same formula, $\ce{C10H8}$. It is also flat, it also has two rings and five double bonds. And it is dark blue. The one difference is where the bond in the middle sits: it cuts the ring of ten atoms into six and six, or into five and seven.

::: example ex:huc-azulene (Charges in azulene)
*How many electrons of the cloud does each atom of azulene have?*

*The matrix.* Ten atoms and eleven bonds. A computer finds ten levels. Five are filled: 2.310, 1.652, 1.356, 0.887 and 0.477. The sum is $10\alpha + 13.364\beta$. Naphthalene has 13.683.

*The charges.* @eq:huc-charge gives 1.173 electrons at C1 and C3, 1.047 at C2 and 1.027 at the two atoms in the middle. In the ring of seven it is 0.855 at C4 and C8, 0.986 at C5 and C7 and 0.870 at C6.

*Reading.* The five atoms of the small ring have together 0.45 electrons too many, and these are missing in the large ring. Both rings go a part of the way to the number six.
:::

In naphthalene the same sum gives exactly 1 for every atom (@fig:huc-charge-map-of-azulene). In the last section you will learn why, and you will see it without a computer.

::: figure fig:huc-charge-map-of-azulene {fig=q1-12-charge-map-of-azulene width=1}
Electrons of the cloud at each atom. In naphthalene every atom has one. In azulene the ring of five has more and the ring of seven less. Violet discs mean more than one electron and red ones less, and a larger disc is a larger difference.
:::

So azulene should have a plus end and a minus end, and it has. A molecule of only carbon and hydrogen has a dipole moment of 1.08 debye, more than half of that of water. Naphthalene has zero [@wikipediaazulene2026]. Now do not cheer too early. With the charges above and flat regular rings you compute 6.5 debye. The direction is right and the size is wrong by a factor of six. The model lets charge pile up at no cost, for its electrons do not push each other.

And the blue? Light lifts an electron from the highest filled level to the lowest empty one. The gap in the model is $1.236\beta$ for naphthalene and $0.878\beta$ for azulene. This helps, but it is not enough to go from the ultraviolet to the red end of the light. The larger part is in the *functions* (@fig:huc-why-azulene-is-blue).

::: figure fig:huc-why-azulene-is-blue {fig=q1-12-why-azulene-is-blue width=1}
The two border functions of naphthalene and of azulene, as squares: how much of the electron is at each atom. In naphthalene the two maps are the same. In azulene the empty function sits mainly where the filled one is nearly zero.
:::

After the light there is one electron in the lower function $h$ and one in the upper function $l$. How often are the two at the *same* atom, if their spins still make a pair? The model has an exact answer: with the probability $2\sum_r h_r^2 l_r^2$. For naphthalene this is 0.30, and for azulene it is 0.05. Two electrons at one atom push each other strongly. In azulene they have a way to keep apart, and so the state is cheap. A cheap state takes light of a long wave. Azulene takes the red out of white light, and blue comes back [@michl1976; @dunlop2023].

Notice what the model did here. It said nothing about the push, since it does not know it. But it gave the two functions, and with them *you* could say where the push is small. The numbers of Hückel are rough. His maps are much better.

::: check chk:huc-bond-order
1. @fig:huc-check-bond-order has a molecule with its bond orders. Which bond is the shortest, and which is the longest?
2. A flat molecule with six carbon atoms has the sum $6\alpha + 7.2\beta$ in its cloud. What do you get if you add the orders of all its bonds?
3. Take one electron out of benzene. What happens to the mean bond order?
4. What is the charge at each atom of the ring of five that has six electrons?
:::

::: figure fig:huc-check-bond-order {fig=q1-12-check-bond-order width=0.9}
For @chk:huc-bond-order. A chain of six carbon atoms with the bond orders of its cloud.
:::
