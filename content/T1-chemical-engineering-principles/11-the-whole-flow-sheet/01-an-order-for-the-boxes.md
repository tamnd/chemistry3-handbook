---
title: An order for the boxes
---

You get dressed in the morning. The socks come before the shoes, and the shirt can come before both or after both. Nobody has told you the order. It follows from what needs what.

A flow sheet is like this. Each box needs its inlets. If you know them, you can calculate the box, and then you know its outlets. They are the inlets of other boxes. So what can you calculate first?

::: figure fig:wfs-look-here-first {fig=t1-11-look-here-first width=1}
Look here first. A loop, and a pair of scissors on one arrow. Behind the cut the loop is a row.
:::

In a row of boxes you begin at the left end. In a loop there is no left end, and you have to make one (@fig:wfs-look-here-first). But do not take out the scissors too early. In most plants only a few boxes stand in a loop, and all others can be solved without any guess.

## Strike out what is solved {#sec:wfs-strike-out}

Here are two rules, and they are all you need.

1. Look for a box of which you know all inlets. Give it the next number, and strike it out. Its outlets are known now. Look again.
2. If no such box is left, stand on any box that is not yet struck out and walk *backwards*, against an arrow that you do not know. Go on until you come to a box where you have been. You have found a loop. Put a line round its boxes, call them one big box, and go back to rule 1.

Why backwards? Because you ask each box: "What are you still waiting for?" It points to another box, and that one waits too. If nobody can ever begin, the waiting has to come round to itself.

::: example ex:wfs-order (A mill for old paper)
*The question.* A mill makes new paper from old paper. It has ten boxes, and we have made its sheet simpler than any real one. Which box do you calculate first, and which ones hang together?

| Box | What it does | It needs what comes from |
| ----------- | -------------------------------- | ------------------ |
| A shred | cuts the old paper | outside |
| B soak | stirs it with water | A and D |
| C sieve | takes out clips and plastic | B |
| D thicken | presses water out, and sends it back to B | C |
| E blend | adds starch | D |
| F spread | makes a thin wet sheet | E and H |
| G press | presses the sheet | F |
| H tank | collects the water of F and G, and sends it back to F | F and G |
| I dry | drives off the rest of the water | G |
| J wind | winds up the roll | I |

*Rule 1.* A needs only what comes from outside. It is number 1. Strike it out. Now B has one known inlet and one unknown inlet. Nothing else is ready.

*Rule 2.* Stand on B. It waits for D. D waits for C. C waits for B, and there we have been. So B, C and D are a loop, the *first group*. All that this group needs from outside comes from A, and we know it. It is number 2.

*Rule 1.* When the group is solved, E is ready, number 3. Then F waits for H.

*Rule 2.* F waits for H, H waits for G, G waits for F. The second loop is F, G and H, number 4.

*Rule 1.* I is number 5 and J is number 6.

*Answer.* Ten boxes, six turns. Four boxes can be solved one after the other without a guess. Only two groups need the scissors, and you never have to cut both at the same time.
:::

::: figure fig:wfs-order-of-ten-boxes {fig=t1-11-order-of-ten-boxes width=1}
The ten boxes of @ex:wfs-order with the number of their turn. A band lies round each loop.
:::

Look at the two loops in @fig:wfs-order-of-ten-boxes. Which one do you have to solve first? It is the left one, because the right one gets its feed from it. The other way round is not possible: nothing runs from the right loop to the left one.

And now somebody saves water. He lays one more pipe, from the tank H back to the box B. It is a good idea, and real mills do it. But look what it does to your order. B waits for H now, H waits for G and F, F waits for E, E waits for D, and D waits for C and B. *One* pipe, and seven boxes hang together. You will meet this often: each pipe that saves something ties the plant together.

## Where to cut {#sec:wfs-where-to-cut}

::: definition def:wfs-tear-stream (Tear stream) {lean="none: a definition of a word, with nothing to prove"}
A **tear stream** is a stream of a loop at which you cut the loop in thought. You guess what flows in it, and with this guess the boxes of the loop can be solved one after the other.
:::

The plant does not notice your cut. It is made on paper only. The gas flows on while you think.

You need enough cuts to open every loop, and you should not make more. For each cut you have to guess a whole stream, and every guess has to be made better.

::: figure fig:wfs-two-loops-that-share {fig=t1-11-two-loops-that-share width=1}
Two loops that share one arrow. A cut at the shared arrow opens both. A cut at any other place opens only one.
:::

In @fig:wfs-two-loops-that-share two loops run through the same arrow for a while. Cut there, and one pair of scissors is enough. How do you find such an arrow? Write each loop as a list of its arrows, and look for one that stands in both lists.

Which arrow of one loop is the best? In the ammonia loop there are four candidates, the streams 2, 3, 5 and 7.

::: figure fig:wfs-four-places-to-cut {fig=t1-11-four-places-to-cut width=1}
Four cuts of the same loop, and how many numbers each of them makes you guess.
:::

Count what you would have to guess (@fig:wfs-four-places-to-cut). Stream 2 has nitrogen, hydrogen and argon. These are three numbers. Stream 3 has ammonia as well, so it needs four. The streams 5 and 7 have three each. In our plant nitrogen and hydrogen stay together as one to three, so you save one number each time: three guesses in stream 3, and two in each of the others.

We take stream 7, the recycle. It has only two numbers, and it stands just before the point where the fresh gas comes in. So the first box behind the cut gets one inlet that we know for sure.

## Count the whole plant once {#sec:wfs-count}

Must one guess at all? In principle you can write down *all* equations of the plant and solve them at once. Let us count whether there are enough.

::: figure fig:wfs-count-of-the-whole {fig=t1-11-count-of-the-whole width=1}
The count for the whole ammonia plant. On the left stand the numbers that nobody knows yet, and on the right the equations of each box.
:::

Read @fig:wfs-count-of-the-whole from the left. The streams 2 to 7 hold 17 unknown numbers, and how much reacts is number 18. On the right each box gives one balance for each substance that runs through it. The reactor also has its rule, one fifth in each pass. The split has three rules more: a fortieth of the gas leaves, and the composition is the same on both sides, which counts twice. Together these are 18 equations. As many as unknowns, so nothing is free, and nothing is said twice.

Eighteen equations at once are a job for a machine. Some programs for plants do work like this, and others go round the loops as you will do now. For a person with a pencil the choice is easy: two guesses, or eighteen equations?

::: figure fig:wfs-check-where-to-cut {fig=t1-11-check-where-to-cut width=1}
Check question. Five boxes and two loops. Is there one arrow at which a cut opens both?
:::

::: check chk:wfs-order
1. Answer the question of @fig:wfs-check-where-to-cut.
2. In @ex:wfs-order the water from the tank H goes to the sieve C and no longer to F. Which boxes hang together now?
3. A box of the row gets a second inlet with fresh water, and you know how much it is. Does the order change?
4. Somebody says: "I cut all arrows of the loop, then I need not go round." What is wrong with this plan?
:::
