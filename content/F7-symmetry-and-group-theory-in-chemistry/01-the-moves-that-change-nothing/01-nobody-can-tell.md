---
title: Nobody can tell
---

Play the game with a paper windmill, the kind that children put on a stick. It has three equal blades, and each blade is bent to the same side. We look at it from the front.

## A move, and what counts as one {#sec:kal-move}

::: figure fig:kal-game {fig=f7-01-turn-it-while-i-look-away width=1}
The game with a windmill of three blades. Before, with closed eyes, and after. One blade has a small mark that only your friend can see.
:::

Your friend turns the windmill by one third, 120°. Every blade goes to the place of the next one. You see no difference. The same happens at two thirds, 240°. At three thirds each blade is back at its own place, and this is the same as doing nothing. At all other angles you see at once that something was done.

What if your friend turns it by 480°, once round and then by one third? You can see only the end. The end is the same as for 120°, and the way does not matter. So 120° and 480° are one move, and not two. In the same way a third to the left is two thirds to the right.

::: definition def:kal-move (A move of a thing) {lean="none: a definition, with nothing to prove"}
A *move* of a thing brings every point of it to a place, so that

- all distances between its points are the same as before, and
- the thing covers itself: at each place where there was something, there is now something of the same kind.

Two moves are the same when every point ends at the same place. The long name in books is **symmetry operation**.
:::

The first line forbids to bend, to stretch and to break. The second line is the game. For a molecule, "of the same kind" means that hydrogen comes to where hydrogen was, and nitrogen to where nitrogen was. We take the atoms at rest, at the middle of their vibration. What happens when they move is a question for later chapters.

By this definition, "do nothing" is a move. All distances stay, and the thing covers itself. It gets a letter of its own, $E$. You could think that this is a trick of people who like tidy lists. But without $E$ the counting goes wrong everywhere. The windmill has three moves: $E$, one third, two thirds. Three is also the number of its blades, and this is no accident. Look at the blade with the hidden mark. It can end at three places, and each place belongs to one move.

::: figure fig:kal-nothing {fig=f7-01-do-nothing-counts width=1}
Four things with their turns on the table. "Do nothing" stands first in every row, and a thing that has no other move has the number 1 and not 0.
:::

::: example ex:kal-card (A card in its frame)
A square card is blue on one side, and the blue side must be up.

*The marked corner.* Think of a small dot in one corner. It can come to 4 corners. After that, all other corners have their places too. So there are 4 ways: do nothing, 90°, 180° and 270°.

*Blue on both sides.* The dot can still come to 4 corners. But for each of them you can now also turn the card over. So there are $4 \times 2 = 8$ ways.
:::

::: figure fig:kal-card {fig=f7-01-card-in-its-frame width=1}
The four ways of the card with one blue side, and the four more that you get when both sides are blue. The dot follows one corner.
:::

Did you write 4 and 8? If you wrote 1 and 2, you counted looks: the card looks the same each time. That is the point of the matter: the ways differ, and the looks do not.

## Two kinds of moves for a flat thing {#sec:kal-flat}

Turn the windmill as you like, and one thing never happens. The blades never bend to the other side. For that you would need its mirror image, a windmill that somebody made the other way round. A mirror picture keeps all distances too (@sec:vec-mirror). So it passes the first line of @def:kal-move. Whether it passes the second line depends on the thing.

::: figure fig:kal-propeller {fig=f7-01-propeller-has-no-mirror width=1}
Three turns that fit, and a mirror that does not. The mirror image of the windmill has its blades bent to the other side, and no turn on the table lays it over the first one.
:::

The windmill fails. A plain star with three equal arms passes: a line along one arm is a mirror line, and there are three such lines. So the star has six moves in its plane, and the windmill has three.

Look at the two again. Is the windmill less symmetrical? It has fewer moves, and this is all that the word "less" can mean here. But the windmill has three moves although its left side is not its right side, in no direction at all. If you want to see symmetry only where a mirror fits, you miss it here.

A capital letter is a good thing to practise on. We draw it as a flat shape with equal strokes. The letter E, for example, has two moves: $E$, and a mirror on the middle line that lies flat. (The move and the letter share a sign here. That is bad luck.)

::: figure fig:kal-letters {fig=f7-01-check-count-the-letters width=0.8}
For the check: five letters as flat shapes. The O is longer than it is wide.
:::

::: check chk:nobody-can-tell
1. How many moves has each of the letters in @fig:kal-letters, as a flat shape? Turns and mirrors count, and $E$ too.
2. A friend says: "The letter F has no symmetry at all, so its number is 0." What is wrong?
3. A windmill has five equal blades, all bent to the same side. How many moves has it in its plane? And a star with five equal straight arms?
4. Your friend turned a wheel with eight equal spokes by 405°. Can you tell? Which angle under 360° is the same move?
:::

You can now count the moves of a flat thing. Molecules are not flat, and you can turn a thing in the hand about more than one line. So the next section asks where these lines are.
