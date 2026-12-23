---
title: Mirrors
---

The cup from the opening has the number 1 in our game. Is there no other move at all? Cut the cup in your thoughts from top to bottom, right through the middle of the handle. The two halves are alike, as far as a mirror is concerned. If every point of the cup could go through this plane to the other side, the cup would cover itself.

No friend can do that with a hand. The points would have to pass through one another. So you can never win or lose with a mirror in the game. But the mirror keeps all distances, and after it the cup covers itself. By @def:kal-move it is a move, and the cup has two moves: $E$ and one mirror.

## The mirror inside a molecule {#sec:kal-mirror}

We write $\sigma$ for a mirror, the Greek letter s, from the German word "Spiegel". Its element is a plane. Every point goes straight to the plane and as far again behind it. A point that lies in the plane stays where it is.

Ammonia has such a plane through the nitrogen atom and one of the hydrogen atoms. These two atoms lie in the plane, so they stay. The other two hydrogen atoms change places.

::: figure fig:kal-ammonia-mirror {fig=f7-01-mirror-through-ammonia width=1 interactive=mirror-through-ammonia}
One mirror plane of ammonia. The nitrogen atom and one hydrogen atom lie in it and stay. The other two hydrogen atoms change places.
:::

::: example ex:kal-ammonia-six (The six moves of ammonia)
1. *Do nothing:* $E$, one move.
2. *Turns:* the axis has the order 3, so there are two, $C_3$ and $C_3^2$.
3. *Mirrors:* the plane can go through the first, the second or the third hydrogen atom. That makes three.

Together $1 + 2 + 3 = 6$.

*Check by the places.* Give the hydrogen atoms the numbers 1, 2, 3 in your head. Three numbers can stand on three places in $3 \times 2 \times 1 = 6$ ways. Each of our six moves makes one of these ways, and no two make the same. So nothing is missing, and nothing is counted twice.
:::

These six moves will stay with you. In Chapter 4 they get a table, in Chapter 5 they become numbers, and in Chapter 6 they make the first table of characters.

Water has two mirrors. One goes through the oxygen atom and between the two hydrogen atoms, and it exchanges them. The other one is the plane in which all three atoms lie. It moves no atom at all. Is it a move, if nothing goes anywhere? The atoms stay, but the space above the plane goes below it. An arrow that sticks out of the plane would show the difference, and so does an orbital that has a plus on one side and a minus on the other. So we count it. Every flat molecule has this mirror.

## Two mirrors make a turn {#sec:kal-two-mirrors}

Think of your right hand in front of a mirror. The hand in the mirror is a left hand. Now think of a second mirror that shows this picture. In it you see a right hand again. Two mirrors have undone the exchange of left and right. But the hand does not stand where it was. It has turned.

::: figure fig:kal-turn-by-mirrors {fig=f7-01-two-mirrors-are-a-turn width=1}
A hand, its picture in the first mirror, and the picture of the picture in the second mirror. The last one is the first hand, turned by twice the angle between the mirrors.
:::

::: proposition prop:kal-two-mirrors (Two mirrors) {lean="none: a statement on a drawing, shown in the derivation that follows"}
Two mirrors stand upright on a table and meet in a line at the angle $\alpha$. First the one and then the other: this is a turn about the line by $2\alpha$, from the first mirror toward the second.
:::

::: derivation der:kal-two-mirrors (Why it is twice the angle) {lean="none: two subtractions of angles, which the reader checks with numbers"}
Look at the table from the top. The first mirror stands at the angle 0, the second at the angle $\alpha$. A point stands at the angle $\varphi$.

*Step 1.* The first mirror sends $\varphi$ to $-\varphi$, as far on the other side.

*Step 2.* The second mirror stands at $\alpha$. The point at $-\varphi$ is $\alpha + \varphi$ away from it. Behind the mirror it is as far away on the other side, at $\alpha + (\alpha + \varphi)$, which is $2\alpha + \varphi$.

*Step 3.* So $\varphi$ has become $\varphi + 2\alpha$. This holds for each $\varphi$, and the distance from the line has not changed. All points have turned by the same angle $2\alpha$.
:::

Try it with numbers. With $\alpha = 60°$ and a point at 10° the first mirror gives −10°, and the second gives 130°. The point has turned by 120°.

Now compare with ammonia. Its three mirrors meet in the axis, and two neighbours stand at 60°. So two of them, one after the other, are a turn by 120°, the move $C_3$. The turns of ammonia are hidden in its mirrors.

::: figure fig:kal-mirror-or-turn {fig=f7-01-check-mirror-or-turn width=1}
For the check: four pairs of flags. Which second flag comes from the first by a turn, and which only by a mirror?
:::

## The angle of a hinge {#sec:kal-hinge}

Go back to the two mirrors with the ink between them. What you see is a full round of 360°, cut into slices. The slice between the mirrors is the real one. Its neighbours are the pictures in the left and in the right mirror. Behind them come the pictures of the pictures. Each slice has the angle of the hinge.

At 60° there are six slices, and six arms stand in the round. At 70° five slices fill 350°, and 10° are left over. That is the place where the star breaks. No drawing between the mirrors can repair it, because the fault is in the angle.

::: figure fig:kal-hinge {fig=f7-01-hinge-of-two-mirrors width=1 interactive=hinge-of-two-mirrors}
An arm of a star between two mirrors, from the top, with all pictures that belong to the round. At 60° and at 72° it closes. At 70° there is a gap behind the hinge.
:::

So divide 360 by the angle and look for a whole number. Is this all? For our arm it is. For other things there is one more point, and it is easy to miss. Think of a paper letter F between the mirrors in place of the arm. At 60° and at 90° there is a clean ring of letters. At 72° something is wrong, although 360/72 is 5.

Go round the hinge from slice to slice. Each mirror turns the letter over: F, mirrored F, F, mirrored F. With *six* slices you go three steps to the left or three steps to the right, and both ways end in the same slice, the one opposite. Both give a letter that was turned over three times. They agree. With *five* slices you go two steps to the left and two to the right, and you end in two slices that lie side by side. Each letter was turned over twice, so both are the plain F. Two plain letters stand next to each other, and everywhere else a plain one stands next to a mirrored one. The chain does not close.

With the arm of the star nobody can see this. An arm with two like halves is its own mirror image, so plain and mirrored are the same.

::: proposition prop:kal-hinge (The hinge) {lean="none: a statement on pictures in two mirrors, shown in the text before it"}
Two mirrors stand at an angle, with a thing between them. Divide 360° by the angle. The result counts the thing and its pictures together.

- An *even* whole number: the pictures close for every thing.
- An *odd* whole number: they close only for a thing that is the same on both sides of the line that halves the angle.
- *No* whole number: the pictures of one arm never close.

Only a thing that already has the turns of a finer star escapes from the last line. A piece of a circle about the hinge is one: it closes at every angle.
:::

::: figure fig:kal-angles {fig=f7-01-angles-that-close width=0.85}
The number 360° divided by the angle. Where the curve meets a whole number, the pictures of an even thing close. The filled points are the even numbers, which close for every thing.
:::

::: example ex:kal-hinge (Which angles close?)
| Angle | 360° / angle | closes for |
| --- | --- | --- |
| 90°, 60°, 45°, 36°, 30° | 4, 6, 8, 10, 12 | every thing |
| 72°, 40° | 5, 9 | a thing with two like halves, on the middle line |
| 70°, 50° | 5.14, 7.2 | no single arm or letter |

*Why ten moves at 72°?* By @prop:kal-two-mirrors the two mirrors make a turn of $2 \times 72° = 144°$. Do it again and again: 144°, 288°, 432° which is 72°, 216°, 360°. So the turn by 72° is among them, and there are five turns with $E$. With them come five mirrors. A picture that closes for every thing would need ten slices, but there is room for five only.
:::

This is more than a toy. Two mirrors at the angle of 180° divided by a whole number, and all that follows from them: this gives the moves of every star with equal arms. At 60°, for example, it gives the six moves of ammonia, seen from above.

::: check chk:mirrors
1. Look at @fig:kal-mirror-or-turn. In which pairs is the second flag a mirror image that no turn on the paper can make?
2. How many mirrors has $\ce{BF3}$? Do not forget the one that moves no atom.
3. Two mirrors stand at 45°. By which angle does a thing turn when it goes through the first and then through the second?
4. At which angles between 100° and 130° does the hinge close, and for which things?
:::

A mirror needs a plane. The next move needs only a point.
