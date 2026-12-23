---
title: Turn and mirror
---

Two files arrive, and both say "alanine". In both files the bond lengths are the same, the angles are the same, and each pair of atoms has the same distance. Yet one of them is the alanine of your body, and the other one is its mirror image. How do you find out from the numbers which is which?

You could draw both and turn one of them in your head. This works on a good day. In this section you learn to turn a molecule on paper with a small table, and then you find one number whose sign tells a turn from a mirror.

## Where do the unit arrows go? {#sec:vec-turn}

Turn a sheet of paper on the table by 30°. Every point of it moves, and each one moves in another way. That sounds like much work. But a place is a sum of steps: $x$ times the unit arrow to the right, plus $y$ times the unit arrow up. When the whole sheet turns, the two unit arrows turn, and the numbers of steps stay the same. So you only need to know where the *two unit arrows* go.

::: derivation der:vec-rotation (The table of a turn) {lean="none: two tips read from the drawing, and one addition"}
Turn by the angle $\varphi$ against the clock about the zero. Look at @fig:vec-rotation-table.

1. *The first unit arrow,* (1, 0), keeps the length 1 and now makes the angle $\varphi$ with the first axis. Its tip is at $(\cos\varphi, \sin\varphi)$.
2. *The second unit arrow,* (0, 1), stays at a right angle to the first one. Its tip is at $(-\sin\varphi, \cos\varphi)$.
3. *Any place.* Take $x$ times the first new arrow and $y$ times the second one, and add by components:
$$ x' = x\cos\varphi - y\sin\varphi, \qquad y' = x\sin\varphi + y\cos\varphi. $$ {#eq:vec-turn}

Write the four numbers in a square, one *column* for each unit arrow. Each *line* of the square then gives one new coordinate: the first number of the line times $x$, plus the second number times $y$.

$$ \begin{pmatrix} \cos\varphi & -\sin\varphi \\ \sin\varphi & \cos\varphi \end{pmatrix}. $$ {#eq:vec-turn-table}
:::

::: figure fig:vec-rotation-table {fig=f1-08-rotation-table width=1}
A turn by 30°. Each column of the table is the place where one unit arrow lands.
:::

You never have to learn this table by heart. Ask where the first unit arrow goes, and write the answer into the first column. Then do the same for the second one. And test it with an angle that you know. For 90° the table must send (1, 0) to (0, 1), and it does.

In space there is a third unit arrow, and the table gets a third column and a third line. In a turn about the third axis this arrow stays where it is. So the third column is (0, 0, 1), and the third coordinate of every atom stays the same. A turn about another axis has other columns, but the idea is the same: three columns say where three arrows go.

::: example ex:vec-turn-ammonia (Ammonia by 120°)
Put the third axis upright through the nitrogen, and ammonia has the hydrogen atoms at

- H1: (−0.9377, 0, −0.3816),
- H2: (0.4689, −0.8121, −0.3816),
- H3: (0.4689, 0.8121, −0.3816).

Turn by 120° about the upright axis. The table has $\cos 120° = -0.5$ and $\sin 120° = 0.86603$. For H1 we get
$$ x' = (-\qty{0.9377}{})(-\qty{0.5}{}) - 0 = \qty{0.4689}{}, \qquad y' = (-\qty{0.9377}{})(\qty{0.86603}{}) + 0 = -\qty{0.8121}{}. $$
This is the old place of H2. In the same way H2 comes to the place of H3, and H3 to the place of H1. The nitrogen at zero does not move. @fig:vec-turn-120 has the picture.
:::

::: figure fig:vec-turn-120 {fig=f1-08-turn-120 width=1}
Ammonia from above, before and after a turn by 120°. Without the numbers on the atoms you could not tell the two pictures apart.
:::

A turn that you cannot see afterwards is a *symmetry* of the molecule. Ice has such moves too. The line of the file that we left out at the opening is a short name for a list of 24 of them. With this list one oxygen atom gives all the others.

## What a turn does not change {#sec:vec-keeps}

A model on the table keeps its bonds when you turn it. The table must know this as well. Take the squares of the two lines of @eq:vec-turn and add them. The two mixed terms cancel, and $\cos^2\varphi + \sin^2\varphi = 1$ does the rest:
$$ x'^2 + y'^2 = x^2 + y^2. $$
So every length stays. For two arrows the same steps give $x_1'x_2' + y_1'y_2' = x_1x_2 + y_1y_2$, so every scalar product stays, and with it every angle.

This is why the methods of this chapter work at all. A file of a molecule may come in any position. The numbers in it are different each time, and the distances and angles that you compute are the same.

## The mirror keeps them too {#sec:vec-mirror}

Now hold a mirror against the molecule. If it stands on the first two axes, the third coordinate changes its sign, and this is all:
$$ (x, y, z) \;\to\; (x, y, -z). $$
The third unit arrow goes to $(0, 0, -1)$, and the other two stay. This is a table with three columns like the table of a turn. It keeps all lengths, because the square of $-z$ is the square of $z$. It keeps all scalar products as well. So no distance and no angle in the world can tell you that somebody has used a mirror. This is the trouble with the two files.

Do you remember a number with a sign that changed from one side to the other? The triple product was one, in @sec:vec-volume.

::: derivation der:vec-hand (The sign that tells a turn from a mirror)
Take three arrows $\mathbf{a}$, $\mathbf{b}$, $\mathbf{c}$ that do not lie in one plane, and their triple product $T = \mathbf{a}\cdot(\mathbf{b}\times\mathbf{c})$. It is the same number as $(\mathbf{a}\times\mathbf{b})\cdot\mathbf{c}$ in @eq:vec-volume, for you may take any side of the box as its floor.

1. *The mirror.* Write $T$ with components. It is a sum of six products, and each of them has one first, one second and one third component, for example $a_1 b_2 c_3$. The mirror changes the sign of every third component. So each of the six products changes its sign once, and $T$ becomes $-T$.
2. *The turn.* The size of $T$ is the volume of the box on the three arrows. The box keeps its edges and its angles, so this size stays. Only the sign could change. But you can make the turn slowly, from 0° to the full angle. $T$ then changes without a jump. To come from $+V$ to $-V$ it would have to pass through zero, and it never does. So the sign stays.

A turn keeps the triple product. A mirror changes its sign.
:::

::: lean der:vec-hand
**A computer checked this.** Lean let four atoms move in any way, as long as nothing jumps and all six distances between them stay the same. It checked that $T$ is then the same number at every moment. If $T$ is not zero, no such motion brings the three arrows to their mirror images. It also checked that the mirror turns $T$ into $-T$ for any three arrows. That the molecule is stiff went in as it is. When one end of a molecule turns about a bond, distances change, and the statement says nothing.
:::

So the sign of $T$ is a property of the molecule and not of its position. A mirror image with another sign can never be reached by turning. @fig:vec-turn-and-mirror shows it with a mitten.

::: figure fig:vec-turn-and-mirror {fig=f1-08-turn-and-mirror width=1}
A mitten with three arrows, in this order: to the thumb, to the tip, and out of the palm toward you. The turn keeps the sign of the triple product, and the mirror changes it.
:::

You can test a table in the same way. Take its three columns as arrows and compute their triple product. For a turn it is $+1$, and for a mirror it is $-1$. For the table of @eq:vec-turn-table with its third column it is $\cos^2\varphi + \sin^2\varphi = 1$. When a program hands you a table and the triple product is $-1$, it has made the mirror image of your molecule.

## The two files {#sec:vec-two-files}

@fig:vec-mirror-molecules has both forms. We compute the sign for each of them.

::: example ex:vec-alanine (Which alanine is it?)
In alanine a carbon atom in the middle has four different neighbours: N, the C of $\ce{COOH}$, the C of $\ce{CH3}$, and H. We take the first three as arrows from the middle, in this order. The order is the ranking of @ex:han-rank-alanine. The places of the atoms in both files are calculated, not measured. From the first file the arrows are, in Å,
$$ \mathbf{a} = (-\qty{0.617}{}\text{,}\; -\qty{1.257}{}\text{,}\; \qty{0.483}{}), \quad \mathbf{b} = (\qty{1.497}{}\text{,}\; \qty{0.051}{}\text{,}\; \qty{0.337}{}), \quad \mathbf{c} = (-\qty{0.729}{}\text{,}\; \qty{1.187}{}\text{,}\; \qty{0.614}{}). $$

1. *The vector product.* $\mathbf{b}\times\mathbf{c} = (-0.369, -1.165, 1.814)$.
2. *The triple product.* $T = 0.227 + 1.464 + 0.876 = +2.57$, in $\text{Å}^3$.
3. *The second file.* All second coordinates have the other sign there. The size is the same, and $T = -2.57$.

*What does plus mean?* Try it with an easy case. Let the three arrows be the unit arrows in the order 1, 2, 3. Their triple product is $+1$. The fourth neighbour then points away from all three, to $(-1, -1, -1)$. Look at the centre from the opposite side, from $(1, 1, 1)$. You see the three tips go round *against* the clock. So plus is against the clock, with the smallest rank behind. This is the hand called *S*, and L-alanine, the one in proteins, has it. The first file is L-alanine.
:::

::: figure fig:vec-mirror-molecules {fig=f1-08-mirror-molecules width=1 interactive=hand-of-alanine}
The two forms of alanine with the three arrows. The triple product is +2.57 for the left one and −2.57 for the right one, in every position.
:::

Turn the molecules in the moving figure. The coordinates change with each step, and the number does not. A program that gives an *R* or an *S* to a molecule in space does nothing else. It ranks the four neighbours, takes three differences, and looks at one sign.

The peroxide of @sec:vec-twist-sign belongs here too. The number that gave the twist its sign was $\mathbf{a}\cdot(\mathbf{b}\times\mathbf{c})$, with the three arrows along the chain. It is a triple product. So a mirror turns +113.7° into −113.7°, and no turn of the whole molecule can do it. But there is an easier way from one form to the other: turn *one end* about the O-O bond. In alanine you would have to break a bond.

::: pitfall pit:vec-equal-atoms (Equal atoms have no order)
You take the three hydrogen atoms of ammonia as arrows from the nitrogen and get $T = -0.872$. A friend takes the same molecule and gets $+0.872$. Is ammonia a left and a right hand?

No. You counted the hydrogen atoms in a different order. Exchange two arrows, and the triple product changes its sign. The three H are equal, so nobody can say which order is the right one. The sign means something only when the three arrows end at atoms that you can tell apart.
:::

::: check chk:turn-and-mirror
1. Write the table of a turn by 180° in the plane. Where does the place (2, 1) go?
2. Somebody gives you the table with the columns (0, 1) and (1, 0). Where do the unit arrows go? Is it a turn?
3. A mirror changes the sign of $z$. A second mirror changes the sign of $y$. What have the two together done to a molecule: a turn, or a mirror image? Which rule for the sign do you need?
4. In a file of an amino acid all $x$ and all $y$ have the wrong sign. Is the molecule still the right one? And if all three coordinates have the wrong sign?
:::

A turn is a table of numbers that acts on an arrow and makes a new arrow. You have now used such tables for a turn and for a mirror. In Chapter 9 they get a name, and you will see that a reaction equation and the energy levels of a molecule are written in the same way.
