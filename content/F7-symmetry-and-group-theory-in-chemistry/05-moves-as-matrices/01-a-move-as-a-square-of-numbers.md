---
title: A move as a square of numbers
---

Take a sheet of squared paper and draw your initials on it, somewhere away from the middle. Now turn the sheet by a third of a round. Each point of the ink has moved, and no two points have moved in the same way. To describe this you would think that you need a long list. You need four numbers.

## Ask three arrows {#sec:mtx-columns}

The reason is in how we say where a point is. "Three to the right and two up" means: go three times along the arrow $x$, which is one step to the right, and two times along the arrow $y$, which is one step up. When the sheet turns, the two arrows turn with everything else that is printed on it. The point is still three of the first and two of the second. So if you know where the two arrows have gone, you know where every point has gone.

::: figure fig:mtx-where-arrows {fig=f7-05-where-the-arrows-go width=1 interactive=where-the-arrows-go}
Two arrows before and after a turn. The tip of the arrow $x$ gives the first column, and the tip of the arrow $y$ gives the second. Turn them, and watch the four numbers.
:::

In space there is a third arrow, $z$, toward you when the sheet lies on the table and you look from above. Then the square has three columns.

::: derivation der:mtx-columns (The columns are the pictures of the arrows) {lean="none: a point is a sum of steps, and a stiff move keeps the steps"}
Let a move $R$ carry the arrows $x$, $y$ and $z$, each one step long, to three new arrows. A molecule and its moves have one point that stays, the middle, and there all arrows begin.

*Write the point as steps.* A point with the numbers $x$, $y$, $z$ is reached by $x$ steps along the first arrow, $y$ along the second and $z$ along the third.

*Do the move.* The move is stiff: it bends nothing and stretches nothing. So the picture of the point is reached by the *same* numbers of steps along the *new* arrows.

*Add up.* Let the new arrow $x$ have the numbers $a$, $d$, $g$, the new arrow $y$ the numbers $b$, $e$, $h$, and the new arrow $z$ the numbers $c$, $f$, $k$. Then the picture of the point is
$$ x\begin{pmatrix} a \\ d \\ g \end{pmatrix} + y\begin{pmatrix} b \\ e \\ h \end{pmatrix} + z\begin{pmatrix} c \\ f \\ k \end{pmatrix} = \begin{pmatrix} a & b & c \\ d & e & f \\ g & h & k \end{pmatrix}\begin{pmatrix} x \\ y \\ z \end{pmatrix} . $$
We write this square as $\mathsf{D}(R)$. Its first column is the picture of $x$, its second that of $y$, and its third that of $z$.
:::

Here is the whole craft of this section in one line: *do not remember a matrix, ask three arrows*. You ask "where do you go?", and you write each answer from top to bottom.

## Turns

::: example ex:mtx-turn-120 (The turn by 120°)
*The arrow $x$.* It points to the right and has the length 1. After a turn by 120° against the clock it points to the upper left. Its tip is at $\cos 120° = -\tfrac12$ to the right, which means one half to the left, and at $\sin 120° = \tfrac{\sqrt3}{2}$, about 0.866, upward. This is the first column.

*The arrow $y$.* It stands at 90° before and at 210° after the turn. Its tip is at $-\tfrac{\sqrt3}{2}$ and $-\tfrac12$. This is the second column.

*The arrow $z$.* It lies on the axis and stays. The third column is 0, 0, 1.
$$ \mathsf{D}(C_3) = \begin{pmatrix} -\tfrac12 & -\tfrac{\sqrt3}{2} & 0 \\ \tfrac{\sqrt3}{2} & -\tfrac12 & 0 \\ 0 & 0 & 1 \end{pmatrix} $$

*A test.* The hydrogen atom on place 1 of ammonia lies at (1, 0, 0), if we take its distance from the axis as one step and look only at the turn. Row on column gives $(-\tfrac12, \tfrac{\sqrt3}{2}, 0)$. This is a point at 120°, on place 2, where the atom has to go.
:::

There is nothing special about 120°. For a turn by any angle $\theta$ about $z$ the same questions give
$$ \mathsf{D} = \begin{pmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{pmatrix}, $$ {#eq:mtx-turn}
which is @der:vec-rotation of Volume F1 with a third arrow beside it. The minus stands at the upper right for a turn against the clock. If you forget where it stands, ask the arrow $y$: it falls to the left.

::: figure fig:mtx-any-angle {fig=f7-05-turn-any-angle width=1 interactive=turn-any-angle}
Ammonia from above, turned by some angle, with the matrix for $x$ and $y$ beside it. At 0°, 120° and 240° the picture is the old one again. Only at these angles is the turn a move of the molecule.
:::

A matrix does not know whether it belongs to a molecule. The four numbers for 40° are as good as those for 120°. Whether the thing looks the same afterwards is a question to the thing.

## Mirrors, and what is left

A mirror is even easier, if it stands on two of the arrows. The mirror $\sigma(xz)$ holds $x$ and $z$, which lie in it, and turns $y$ round. So its columns are (1, 0, 0), (0, −1, 0) and (0, 0, 1). You get the four moves of water in half a minute. The molecule lies in the plane of $y$ and $z$, with the axis $z$ through the oxygen atom.

::: figure fig:mtx-water-four {fig=f7-05-moves-of-water-as-matrices width=1}
The four moves of water as matrices. No arrow is carried to a place between the others. Each one stays or turns round, so there are numbers only on the diagonal.
:::

What if the mirror line stands at an angle? Let it make the angle $\varphi$ with the arrow $x$. The arrow $x$ lies at $\varphi$ on one side of the line, so its picture lies at $\varphi$ on the other side, at $2\varphi$. The arrow $y$ stands at 90°. Its picture is at $2\varphi - 90°$. The two columns are the tips of these:
$$ \begin{pmatrix} \cos 2\varphi & \sin 2\varphi \\ \sin 2\varphi & -\cos 2\varphi \end{pmatrix} . $$ {#eq:mtx-mirror}

::: figure fig:mtx-any-mirror {fig=f7-05-mirror-at-an-angle width=1 interactive=mirror-at-an-angle}
A mirror line at an angle, and the two arrows with their pictures. When the line turns by 10°, the pictures turn by 20°.
:::

With @eq:mtx-turn and @eq:mtx-mirror you can write all six moves of ammonia. The mirror $\sigma_1$ stands at 0°, $\sigma_2$ at 120° and $\sigma_3$ at 240°, as on the sheet of @lab:mtb-triangle-table.

::: figure fig:mtx-ammonia-six {fig=f7-05-moves-of-ammonia-as-matrices width=1}
The six moves of ammonia as matrices for the arrows $x$ and $y$. The arrow $z$ stays in all six, so its row and column are not printed.
:::

Look at the signs. In a turn the two numbers on the diagonal are equal, and the other two are opposite. In a mirror it is the other way round. So you can tell a turn from a mirror by one look at four numbers, and the question from the first page is answered. The numbers 0.8, −0.6, 0.6 and 0.8 are a turn. Both columns have the length 1, because $0.8^2 + 0.6^2 = 1$, so nothing gets longer or thinner. The arrow $x$ goes to (0.8, 0.6), which is 37° above the old one. The face leans to the left by 37° and is otherwise as before.

Two kinds of move are left, and three arrows settle them as well. The inversion turns each arrow round, so its matrix has −1 three times on the diagonal. The improper turn $S_4$ about $z$ is a quarter turn and then the mirror across the axis. The arrow $x$ goes to the place of $y$, $y$ goes to the place of $-x$, and $z$ is turned round:
$$ \mathsf{D}(S_4) = \begin{pmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & -1 \end{pmatrix} . $$

::: figure fig:mtx-s4 {fig=f7-05-arrows-in-space-under-s4 width=1 interactive=arrows-in-space-under-s4}
Methane and three arrows under $S_4$: first the quarter turn, then the mirror. After the first step the hydrogen atoms stand in the wrong corners of the cube, after the second one they fit.
:::

::: pitfall pit:mtx-row-column (The answer goes from top to bottom)
The slip: "The arrow $x$ goes to (0, 1), so I write 0, 1 into the first *row*." For a quarter turn this gives the rows (0, 1) and (−1, 0), and that is a turn with the clock. Rows and columns are easy to exchange, and for a mirror you do not notice it, because its matrix is the same when you fold it at the diagonal. So test each matrix with one arrow before you use it.
:::

::: figure fig:mtx-which-move {fig=f7-05-check-which-move-is-it width=1}
For the check: four matrices for $x$, $y$ and $z$.
:::

::: check chk:mtx-columns
1. Name the move that belongs to each matrix in @fig:mtx-which-move. Ask the three arrows.
2. Write the matrix of a half turn about the axis $x$. Where does the arrow $y$ go?
3. The rows of a matrix are (0.6, 0.8) and (0.8, −0.6). Turn or mirror? If it is a mirror, at which angle does its line stand?
4. A friend writes a matrix with the rows (1, 1) and (0, 1) and calls it a move of a molecule. Ask the arrow $y$. What do you tell the friend?
:::
