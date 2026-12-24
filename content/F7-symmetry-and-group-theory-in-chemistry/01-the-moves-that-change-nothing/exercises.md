---
title: Exercises
---

Take things into your hand for these: a box, a pencil, a sheet of paper. A plastic mirror helps with some, and the box of @lab:kal-two-mirrors says how to use it. If nothing else is said, "moves" means all of them, with $E$. In a flat drawing the moves are turns on the paper and mirrors that stand upright on it.

## First steps

::: exercise exr:kal-twelve-letters {level=1 kind=context}
A maker of signs cuts these capital letters from flat metal, with equal strokes: A E G H I M N P S T X Z. The X is taller than it is wide.

(a) How many moves has each letter as a flat shape?

(b) Which of them have a turn and no mirror?

(c) The word NOON hangs over a door. Somebody hangs it upside down, turned by 180°. What do people read? And with MOM?
:::

::: exercise exr:kal-three-pencils {level=1 kind=computation views=true}
Three pencils with six equal sides are drawn only from the end, and the three drawings are the same: a hexagon with a dot in the middle. Pencil A is sharpened and has no writing. Pencil B is not sharpened, has no writing, and both ends are alike. Pencil C is sharpened, and one side has the word SOFT on it.

(a) Draw each pencil from the side.

(b) How many moves has each of them in space?

(c) Which moves does the drawing from the end hide?
:::

::: exercise exr:kal-plate-rim {level=1 kind=estimation}
A plate is 24 cm across. Its rim has a ring of equal dots, about 5 mm from one dot to the next.

(a) About how many moves has the plate, seen from the top as a flat drawing?

(b) What is the smallest turn?

(c) The plate has a second ring with 8 painted leaves, all equal, each the same on its left and right. What is the largest number of moves that is left?
:::

::: exercise exr:kal-hinge-twenty-four {level=1 kind=computation}
Two mirrors stand at 24°.

(a) Do the pictures close, and for which things?

(b) By which angle do the two mirrors turn a thing, one after the other?

(c) What is the smallest turn that you get when you use this turn again and again? How many arms has the star that has all these moves?
:::

::: figure fig:kal-wheels {fig=f7-01-problem-hubcaps width=1}
For the problem: four wheels from the street. In wheel D there are six spokes and five bolts.
:::

::: exercise exr:kal-wheels {level=1 kind=data}
Look at the four wheels in @fig:kal-wheels as flat drawings.

(a) How many turns has each of them, with $E$?

(b) How many mirrors?

(c) Wheel D has more spokes than wheel A. Why has it fewer moves?
:::

::: exercise exr:kal-squared-paper {level=1 kind=data views=true}
Two flat molecules with the formula $\ce{C2H2Cl2}$ are drawn on squared paper, not to scale. These are the places:

| | C | C | Cl | Cl | H | H |
| --- | --- | --- | --- | --- | --- | --- |
| first | (1, 0) | (−1, 0) | (2, 2) | (−2, −2) | (2, −2) | (−2, 2) |
| second | (1, 0) | (−1, 0) | (2, 2) | (−2, 2) | (2, −2) | (−2, −2) |

(a) Draw both.

(b) Which one has a centre?

(c) Each of them has one axis of order 2. Where does it lie?

(d) Write down all moves of each one in space. Which move do both have that moves no atom?
:::

## With more thought

::: exercise exr:kal-forty {level=2 kind=derivation}
Two mirrors stand at 40°.

(a) Show with a point at the angle 15° that the two mirrors, one after the other, are a turn by 80°. Put the first mirror at 0°.

(b) How often must you do this turn until every point is back?

(c) Show that a turn by 40° is among the turns on the way.

(d) What does this say about a paper letter F in a hinge of 40°?
:::

::: exercise exr:kal-odd-improper {level=2 kind=derivation}
A thing has an $S_5$.

(a) Which move is $S_5$ done five times? And six times? And ten times?

(b) Show from this: the mirror across the axis is a move of the thing, and so is the turn $C_5$.

(c) Repeat (a) and (b) for any odd order $n$. At which point does the argument break for $n = 4$?
:::

::: exercise exr:kal-centre-makes-mirror {level=2 kind=derivation}
(a) Do the half turn about the $z$ axis and then the inversion, with a point $(x, y, z)$. Which move is it?

(b) Conclude: a molecule with a centre and an axis of even order has a mirror. Where does it stand?

(c) Test this with benzene and with ethane. Ethane has a centre and three axes of order 2.
:::

::: exercise exr:kal-improper-cube {level=2 kind=computation}
@ex:kal-cube-turns found 24 turns of a cube. Do the inversion after each of them. This gives 24 new moves.

(a) What do you get from $E$, and what from a half turn about an axis through two faces?

(b) What do you get from a quarter turn? Use a point $(x, y, z)$.

(c) What do you get from a turn by one third about the line through two corners? It is an improper turn. Which order has it?

(d) Fill in a table with the kinds and the numbers of all 48 moves.
:::

::: exercise exr:kal-dice {level=2 kind=context}
(a) A cube for games has 1 to 6 dots on its faces. How many moves has it?

(b) A cube for a small child has colours in place of dots. Opposite faces have the same colour, so there are three colours. How many moves are left? Name them.

(c) The maker wants to save paint and uses two colours: top and bottom blue, and the other four faces white. Is the number larger or smaller than in (b)? Count the turns only.
:::

::: exercise exr:kal-methane-all {level=2 kind=computation views=true}
Use the box with four marked corners from @sec:kal-s4.

(a) Hold the box at one marked corner and at the corner opposite to it. Which turns fit? How many such turns does methane have?

(b) Which half turns fit?

(c) Find a mirror that holds two hydrogen atoms in place. How many mirrors are there?

(d) Add the improper turns of @ex:kal-methane-s4 and $E$. What is the sum? Check it by counting in how many ways four numbers can stand on four places.

(e) The box shows methane along an axis of order 2. Draw methane as you see it along an axis of order 3.
:::

::: exercise exr:kal-ethane-twelve {level=2 kind=computation views=true}
Look at the drawing of ethane along its C-C bond in @fig:kal-s6. It shows six hydrogen atoms at 60° from one another, front and back by turns.

(a) Which turns about the bond fit?

(b) There are half turns about lines across the bond. How many? Draw one of the lines into the picture.

(c) How many mirrors contain the bond?

(d) Add the improper turns and the centre. What is the number of ethane?

(e) Somebody turns the front half by 60°, so that each front atom covers a back one. Which kinds of moves from your list are lost, and which new ones come?
:::

::: exercise exr:kal-grey-pictures {level=2 kind=estimation}
A plastic mirror gives back about 85 % of the light that falls on it.

(a) How bright is the picture opposite to the thing in a hinge of 60°, as a part of the thing itself?

(b) And in a hinge of 30°? And of 10°?

(c) After about how many mirrors is only half of the light left? What does this mean for the lab?
:::

## Harder

::: exercise exr:kal-two-make-a-turn {level=3 kind=derivation}
A molecule has two different mirror planes.

(a) Show that it has at least one turn that is not $E$.

(b) Two planes in space can be parallel and never meet. What would the two mirrors do then, one after the other? Why can this not happen in a molecule?

(c) A molecule has exactly two mirrors and no more. At which angle do they stand?
:::

::: exercise exr:kal-tennis-ball {level=3 kind=data}
Look at the seam of a tennis ball, or draw a closed wave on an orange: it goes up twice and down twice on its way round. Leave the writing out.

(a) Find all turns that bring the seam onto itself.

(b) Find the mirrors.

(c) Find a move that is neither a turn nor a mirror.

(d) Is there a thing in this chapter with the same moves? If not, which one comes nearest?
:::

::: exercise exr:kal-eighty {level=3 kind=computation}
A needle stands upright between two mirrors at 80°, exactly on the middle line. Lay the slices of the round side by side like the parts of an unfolded fan: the real one, and on both sides the pictures, each 80° further.

(a) At which angles, counted from the middle line, stand the needle and its pictures in the fan?

(b) Light goes straight in the fan, and it must pass in front of the hinge, not behind it. So an eye sees a picture only when the angle between the eye and the picture, taken in the fan, is less than 180°. Your eye looks from the middle line. How many needles do you see, with the real one?

(c) You move your eye to the side. At which angle does one of them go away?

(d) Do the same for 72°. Why do all pictures stay?
:::
