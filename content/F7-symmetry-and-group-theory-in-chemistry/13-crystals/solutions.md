---
title: Solutions
---

## Check yourself

::: answer chk:wlp-lattice
1. A is square, B is oblique, C is hexagonal, D is centred.
2. The shortest step leads from a white field to the next white field along the diagonal: $5\ \text{cm} \times 1.414 = 7.07$ cm. The way to the neighbour field changes black into white and is no step.
3. The first pair, with the number $1 \times 1 - 1 \times 0 = 1$. The second one has $\lvert -1 - 1\rvert = 2$ and misses every second point. The third one has $2 - 1 = 1$ and is good.
4. Both. The lattice is the set of steps, and where you lay its first point is your choice.
:::

::: answer chk:wlp-five
1. The turn by 45° fits one octagon, but it would put a small square where an octagon lies beside it. About A the largest turn is 90°, and about B it is 90° as well.
2. The sum for a turn is $2\cos\theta$ and never above 2. So this matrix is no turn. It pulls the plane longer in some direction.
3. In the very first one, "its shortest step has the length 1". We asked for it in @def:wlp-lattice: no step is shorter than some smallest length.
4. No. The turn by 72° is a move of the ring. The crystal has only the moves that bring all its molecules back.
:::

::: answer chk:wlp-names
1. A is $p2mm$, B is $p2$, and C is $p2gg$. In A the bricks stand exactly over each other. In B each row is moved by a third, which leaves only half turns. In C, called herringbone, each brick meets the next one at a right angle.
2. $p31m$.
3. A glide done twice is a pure push. A flake has an end, so no push brings it onto itself. The crystal goes on, at least in our thoughts.
4. $p1$, $p2$, $p3$, $p4$ and $p6$.
:::

::: answer chk:wlp-names-in-space
1. $P2_1/c$: points at the corners, class $2/m$ or $\mathrm{C_{2h}}$, and both the $2_1$ and the $c$ come with a push. $Fm\bar3m$: points at the corners and faces, class $m\bar3m$ or $\mathrm{O_h}$, and none of the three signs has a push. $P2_12_12_1$: points at the corners, class 222 or $\mathrm{D_2}$, and all three axes are screws.
2. One cell higher, and not turned. With $4_2$ you are two cells higher.
3. No. It has a centre.
4. A lattice allows no turn of order 5. A molecule with this group can sit in a crystal, but its axis is then no axis of the crystal.
5. Ten: turns of order 1, 2, 3, 4 and 6 without mirrors, and the same five with mirrors.
:::

::: answer chk:wlp-quasi
1. LSLLSLSL, and then LSLLSLSLLSLLS. They have 8 and 13 pieces, and 5 + 8 is 13.
2. The count is not enough. The ratio 500/309 is 1.618, but one can lay the same pieces in any order. Look for two S side by side or three L in a row, turn the rule round, and look again.
3. No. Sharp points show order that reaches far. Rings of six agree with a lattice, but by themselves they do not show that there is one.
4. The second one.
:::

## First steps

::: answer exr:wlp-find-steps
(a) Two arrows of 5.0 cm at a right angle. (b) 3.5 cm, and no. (c) 7.1 cm. (d) $p4mm$.
:::

::: solution exr:wlp-find-steps
(a) The dots make a net of squares, with a ring in the middle of each square. The shortest steps go from a dot to the next dot, along the sides of the squares.

(b) It is half of the diagonal: $\tfrac12 \times 5.0 \times 1.414 = 3.54$ cm. The arrow leads from a peak to a cup, so it puts a peak where a cup is. It is no step.

(c) The line runs along the diagonal of the squares. You see a wave: peak, cup, peak. From peak to peak it is 7.07 cm. This is a step of the lattice, $\mathbf a + \mathbf b$, but not a shortest one.

(d) A quarter turn about a peak fits, and there are mirrors through each peak. A quarter turn about a cup fits too, and mirrors go through it as well. So each centre of order 4 lies on a mirror line.
:::

::: answer exr:wlp-seven
(a) 1.247, no whole number. (b) 51.4°, 102.9° and 154.3°; the last pair has the sum 0.445. (c) 0.868; for all orders above 6.
:::

::: solution exr:wlp-seven
(a) $2\cos(51.43°) = 1.247$. For a turn that a lattice allows this must be a whole number (@eq:wlp-whole). So the painter is wrong.

(b) The angles are one, two and three times 51.43°. The sum of two arrows of length 1 has the length $2\cos(\varphi/2)$. This gives 1.802, 1.247 and 0.445. The last one is shorter than the shortest step.

(c) The difference has the length $2\sin(\varphi/2)$ with $\varphi = 51.43°$, which is 0.868. It is shorter than 1 when $\varphi$ is below 60°. So this simple picture throws out each order from 7 on. Only for order 5 we need the sum in place of the difference.
:::

::: answer exr:wlp-octagons
(a) Order 4, $p4mm$. (b) 24.1 cm. (c) 17 %. (d) The octagon has the turn, the floor has not.
:::

::: solution exr:wlp-octagons
(a) About the middle of an octagon and about the middle of a square there are quarter turns. Mirrors go through both.

(b) Two octagons share a side, so the distance of their middles is the width of an octagon. For a side of the length 1 this is $1 + \sqrt2 = 2.414$, because each slanting side covers $\tfrac12\sqrt2$ of the width. With 10 cm we get 24.1 cm.

(c) In each square cell of the lattice, 24.1 cm by 24.1 cm, lies one small square of 10 cm by 10 cm. The part is $1/2.414^2 = 0.172$.

(d) Right: each octagon fits after 45°. Wrong: a tile is not the pattern. After 45° about its middle the small squares would lie where octagons were.
:::

## With more thought

::: answer exr:wlp-six-patterns
(a) A 4, B 4, C 6, D 4, E 1, F 2. (b) A $p4mm$, B $p4gm$, C $p6mm$, D $p4$, E $cm$, F $p2mg$. (d) Only on E.
:::

::: solution exr:wlp-six-patterns
(a) and (b) *A*, round studs in a net of squares, has quarter turns and mirrors through each centre. *B* has bars that lie in turn level and upright. A quarter turn fits about the point where four bars meet, and no mirror goes through this point. So the key leads to $p4gm$. *C*, round studs in a hexagonal net, has the order 6 and mirrors. *D* has little windmills. They turn by 90°, but each mirror would turn their blades to the other side. *E*, angles that all point up, has mirrors from top to bottom and no turn. The angles of one row stand over the gaps of the row below, so there are glides between the mirrors. *F* has rows of slanting bars that lean to the right and to the left in turn. Half turns fit about the middle of each bar. Level mirrors lie between the rows, and glides run upright. The centres in the bars lie on no mirror.

(c) From above you see two level and two upright bars. From the front the level ones look like long low boxes, 3 mm high, and the upright ones like narrow ones, because you see their ends.

(d) All the others have a half turn, so they look the same when they lie upside down. On E the angles then point down.
:::

::: answer exr:wlp-two-colours
(a) $c2mm$. (b) $p2mm$. All moves are lost that lead from a red row to a white row. (c) It is two rows high and no longer slanting. (d) No.
:::

::: solution exr:wlp-two-colours
(a) This is the wall of the example.

(b) The upright mirrors through the middles of the bricks stay, and so do the level ones through the middles of the rows. The half turn about a point between two slanting neighbours exchanges red and white, so it is lost. Now each centre lies on a mirror line, and mirrors run in two directions: $p2mm$.

(c) Without colours the wall comes back one row higher and half a brick to the side. With colours you must go up two rows, and then you are straight above the start.

(d) In the row itself the mirror fits, because a red brick has a white one on each side. In the row below, the line runs through a joint with red on the one side and white on the other. The mirror exchanges them. So it does not fit.
:::

::: answer exr:wlp-matrix-six
(a) $\mathbf a \to \mathbf b$ and $\mathbf b \to \mathbf b - \mathbf a$. The columns are $(0, 1)$ and $(-1, 1)$. (b) 1, the same as $2\cos 60°$. (c) The half turn. (d) The quarter turn, in a square lattice.
:::

::: solution exr:wlp-matrix-six
(a) The arrow $\mathbf b$ lies at 60°, so it is the turned $\mathbf a$. The turned $\mathbf b$ lies at 120°. This is $\mathbf b - \mathbf a$: go along $\mathbf b$ and one step back along $\mathbf a$.
$$ M = \begin{pmatrix} 0 & -1 \\ 1 & 1 \end{pmatrix}. $$

(b) $0 + 1 = 1$, and $2\cos 60° = 1$. The matrix is not the one of @ex:wlp-whole-numbers-only, but the sum is the same.

(c) $M^2$ has the columns $(-1, 1)$ and $(-1, 0)$, and $M^3$ has the columns $(-1, 0)$ and $(0, -1)$. Each step is turned round: this is the half turn. Three times 60° is 180°, so you could have known it.

(d) It sends $\mathbf a$ to $\mathbf b$ and $\mathbf b$ to $-\mathbf a$. The sum is 0, so $\theta$ is 90°. The two steps are equally long and stand at right angles.
:::

::: answer exr:wlp-bricks-thousand
(a) About 3 mm. (b) About 17 steps, or 4 m. (c) The error is shared by all steps that lie between the two ends.
:::

::: solution exr:wlp-bricks-thousand
(a) A joint is about 1 cm wide, and its edge is rough. A guess of 3 mm for the place of one joint is fair.

(b) You read two joints. Together their error is about $3\ \text{mm} \times 1.4 = 4$ mm. One part in a thousand of 25 cm is 0.25 mm. So $N$ must be about $4/0.25$, which is 16 to 17, and the piece of wall is about 4 m long. This works only if the mason did not make the bricks longer and longer on the way.

(c) A grain of half a millimetre has about a million cells in a row. All of them share in the measurement, so the step is known very sharply, and the bright points are sharp as well. With ten cells each error weighs much more, and the points become wide.
:::

::: answer exr:wlp-count-long-short
(a) 34 pieces (21 L, 13 S), 55 (34 L, 21 S), 89 (55 L, 34 S). (b) From line 9 on. (c) 123 cm. (d) No.
:::

::: solution exr:wlp-count-long-short
(a) Each number is the sum of the two before it: 13 + 21 = 34, and so on. The number of L in one line is the number of all pieces in the line before.

(b) One part in a thousand of 1.618 is 0.0016. Line 8 has 21/13 = 1.6154, which is off by 0.0027. Line 9 has 34/21 = 1.6190, off by 0.0010. The later lines are nearer still.

(c) $55 \times 1.618 + 34 \times 1 = 123.0$ cm.

(d) There are no two S side by side, and no three L. So at first all looks good. Now turn the rule round. The pieces are LS, L, LS, LS, LS, L, LS, and they become LSLLLSL. Here are three L in a row. Three L cannot come, because the rule makes an L only from an L (with an S behind it) or from an S, and two S never stand side by side. So the row was false.
:::

::: answer exr:wlp-one-direction
(a) Along the axis; in the mirror plane; it turns each arrow round. (b) The arrow would have to lie along both axes. (c) $\mathrm{C}_1$, $\mathrm{C}_2$, $\mathrm{C}_3$, $\mathrm{C}_4$, $\mathrm{C}_6$, $\mathrm{C_s}$, $\mathrm{C_{2v}}$, $\mathrm{C_{3v}}$, $\mathrm{C_{4v}}$, $\mathrm{C_{6v}}$: ten. (d) No. $\mathrm{D_3}$ gives a voltage and allows no arrow.
:::

::: solution exr:wlp-one-direction
(a) A turn moves each arrow that does not lie along its axis. A mirror turns round the part of the arrow that stands across the plane. The inversion turns round all of it.

(b) An arrow cannot lie along two different lines. So all families with half turns across the main axis are out, and so are the groups of the cube and the tetrahedron.

(c) From the rest we strike those with a mirror across the axis, those with a centre, and $\mathrm{S_4}$, which carries the arrow to the other side. $\mathrm{C}_n$ and $\mathrm{C}_{n\mathrm{v}}$ are left, and $\mathrm{C_s}$ with an arrow in its mirror. In $\mathrm{C_1}$ any arrow is allowed.

(d) In the table 20 classes can give a voltage and 10 allow an arrow. Quartz has the class $\mathrm{D_3}$. It has no plus end at rest, but a press along one of the half-turn axes makes this direction special, and then an arrow can appear.
:::

::: answer exr:wlp-palace
(a) pg and pgg. (b) On colours, and on what counts as one pattern, for example. (c) See the solution. (d) Your own rule.
:::

::: solution exr:wlp-palace
(a) Grünbaum's list lacks p2, pg, pgg and p3m1. Bodner's list lacks p2, pmg and p3m1. So pg and pgg are the ones that only Bodner has. The other way round, pmg is in Grünbaum's list and not in Bodner's.

(b) If colours count; how many steps in each direction are needed before one speaks of a pattern; if a border counts; if ornaments that are thought to be woven over and under each other count as flat; how large an error of the hand may be; if a piece in the museum belongs to the palace.

(c) A longer walk can only add names. So pg and pgg can come from more walls. But pmg was in the list of 1986 and is not in the one of 2013. This cannot come from more walls. The two must have looked at a different place or have given a different name to the same one.

(d) A good rule names colours, size, place and allowed error. The test is a third person who gets the same number.
:::

::: answer exr:wlp-ice-corners
(a) 3.673 Å. Twice: a turn by 120° and one cell. Three times: a turn by 180° and one and a half cells. (b) 0°, 120° and 240°. (c) About 136 000 cells; one part in 270 000. (d) Because nobody can see a push of 3.7 Å.
:::

::: solution exr:wlp-ice-corners
(a) $7.346/2 = 3.673$ Å. Twice: 120° and $c$. The whole $c$ is a step, so the turn by 120° is a move without a push. Three times: 180° and $\tfrac32c$, which is the same as 180° and $\tfrac12c$ after a step back.

(b) The turns by 60°, 180° and 300° need half of $c$.

(c) $1.0 \times 10^{-4}\ \text{m} / 7.346 \times 10^{-10}\ \text{m} = 136\,000$. The push is half a cell, so it is one part in about 270 000 of the thickness.

(d) On the outside of the flake only the directions count, and a push of 3.7 Å changes no direction. The arms grow into six directions that are equal in the crystal class. The class has the turn by 60°, and the arms ask no more. That all six arms of one flake often have the same *branches* is another matter. For this the weather must be the same for all six while they grow.
:::

::: answer exr:wlp-say-what-not
(a) and (b) See the solution. (c) The space group has no lengths and no masses in it.
:::

::: solution exr:wlp-say-what-not
(a) The shape of the box, with a floor of 120°. The crystal class, and with it that no voltage comes from a press. That all directions which a turn by 60° joins are equal, for instance when heat flows across the main axis.

(b) The kind of particle and of bond, the lengths $a$ and $c$, the number of atoms in the box, the density, the melting point, the colour. None of these is in the name.

(c) Whether ice floats depends on its density: the mass in the box over the volume of the box. The group tells you neither. Magnesium has the same group and sinks. Symmetry says what must be equal and what must be zero. It never says how large a thing is.
:::

## Hard nuts

::: hint exr:wlp-two-glides
Put the result of the first glide into the second one. A move that sends $(x, y)$ to $(p - x, q - y)$ is a half turn. Which point does it leave where it is?
:::

::: answer exr:wlp-two-glides
(a) $(-x - \tfrac12, -y + \tfrac12)$, a half turn. (b) At $(-\tfrac14, \tfrac14)$, on none of the lines. (c) The centre is at $(\tfrac14, -\tfrac14)$. (d) $p2gg$. (e) At $(-\tfrac14, 0)$, and $p2mg$.
:::

::: solution exr:wlp-two-glides
(a) The first glide gives $(x + \tfrac12, -y)$. The second one changes the sign of the first number and adds $\tfrac12$ to the second: $(-x - \tfrac12, -y + \tfrac12)$.

(b) A half turn holds the point with $x = -x - \tfrac12$ and $y = -y + \tfrac12$. This is $(-\tfrac14, \tfrac14)$. The glide lines are $y = 0$ and $x = 0$. The point lies a quarter of a step away from both.

(c) The other order gives $(-x + \tfrac12, -y - \tfrac12)$ with the centre $(\tfrac14, -\tfrac14)$. The two results differ by the step $(1, -1)$. So the order counts, but both half turns are in the group anyway.

(d) Largest turn 2, no mirror, a glide: $p2gg$. The half turns were not asked for. They come by themselves.

(e) First the glide, then the mirror: $(-x - \tfrac12, -y)$. The centre is $(-\tfrac14, 0)$. It lies on the glide line, and not on the mirror $x = 0$. There are mirrors in one direction only: $p2mg$.
:::

::: hint exr:wlp-lattice-half-turn
With each step $\mathbf s$ the step back, $-\mathbf s$, is there. For (b) begin with the half turn about one point, and then do a step. For (c) replace "half turn" by "inversion".
:::

::: answer exr:wlp-lattice-half-turn
(a) The half turn about a point sends $\mathbf s$ to $-\mathbf s$. (b) Four kinds. (c) The inversion does the same in space. Only the 11 classes with a centre can be the class of a lattice. (d) No.
:::

::: solution exr:wlp-lattice-half-turn
(a) Lay the origin on the point. Each other point is $m\,\mathbf a + n\,\mathbf b$. The half turn sends it to $-m\,\mathbf a - n\,\mathbf b$, and this is a point too.

(b) Do the half turn about the origin, and then the step $\mathbf s$. The point at $\mathbf r$ comes to $\mathbf s - \mathbf r$. The point $\tfrac12\mathbf s$ stays where it is, so this is the half turn about the middle between the origin and $\mathbf s$. The middles are $\tfrac12(m\,\mathbf a + n\,\mathbf b)$. Up to a step only the question counts if $m$ and $n$ are even or odd. That gives $2 \times 2 = 4$ kinds: the points themselves, the middles of the two kinds of sides, and the middle of the box.

(c) In space the inversion sends $\mathbf s$ to $-\mathbf s$. So each lattice has a centre, and only a class with a centre can belong to it. That leaves 11. In truth only 7 of them come up, one for each system, because the points of a lattice have more mirrors than one may ask for.

(d) No. The class of a crystal is the class of what *sits* on the lattice. The motif can be without any symmetry, and then only the steps are left. The points below it still have their centres.
:::

::: hint exr:wlp-friezes
The line in the middle of the border must come back onto itself. So each move without its push is one of four: $E$, the half turn, the level mirror, the upright mirror. Which sets of these are closed? Can an upright mirror have a push that you cannot get rid of?
:::

::: answer exr:wlp-friezes
(a) Half turns; one level mirror and upright mirrors; a glide along the middle line. (b) $1 + 1 + 1 + 2 + 2 = 7$. (c) See the table. (d) A turn about the axis of the ring.
:::

::: solution exr:wlp-friezes
(a) The middle line must come back onto itself. A turn by 180° about a point of this line does that, and no other turn does. A mirror must be the line itself or stand upright on it. A glide can only run along the line, with half a step.

(b) Leave out the pushes. The groups of the four moves are: only $E$; $E$ with the half turn; $E$ with the upright mirror; $E$ with the level mirror; all four. An upright mirror with a push along the line is an upright mirror at another place. A half turn with a push is a half turn at another place. So for these the push gives nothing new. For the level mirror it does: it stands there as a mirror or as a glide. That gives two kinds for the fourth group and two for the fifth. Together $1 + 1 + 1 + 2 + 2 = 7$.

(c)

| Moves besides the step | Letters |
| ---------------------------------------- | ---------------- |
| none | FFFF |
| half turns | NNNN |
| upright mirrors | AAAA |
| level mirror | DDDD |
| glide | LΓLΓ |
| half turns, upright mirrors, glide | VΛVΛ |
| half turns, upright mirrors, level mirror | HHHH |

(d) From above the crown is a circle with a mark for each letter. From the side you see the letters, narrow at the left and at the right end. The step has become a turn by one part of the circle. So a ring with $n$ letters has a point group with an axis of order $n$. The seven friezes go over into seven families of Chapter 2: $\mathrm{C}_n$, $\mathrm{D}_n$, $\mathrm{C}_{n\mathrm{v}}$, $\mathrm{C}_{n\mathrm{h}}$, $\mathrm{S}_{2n}$, $\mathrm{D}_{n\mathrm{d}}$ and $\mathrm{D}_{n\mathrm{h}}$.
:::
