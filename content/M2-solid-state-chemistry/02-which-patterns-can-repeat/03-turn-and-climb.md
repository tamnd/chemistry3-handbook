---
title: Turn and climb
---

A molecule can have a mirror or an axis. A crystal can have more than that, because it goes on. If you push it by a whole step, nothing changes. So a crystal may do a thing that a molecule never can: it may turn *and* move on by a part of a step, and still land on itself.

## Half a round, half an edge {#sec:rpt-screws}

Take a crystal with the edge $b$, and an axis along this edge. Turn everything by half a round about the axis. Then push everything along the axis by $b/2$. If the crystal now looks as before, it has a screw axis with the sign $2_1$ (@fig:rpt-screw-of-two).

::: figure fig:rpt-screw-of-two {fig=m2-02-screw-of-two width=1 interactive=screw-of-two}
A $2_1$ axis. Each body goes by half a turn and half an edge into the next one. After two moves it stands over its first place, one whole edge higher. The body is ideal, a large ball with a small one, so that you can see where it points.
:::

Neither half of the move works without the other. After the turn each body hangs in empty space, at half the height between two others. After the push without a turn it stands on the wrong side of the axis. Only both together find the crystal again. That is why the pair counts as *one* move, with one sign.

In numbers it is short. Let the axis go through the origin along $b$. A turn by half a round about $b$ changes the sign of $x$ and of $z$, and the push adds one half to $y$:
$$ (x, y, z) \to (-x,\ y+\tfrac12,\ -z) . $$ {#eq:rpt-two-one}

::: example ex:rpt-screw (An atom goes up the stairs)
*The question.* An atom sits at $(0.2, 0.1, 0.3)$, and a $2_1$ axis runs along $b$ through the origin. Where are the others?

*One move.* @eq:rpt-two-one gives $(-0.2, 0.6, -0.3)$. This lies outside of the first cell. Add 1 to the first and to the last number: $(0.8, 0.6, 0.7)$. That is the same place, in the cell that we look at.

*Two moves.* Use the rule on $(-0.2, 0.6, -0.3)$. You get $(0.2, 1.1, 0.3)$. This is the first atom, one cell higher.

*Look back.* So the cell holds two atoms of this kind, not more, although you may go on for ever. Test always whether the last move ends in a step of the lattice. If it does not, there is a mistake.
:::

The same can be done with the other axes. How far may one climb?

::: derivation der:rpt-how-far (How far a screw may climb)
Let an axis have the order $n$, and let the lattice have the shortest step $c$ along it. The screw turns by $360°/n$ and climbs by an unknown length $s$.

Do it $n$ times. The turns add up to a full round, which is no turn at all. What is left is a push by $n\,s$ along the axis. The crystal looks as before, so this push is a step of the lattice: $n\,s = m\,c$ with a whole number $m$. So
$$ s = \frac{m}{n}\,c . $$ {#eq:rpt-climb}

With $m = 0$ this is a turn without a climb. With $m = n$ it climbs a whole step, and that is again the turn, followed by a step of the lattice. So only $m = 1, 2, \ldots, n-1$ are new.
:::

::: definition def:rpt-screw (Screw axis) {lean="none: a definition of a word"}
A **screw axis** $n_m$ is a line in a crystal with one move: a turn by $360°/n$ about the line and a push by $m/n$ of the shortest lattice step along it. The turn is made against the hands of a clock, seen by somebody to whom the push comes nearer. A [[screw-axis]] has $m$ from 1 to $n-1$.
:::

Count them: one for $n = 2$, two for 3, three for 4, five for 6. That makes eleven kinds of stairs, and nature uses all of them.

::: figure fig:rpt-screws-of-three {fig=m2-02-screws-of-three width=1}
The axes $3_1$ and $3_2$. Both turn by a third of a round. The first climbs one third for each turn, the second two thirds. Follow the shortest way from ball to ball, and you walk up a right stair on the left side and a left stair on the right side.
:::

Look at $3_1$ and $3_2$ in @fig:rpt-screws-of-three. The rule for $3_2$ says: turn by 120° and climb by two thirds. After two moves you have turned by 240° and climbed by four thirds, which is the same as one third. So a ball stands at 240° and one third. Now walk from ball to ball by the shortest way. In $3_1$ you go round against the clock while you climb. In $3_2$ you go with the clock. The two are mirror images, like the two gloves of a pair.

The other pairs of this kind are $4_1$ with $4_3$, $6_1$ with $6_5$, and $6_2$ with $6_4$. The remaining three, $2_1$, $4_2$ and $6_3$, are their own mirror images. A half turn to the left is a half turn to the right, so $2_1$ has no hand.

This matters for chemistry. If you put small things without any hand, for example single atoms, round a $3_1$ axis, the *stairs* have a hand. Quartz does that, and we come back to it in @sec:rpt-quartz.

## Footprints {#sec:rpt-glide}

The second new move is an old one from the wall. Walk along a beach, and look back (@fig:rpt-glide-like-footprints). A mirror changes a left foot into a right one. A push by one step of your legs brings it to its place. Again you need both.

::: figure fig:rpt-glide-like-footprints {fig=m2-02-glide-like-footprints width=1}
A glide. The mirror stands upright on the dashed line. The pattern repeats after two steps of the legs, so the push is one half of the repeat.
:::

In space the mirror is a plane, and there is more than one way to push along a plane. The letter of a glide plane tells the way. The letters $a$, $b$ and $c$ mean half of that edge. The letter $n$ means half of a diagonal in the plane, and $d$ a quarter of one, as in diamond. For a plane across $b$ with the push along $c$ the rule is
$$ (x, y, z) \to (x,\ -y,\ z+\tfrac12) . $$ {#eq:rpt-c-glide}

Do it twice: $(x, y, z+1)$, one step of the lattice. It is the same test as for the screw.

::: definition def:rpt-glide (Glide plane) {lean="none: a definition of a word"}
A **glide plane** is a plane in a crystal with one move: a mirror in the plane and a push parallel to it. Two such moves together make a step of the lattice. The letter of a [[glide-plane]] says in which direction the push goes.
:::

What do the two moves do to a hand? A screw is a turn and a push, and both leave a left hand a left hand. A glide holds a mirror, and so each second hand along it is a right one. Remember this difference. It is the key of @sec:rpt-hand.

## Why does a crystal want to do this? {#sec:rpt-why-stairs}

Put bananas into a box, all in the same direction. They touch at their thick middles, and air stays at the ends. Now turn each second row round. The bulge of one row finds the hollow of the other.

::: remark rem:rpt-bumps (Bumps and hollows)
Many molecules have a shape without any symmetry. If a mirror put such a molecule opposite its copy, bump would meet bump, and hollow would meet hollow. A screw or a glide pushes the copy on by half a step, and a bump can fall into a hollow. This is a picture and not a proof. But it agrees with what the database says: @sec:rpt-most-used shows that groups with a screw or a glide are common. The group $Pm$, which has mirrors and no glide, has 65 entries among half a million.
:::

We have opened no paper that measures how much of the choice comes from this. Take it as a good first reason, and keep the question.

::: figure fig:rpt-check-follow-the-atom {fig=m2-02-check-follow-the-atom width=1}
One cell, seen along $b$ on the left and along $a$ on the right. The atom A sits at $(0.15, 0.20, 0.10)$. Three places are offered.
:::

::: check chk:turn-and-climb
1. In @fig:rpt-check-follow-the-atom a $2_1$ axis runs along $b$ through the origin. Which of the three places does the atom A reach?
2. In the same figure a $c$ glide stands across $b$ at $y = 0$. Which place does A reach by it?
3. Four moves of a $4_1$ axis bring you where? And four moves of a $4_2$ axis?
4. A person says: "$2_1$ is just a turn of order 2, only shifted." Where is the mistake?
:::
