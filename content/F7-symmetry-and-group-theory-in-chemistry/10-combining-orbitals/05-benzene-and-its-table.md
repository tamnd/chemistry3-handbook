---
title: Benzene and its table
---

Benzene has six carbon atoms in a flat ring. On each of them stands a 2p cloud across the ring, plus above and minus below. The sum over the moves can sort these six clouds. But you need a table for it, the one of $\mathrm{D_{6h}}$, and it has twelve rows. You will build it in three steps, and you have seen each step before.

## Twelve rows from three {#sec:cmb-d6h}

Begin with $\mathrm{D_3}$: three turns about the main axis and three half turns across it. It has the numbers of ammonia (@sec:apt-same-numbers).

**Add a half turn.** Turn the hexagon by 180° about its main axis, $C_2$. This move can be exchanged with each of the six others: it does not matter which comes first. So each row of $\mathrm{D_3}$ gives two rows, one with $+1$ for the half turn and one with $-1$ (@sec:apt-double). The half turn makes new moves out of the old ones. A turn by 120° and a half turn are together a turn by 60°. An axis through two corners becomes one that goes between the corners. So 6 moves become 12, and 3 rows become 6.

| $\mathrm{D_6}$ | from | $E$ | $2C_6$ | $2C_3$ | $C_2$ | $3C_2'$ | $3C_2''$ |
| ---- | ------ | ---- | ---- | ---- | ---- | ---- | ---- |
| $\mathrm{A_1}$ | $\mathrm{A_1}$, + | 1 | 1 | 1 | 1 | 1 | 1 |
| $\mathrm{A_2}$ | $\mathrm{A_2}$, + | 1 | 1 | 1 | 1 | −1 | −1 |
| $\mathrm{B_1}$ | $\mathrm{A_1}$, − | 1 | −1 | 1 | −1 | 1 | −1 |
| $\mathrm{B_2}$ | $\mathrm{A_2}$, − | 1 | −1 | 1 | −1 | −1 | 1 |
| $\mathrm{E_1}$ | $\mathrm{E}$, − | 2 | 1 | −1 | −2 | 0 | 0 |
| $\mathrm{E_2}$ | $\mathrm{E}$, + | 2 | −1 | −1 | 2 | 0 | 0 |

The names follow the rule of Chapter 6. A row with one direction that changes its sign under the turn by 60° is a $\mathrm{B}$.

*Test two rows by hand.* Take $\mathrm{E_1}$ and $\mathrm{E_2}$, and count the moves: $2\cdot2 + 2\cdot1\cdot(-1) + 2\cdot(-1)(-1) + (-2)\cdot2 = 4 - 2 + 2 - 4 = 0$. They stand at right angles. The program has checked all the other pairs.

**Add the centre.** The inversion $i$ can be exchanged with each move too. So 12 moves become 24, and each row gives one with $\mathrm g$ and one with $\mathrm u$. In the second half of the table a row with $\mathrm g$ repeats its numbers, and a row with $\mathrm u$ repeats them with the other sign.

::: figure fig:cmb-d6h {fig=f7-10-d6h-from-smaller width=1}
The table of $\mathrm{D_{6h}}$ grows out of three rows. First a sign for the half turn, then a sign for the centre: $3 \cdot 2 \cdot 2 = 12$.
:::

The new names in the second half come from the old ones. The inversion after a half turn is a mirror across the axis of this turn. So $i\,C_2$ is $\sigma_\mathrm{h}$, the plane of the ring. $C_2'$ goes through two atoms, and $i\,C_2'$ is a mirror that goes *between* the atoms, $\sigma_\mathrm{d}$. The mirrors through the atoms are $\sigma_\mathrm{v}$, and they come from $C_2''$.

## Six clouds on six atoms {#sec:cmb-six}

::: example ex:cmb-benzene-six (The six combinations of benzene)
*Which atoms stay, and with which sign?* No turn about the main axis keeps an atom, except $E$. A half turn $C_2'$ keeps the two atoms on its axis, but it turns their clouds over: −2. The mirror $\sigma_\mathrm{h}$ keeps all six atoms and turns all clouds over: −6. A mirror $\sigma_\mathrm{v}$ keeps two atoms and their clouds: 2. All other moves give 0.

| $E$ | $2C_6$ | $2C_3$ | $C_2$ | $3C_2'$ | $3C_2''$ | $i$ | $2S_3$ | $2S_6$ | $\sigma_\mathrm h$ | $3\sigma_\mathrm d$ | $3\sigma_\mathrm v$ |
| ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- |
| 6 | 0 | 0 | 0 | −2 | 0 | 0 | 0 | 0 | −6 | 0 | 2 |

*Take it apart.* Only four columns count, with 1, 3, 1 and 3 moves. For $\mathrm{A_{2u}}$, which has 1, −1, −1, 1 there: $6 + 6 + 6 + 6 = 24$, so it is in the set once. A row that has $+2$ for $\sigma_\mathrm h$, like $\mathrm{E_{1u}}$ or $\mathrm{E_{2g}}$, gives $12 - 12 = 0$. In the end
$$ \mathrm{a_{2u}} + \mathrm{e_{1g}} + \mathrm{e_{2u}} + \mathrm{b_{2g}}, \qquad 1 + 2 + 2 + 1 = 6 . $$

*Draw them.* Start from the cloud on atom 1. The six turns about the main axis carry it round the ring, once to each atom. So write the characters of these six turns on the atoms:

| Row | atom 1 | 2 | 3 | 4 | 5 | 6 | changes of sign |
| ------ | ---- | ---- | ---- | ---- | ---- | ---- | ------ |
| $\mathrm{a_{2u}}$ | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| $\mathrm{e_{1g}}$ | 2 | 1 | −1 | −2 | −1 | 1 | 2 |
| | 0 | 1 | 1 | 0 | −1 | −1 | 2 |
| $\mathrm{e_{2u}}$ | 2 | −1 | −1 | 2 | −1 | −1 | 4 |
| | 0 | 1 | −1 | 0 | 1 | −1 | 4 |
| $\mathrm{b_{2g}}$ | 1 | −1 | 1 | −1 | 1 | −1 | 6 |

The second member of each pair is the partner at a right angle, which you find as for ammonia from the sum that starts at atom 2.
:::

::: figure fig:cmb-six-atoms {fig=f7-10-six-atoms-under-moves width=1 interactive=six-atoms-under-moves}
The hexagon under six of its twelve kinds of moves. Marked atoms stay where they are. If the cloud on such an atom is turned over, it counts as −1.
:::

*Why may you use only six of the 24 moves?* The other moves carry the cloud to the same six atoms again. For the four rows of this set they give the same pattern three times more. The six turns are enough to tell these four rows from each other. In a smaller box two rows can become one, and then the shortcut would mix them.

::: figure fig:cmb-six-combinations {fig=f7-10-six-combinations width=1 interactive=six-combinations}
The six combinations of benzene, with one colour for each sign of the upper side. The grey lines are the places where the sign changes. Beside each picture stands its level.
:::

## One, two, two, one {#sec:cmb-one-two-two-one}

The rows give the shapes, and now a rule from outside gives the energies. Hückel's rule in its simplest form counts only neighbours in the ring. In Q1 it stands with its reasons and its limits (@law:huc-matrix). A cloud has the energy $\alpha$ when it stands by itself, and $\beta$, a negative number, for each neighbour that swings with it. For atom $k$ the rule reads: the sum of the two neighbours is $x$ times the number of the atom itself, and the energy is $\alpha + x\beta$.

Try it. In (1, 1, 1, 1, 1, 1) each atom has two neighbours with 1, so $x = 2$. In (2, 1, −1, −2, −1, 1) atom 1 has 2, and its neighbours add up to $1 + 1 = 2$, so $x = 1$. Atom 2 has 1, and its neighbours give $2 - 1 = 1$, so $x = 1$ again. In (2, −1, −1, 2, −1, −1) atom 1 gives $-2 = -1\cdot2$, so $x = -1$. In the last row each atom sees two neighbours of the other sign, and $x = -2$.

::: figure fig:cmb-one-two-two-one {fig=f7-10-one-two-two-one width=1}
The levels of benzene. The more often the sign changes round the ring, the higher the level. Six electrons fill the lower three orbitals.
:::

You did not solve an equation with six unknown numbers. The symmetry had found the solutions already, and the rule only read off their energies. For a ring of six this works completely, because each row is in the set only once. If a row came twice, as $\mathrm{a_1}$ does in water, you would still have to mix two functions, but no more than two.

The six electrons sit at $\alpha + 2\beta$, twice, and at $\alpha + \beta$, four times. That is $6\alpha + 8\beta$. Three separate double bonds would have $6\alpha + 6\beta$. The difference of $2\beta$ is what the ring gains in this rule (@ex:huc-benzene).

## A ring of four {#sec:cmb-square}

Go back to the four drummers. In the opening they stood in a ring, and the three ways of beating two against two looked alike. Are they? In a tetrahedron they are, because a move carries each of the three into each other one. In a square they are not. There, + + − − and + − − + are carried into each other by a quarter turn, but + − + − is carried into its own opposite. No move leads from the first two to the third.

::: figure fig:cmb-square-of-four {fig=f7-10-square-of-four width=1}
Four clouds on a square: one, two and one. On a tetrahedron the same four signs give one and three.
:::

So the square gives $1 + 2 + 1$, with 0, 2, 2 and 4 changes of sign. The number of atoms is the same as in methane, and the levels are others. *It is the box that divides them.*

::: figure fig:cmb-check-ring {fig=f7-10-check-ring-of-five width=0.8}
For the check: a pattern on a hexagon and a pattern on a ring of five.
:::

::: check chk:cmb-benzene
1. To which row does the pattern on the hexagon in @fig:cmb-check-ring belong? What is its $x$?
2. Why can the number of changes of sign round a ring never be odd?
3. The set 6, 0, 0, 0, −2, 0, 0, 0, 0, −6, 0, 2 has $-6$ for $\sigma_\mathrm h$. Which six of the twelve rows can you strike out at once?
4. The pattern on the ring of five has one place where two equal signs meet. Can it be a combination of one single row with one direction?
:::
