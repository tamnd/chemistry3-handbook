---
title: A gap and a die
---

**Not yet tested by a person.** The numbers in "Compare" come from a program that followed the printed list. If you do the lab, tell us what you got and how long it took. We think of 40 minutes.

Now you move the empty place yourself. A die says which neighbour jumps in.

::: lab lab:hop-a-gap-and-a-die (A gap and a die) {kind=activity kit=kitchen,models materials="dice 1 piece, paper 1 piece"}

**The question.** An empty place makes 16 hops without a plan. Ten of them do this. How large is the mean of the *squares* of their distances from the start, in steps? I expect ______.

You need a print of @fig:hop-lab-board and a pencil. You can work with the printed list below, and then you need no die. If you want to throw, take one die, 12 mm or more from face to face.

::: safety {}

- **Small parts choke.** A die fits into a small throat. So throw it only when no child under six years and no animal is in the room, and put nothing into the mouth. If you cannot have this, use the printed list.
- **Look for it:** have the die in your hand before and after, for a die on the floor makes a person fall.
- **The die:** an ordinary one, whole, with no magnet and no battery in it.
- **Eyes and heat:** safety glasses are not needed. Nothing is heated, and no substance is used.
- **Throw away:** the die goes back into its closed box, and the sheet goes to the waste paper.
- **Help:** when somebody cannot breathe, call the emergency number at once. Write the number here before you begin: ____________.

:::

*Walk on the net*

1. Begin at the ring. Each throw moves the empty place by one step, as the six arrows show. Draw walk 1 with its 16 throws.
2. Do walk 2 from the same ring. If you come to the border, draw a few dots more.

*Count, and do not draw*

3. The order of the throws does not matter for the end. So count for each walk how often each number came. Let $n_1$ be the number of ones, and so on. Then compute
$$ a = n_1 + n_6 - n_3 - n_4 , \qquad b = n_2 + n_3 - n_5 - n_6 . $$
The end lies $a$ steps to the right and $b$ steps in the direction of the 2. Check this with your two drawings.
4. Compute $a^2 + ab + b^2$ for all ten walks. This is the square of the distance from the start, in steps.
5. Take the mean of the ten numbers.

*Now with a field*

6. Use the same throws again, but each 4 counts as a 1. So the place on the right wins against the place on the left.
7. Compute $a + b/2$ for each walk. This is how far the empty place is to the right of its start. Take the mean of the ten numbers.
:::

::: figure fig:hop-lab-board {fig=m2-11-lab-gap-with-a-die width=1}
Left, the six directions. Right, the net with the first eight throws of walk 1.
:::

| Walk | Throws | Walk | Throws |
| --- | --- | --- | --- |
| 1 | 4544 5522 5465 2143 | 6 | 4464 4156 2633 1331 |
| 2 | 2156 6154 4665 6251 | 7 | 4122 6111 4426 5245 |
| 3 | 5111 2251 4345 2526 | 8 | 2624 6414 4213 5312 |
| 4 | 3416 1463 4516 3325 | 9 | 2456 5112 2431 5334 |
| 5 | 3115 1413 4116 1221 | 10 | 1112 5621 5335 4254 |

The digits come from a program that throws a die. It was the first list that it made.

## Compare {#sec:hop-die-compare}

| Walk | $a$ | $b$ | Square of the distance | To the right | To the right, with the field |
| --- | --- | --- | --- | --- | --- |
| 1 | −4 | −2 | 28 | −5 | 5 |
| 2 | 6 | −7 | 43 | 2.5 | 6.5 |
| 3 | 2 | 0 | 4 | 2 | 6 |
| 4 | −1 | 0 | 1 | −1 | 5 |
| 5 | 5 | 2 | 39 | 6 | 10 |
| 6 | −2 | 1 | 3 | −1.5 | 6.5 |
| 7 | 2 | 0 | 4 | 2 | 10 |
| 8 | −1 | 3 | 7 | 0.5 | 8.5 |
| 9 | −2 | 2 | 4 | −1 | 5 |
| 10 | 1 | 0 | 1 | 1 | 5 |

*Without a field.* The mean of the squares is 13.4. The law says 16, one for each hop. With only ten walks this is good agreement. In nine of ten labs the mean will lie between 8.8 and 24.9. A typical distance is $\sqrt{16} = 4$ steps, although the empty place made 16.

*Look at single walks.* Two of them ended one step from the start, and one is more than six steps away. No walk tells you what the next one will do.

*With the field.* The mean way to the right is 6.75 steps. The rule should give $16 \times 2/6 = 5.33$ steps, for two throws in six have no partner any more. In nine of ten labs the mean lies between 4.0 and 6.7, so this list is a little out of the ordinary.

*And the charge?* The empty place goes to the right, because ions from the right jump into it. So the positive ions go to the *left*. A field that does this points to the left.

## What this lab leaves out {#sec:hop-die-out}

*The field is far too strong.* Here it turns every 4 into a 1. In a real crystal fewer than one hop in a million is turned (@sec:hop-tilt). You would need a long list.

*The net is flat.* It is a true layer of salt, cut across the corner of the cube, with all sodium ions of the layer. But in the crystal there are six more neighbours, three above and three below. The rule for the squares stays the same.

*There is one empty place.* When there are many, they meet. Ions with a charge also feel each other, and a die feels nothing.
