---
title: The arrow must stay
---

A dipole moment is an arrow that belongs to a molecule. Chapter 11 of P1 added it up from many small arrows (@sec:arrows-that-add). Here we do not add. We ask only where such an arrow *can* lie.

## One arrow and one move {#sec:fbd-arrow}

Look at $\ce{BF3}$ from the top. Suppose that it has a dipole moment, and draw the arrow somewhere, for example to the first fluorine atom. Now do a turn by 120°. The arrow belongs to the molecule, so it turns with it. After the turn it points to the second fluorine atom.

But the turn is a move of $\ce{BF3}$. Nobody can tell that it was done. All charges lie as before, so the arrow must lie as before too. It cannot point to the second atom and to the first one. An arrow is one arrow.

::: figure fig:fbd-one-move {fig=f7-03-arrow-under-one-move width=1}
An arrow on $\ce{BF3}$, before and after a turn by 120°. The molecule looks the same and the arrow does not. The only arrow in this plane that stays is the one of length zero.
:::

Could the arrow stand upright on the plane of the molecule? The turn by 120° leaves it there, so this move has nothing against it. Then take the next move. The plane of the molecule is a mirror, and it turns the arrow upside down. So this arrow is not possible either. Two moves were enough, and nothing is left: $\ce{BF3}$ has no dipole moment.

What did we use about boron or fluorine? Nothing at all. The same sentence holds for $\ce{SO3}$, for a flat windmill of cardboard and for each thing with these two moves. Here is the sentence in its general form.

::: proposition prop:fbd-neumann (What belongs to a thing has its moves) {lean="none: a principle of physics about the properties of a thing, not a statement of mathematics"}
If a move leaves a thing unchanged, then it leaves unchanged each property that depends only on this thing.
:::

In the physics of crystals this is called *Neumann's principle*. You can use it for a dipole moment, for the way in which a crystal leads heat, or for the shape of a cloud of electrons. It works in one direction only. A property may have *more* moves than the thing. The mass of a molecule is a number, and it stays the same under all moves that exist.

::: figure fig:fbd-stay {fig=f7-03-the-arrow-must-stay width=1 interactive=the-arrow-must-stay}
Ammonia and $\ce{BF3}$, each with an arrow in three positions. A grey arrow is one that a move has carried to a wrong place. In ammonia one arrow survives all six moves. In $\ce{BF3}$ none survives.
:::

## Three simple cases {#sec:fbd-cases}

To see which boxes allow an arrow, take the kinds of moves one after the other.

*A turn.* It leaves an arrow in place only if the arrow lies on the axis. All others are carried round. So with one axis the arrow has one line left. With two axes that cross, the arrow would have to lie on both of them. That is not possible, and the dipole moment is zero.

*A mirror.* An arrow that lies in the mirror stays. An arrow that stands across it is turned around. One that lies at a slant is changed too, because its part across the mirror is turned around.

*The inversion.* It turns each arrow around, wherever it points. A molecule with a centre has no dipole moment. An improper turn of the order 4 or 6 leaves nothing either. The turn in it allows only the line of the axis, and the mirror in it turns that arrow around.

::: figure fig:fbd-in-a-mirror {fig=f7-03-arrow-in-a-mirror width=0.95}
Three arrows and a mirror that you see from its edge. The arrow in the mirror stays. The arrow across it is turned around. The slanted arrow keeps the part in the mirror and changes the part across.
:::

Now go through the boxes of Chapter 2. Which of them keep a line for the arrow?

::: derivation der:fbd-dipole-groups (The boxes that allow a dipole) {lean="none: a walk through the names of the boxes, done in words in this text"}
*One axis and nothing else.* The box is $\mathrm{C}_n$. Each turn leaves an arrow on the axis. Allowed.

*An axis with mirrors along it.* The box is $\mathrm{C}_{n\mathrm v}$. The arrow on the axis lies in each of these mirrors. Allowed. The lines with unlike ends, such as $\ce{HCl}$, belong here too.

*An axis with a mirror across it.* The box is $\mathrm{C}_{n\mathrm h}$ with $n \ge 2$. The axis asks for an arrow along itself, and the mirror turns it around. Forbidden.

*Axes across.* All boxes with a D have two axes that cross. Forbidden. The boxes of the cube and of the ball have several axes too. Forbidden.

*An improper axis.* In $\mathrm{S}_{2n}$ the arrow on the axis is turned around. Forbidden. The box $\mathrm{C_i}$ holds the inversion. Forbidden.

*No axis.* In $\mathrm{C_s}$ the arrow may lie anywhere in the mirror. In $\mathrm{C_1}$ there is no condition, and it may point anywhere. Both are allowed.

So a dipole moment is possible only in $\mathrm{C_1}$, $\mathrm{C_s}$, $\mathrm{C}_n$ and $\mathrm{C}_{n\mathrm v}$.
:::

::: figure fig:fbd-groups {fig=f7-03-groups-with-an-arrow width=1}
The boxes of Chapter 2 and the place that each leaves for an arrow. Four families have one. In the other boxes a move turns each arrow away or around.
:::

You need no table in your head for this. In the hand it is shorter: *hold the model so that the arrow would point up. Is there a move that changes up into anything else?* If you find one, there is no dipole moment.

## Five molecules {#sec:fbd-five}

P1 found the dipole moments of the chloromethanes by adding arrows (@ex:sha-chloromethanes). With the boxes there is no sum.

::: example ex:fbd-chloromethanes (Five molecules without a sum)
*Given.* The boxes from @sec:knd-replace: $\ce{CH4}$ is $\mathrm{T_d}$, $\ce{CH3Cl}$ is $\mathrm{C_{3v}}$, $\ce{CH2Cl2}$ is $\mathrm{C_{2v}}$, $\ce{CHCl3}$ is $\mathrm{C_{3v}}$ and $\ce{CCl4}$ is $\mathrm{T_d}$.

*Find.* Which of them may have a dipole moment, and along which line?

*The boxes with a T.* They have four axes of order 3 that cross. The arrow would have to lie on all four. So methane and tetrachloromethane have none.

*The boxes with $\mathrm{C}_{n\mathrm v}$.* The arrow lies on the main axis. In $\ce{CH3Cl}$ and $\ce{CHCl3}$ this is the line of the C-Cl bond and of the C-H bond. In $\ce{CH2Cl2}$ it is the line that halves the angle Cl-C-Cl.

*Result.* Three of the five may have one, and for each we know the line before any measurement.

*Check.* The measured values are 0 for $\ce{CH4}$, 1.87 D for $\ce{CH3Cl}$, 1.60 D for $\ce{CH2Cl2}$, 1.01 D for $\ce{CHCl3}$ and 0 for $\ce{CCl4}$ [@nelson1967].
:::

::: figure fig:fbd-chloromethanes {fig=f7-03-chloromethanes-with-arrows width=1 interactive=chloromethanes-with-arrows}
The five molecules with their arrows. The length of an arrow follows the measured value. The arrow points from the negative to the positive end, away from the chlorine atoms. Two of the five have none.
:::

See what the box did not say. It gave the line, and it did not say which end is positive. It did not give the length. For this you need charges, or a measurement. We come back to it in @sec:fbd-possible.

::: example ex:fbd-three-benzenes (Three places for two chlorine atoms)
*Given.* Benzene with two chlorine atoms in place of hydrogen. They can stand next to each other, with one atom between them, or opposite. Chemists call the three forms ortho, meta and para.

*Find.* Which form has no dipole moment?

*The boxes.* All three are flat. In the ortho form one half-turn axis is left. It lies in the plane and runs between the two chlorine atoms. In the meta form one is left too, through the carbon atom between them. Both have the box $\mathrm{C_{2v}}$, and an arrow may lie on the axis. In the para form three half-turn axes are left: one through both chlorine atoms, one across it in the plane, and one upright on the plane. The box is $\mathrm{D_{2h}}$, and no arrow is possible.

*Result.* The para form has none.

*Check.* The measured values are 2.50 D, 1.72 D and 0 [@nelson1967]. Three bottles without a label can be told apart by this number (@exr:sha-three-bottles).
:::

::: pitfall
"Two axes" means two axes that lie on *different* lines. Bromine pentafluoride has a half turn and two quarter turns, and all of them lie on one line. That is one axis, and it allows an arrow.
:::

::: figure fig:fbd-dipole-or-not {fig=f7-03-check-dipole-or-not width=1}
For the check: five molecules. Two of them may have a dipole moment.
:::

::: check chk:dipole-or-not
1. Which two molecules in @fig:fbd-dipole-or-not may have a dipole moment? Along which line?
2. For each of the other three name one move that turns an arrow on the main axis around.
3. A molecule has the box $\mathrm{C_s}$. What do you know about its dipole moment, and what do you not know?
4. Ammonia has three mirrors. Why do they not forbid the arrow, although the one mirror in the plane of $\ce{BF3}$ does?
:::
