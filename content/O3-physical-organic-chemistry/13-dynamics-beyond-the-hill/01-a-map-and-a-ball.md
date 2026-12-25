---
title: A map and a ball
---

You have drawn many profiles: a valley, a hill, a valley. It is a good drawing, and it is the reason why so many people think that a molecule walks along that line. It does not. This section gives the line back its land.

## The land under the line {#sec:dyn-land}

Take three atoms A, B and C in a row. B and C are bound, and A comes from the left. At the end A and B are bound, and C is gone. Two distances say everything about this row: the one from A to B, and the one from B to C. Write the energy at each pair of distances, and you have a map.

::: figure fig:dyn-surface-with-contours {fig=o3-13-surface-with-contours width=1}
A model with invented numbers: three atoms in a row, 12 g/mol each. Each line joins places of equal energy, 10 kJ/mol from line to line. The valley at the lower right is A with the molecule BC, and the valley at the upper left is the molecule AB with C. The cross is the pass, 33 kJ/mol high.
:::

::: definition def:dyn-surface (The surface of a reaction) {lean="none: a definition, with nothing to prove"}
A **potential energy surface** gives the energy for each arrangement of the atoms, with the atoms at rest. Valleys are substances. A pass between two valleys is a transition state.
:::

You may know this from Volume P4 (@def:pas-surface). There the map had one use. We looked for the lowest way over it, put the height of the pass into a formula and got a rate. In this chapter we stay on the map.

Three atoms in a row need two distances. Chloride with iodomethane has six atoms, and a map for them has twelve directions. Nobody can draw it. But a computer can stand at any point of it and ask: how high is it here, and to which side does it fall?

## A profile is a cut {#sec:dyn-cut}

Walk from one valley to the other on the lowest way. Write down how far you have gone and how high you are. Then pull this curved way straight. That is the profile in your book.

::: figure fig:dyn-profile-is-a-cut {fig=o3-13-profile-is-a-cut width=1}
The model of @fig:dyn-surface-with-contours. Left: the lowest way over the pass, drawn into the map. Right: the height along this way, pulled straight. Whatever lies beside the way is missing on the right.
:::

So what does a profile *not* tell?

- It has no *time* on its axis. A ball can cross the first half in a moment and stay in the second half for long.
- It has no *speed*. The hill does not know how fast the ball came.
- It has no *sides*. You cannot see if the valley is narrow or wide, if the way bends, or if there is a second valley round the corner.

In the lowest way there is one more trick. It is the way of a walker who stops at each step, looks for the lowest ground and has no speed at all. Molecules have speed.

## Let a ball roll {#sec:dyn-roll}

Now put a ball on the map. It stands for all three atoms at once: its place is the two distances, and its speed says how both of them change. The slope pushes it, and it keeps the speed that it has. The rest is Newton.

::: definition def:dyn-trajectory (Trajectory) {lean="none: a definition, with nothing to prove"}
The **trajectory of a reaction** is the way of one group of atoms on its surface in time, for one start: where the atoms are, and how fast they move, moment by moment.
:::

A profile belongs to a reaction. A trajectory belongs to one single meeting, and each meeting has its own.

::: figure fig:dyn-ball-on-the-map {fig=o3-13-ball-on-the-map width=1 interactive=roll-the-ball}
Three balls on the model map. Ball 1 comes with 36 kJ/mol, straight along the valley, and it crosses. Ball 2 has the same energy, but a third of it is in a swing across the valley, and the ball turns back. Ball 3 has 80 kJ/mol, an eighth of it in the swing. It runs up the wall in the bend, and it turns back too.
:::

Look at ball 1 and ball 2 in @fig:dyn-ball-on-the-map. The pass is 33 kJ/mol high, and both balls have 36. For a profile the two are the same. But ball 2 has a part of its energy in the wrong motion. When it stands before the pass, too little is left in the direction that counts.

Ball 3 is a surprise. It has more than twice the energy that it needs, and it fails. With the same small swing, a ball of 36 kJ/mol crosses. The valley makes a bend, the ball is fast, and its swing carries it to the wrong side when the bend comes. So it runs up the wall like a bobsleigh that misses the curve. With no swing, or with the same swing to the other side, it crosses. More energy does not always help.

Compare the drawings of ball 1 before and after the pass. It comes in along the middle of the valley, and it goes out in waves. In the language of atoms: the bond that was made is swinging. That is where a part of the energy goes, and an instrument can see it.

## The map of a real chemist {#sec:dyn-skewed}

The ball in our map has a small secret. If you roll a steel ball over a map with two distances at a right angle, it does not move like the atoms. Atom B belongs to both distances, so when one of them changes, the other one feels it. The cure is to draw the map with its axes at a smaller angle, and this angle comes from the masses.

::: figure fig:dyn-heavy-and-light-road {fig=o3-13-heavy-and-light-road width=1}
The same model map with axes that take the masses into account. Left: three equal masses, 60 degrees. Right: the masses of Cl, $\ce{CH3}$ and I on the same model surface, 38 degrees. A light middle between heavy ends has a sharp bend in its road.
:::

For a row of the masses $m_\mathrm{A}$, $m_\mathrm{B}$ and $m_\mathrm{C}$ the angle is
$$ \cos\beta = \sqrt{\frac{m_\mathrm{A}\,m_\mathrm{C}}{(m_\mathrm{A} + m_\mathrm{B})(m_\mathrm{B} + m_\mathrm{C})}} . $$ {#eq:dyn-skew}
You do not have to derive it, but look at what it says. Three equal masses give $\sqrt{1/4}$, so 60 degrees. With a light atom between two heavy ones the root is near one, and the angle is small. The two valleys of the map lie almost beside each other, and a ball that comes in along one of them cannot follow such a bend. It runs over the end, bounces and comes back, and now and then it does so more than once. In all our figures the balls were rolled with the right masses, also where the axes are drawn at a right angle.

::: figure fig:dyn-check-what-the-road-shows {fig=o3-13-check-what-the-road-shows width=1}
For the questions. A model map and the ways of two balls, P and Q. Both start in the lower right valley.
:::

::: check chk:dyn-road
1. Which of the two balls in @fig:dyn-check-what-the-road-shows has made a new molecule?
2. Which of them swings more after its turn? What does this mean for the atoms?
3. Can you see in the picture which ball needed more time?
4. Somebody says: "In the profile the product stands to the right of the hill, so it comes later." Is the axis a clock?
:::
