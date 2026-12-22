---
title: Turn It on Paper
---

Four people sit around a table, and in the middle stands a model of L-alanine. Each draws what he or she sees. Then they lay the papers side by side, as in @fig:dep-free. One has $\ce{CH3}$ at the left, one has it at the right, and one has it on a wedge. Are these drawings of one molecule? You know that they are, because all four looked at the same model. But most drawings reach you without their model.

::: figure fig:dep-free {fig=f4-06-turns-that-are-free width=1}
One molecule of L-alanine in four positions. No two drawings look alike, and all four are right.
:::

So here is the question of this section. You have two wedge drawings with the same four groups. Do they show one molecule, or a molecule and its mirror image?

## Moves that cost nothing {#sec:dep-free}

A molecule that you turn is still the same molecule. So each change on the paper that comes from a turn is free. There are three that you will use all the time.

*Turn the page as it lies on the table.* All lines go round together, and each keeps its kind. The second drawing of @fig:dep-free comes from the first in this way.

*Look from behind.* Left and right change places. What was near is now far, so each full wedge becomes a broken one and each broken wedge a full one. Both things happen at once. This is where most mistakes happen, and @fig:dep-flip shows why. If you change only the sides, or only the wedges, you have drawn the mirror image.

*Exchange the places of the two wedges, and keep their kinds.* The full wedge may stand at the left of the broken one or at the right of it. In space both bonds point to the same side of the page, and we only pulled them apart to see them.

::: figure fig:dep-flip {fig=f4-06-flip-the-page width=1}
From behind, two things change. With both changes you have the same molecule. With only one of them you have its mirror image.
:::

You can also put another pair into the page, as in the last drawing of @fig:dep-free. This is a free move too, but it is hard to do in the head. For such cases it is better to count.

## One exchange, two exchanges {#sec:dep-exchange}

Now do something that no turn can do. Imagine that the blue ball and the white ball of the clay model change places. On paper this takes an eraser and two seconds: @fig:dep-one. In a real molecule two bonds would have to break.

::: figure fig:dep-one {fig=f4-06-one-exchange width=1}
The groups $\ce{NH2}$ and H have changed places. At the right you see the first molecule above and the second one below, with the page from its edge. The page is a mirror between them.
:::

What have you made? Look at the page from its edge. The two groups in the page are where they were. The nitrogen was in front of the page, and now it is behind it, at the same distance. That is exactly what a mirror does. The page itself is the mirror.

::: derivation der:dep-exchange (What an exchange does)
Take a centre with four neighbours A, B, C and D, with equal angles between all bonds. Put a sheet through the centre, A and B. As you saw in @fig:dep-plane, C and D stand on the two sides of this sheet, each at the same angle to it. So a mirror in the sheet sends the place of C to the place of D and the place of D to that of C. It leaves A, B and the centre where they are.

Now exchange C and D. Each stands where the mirror would have put it. So the molecule after the exchange is the mirror image of the molecule before it. We could have started with any other pair, because the four places are alike.

A second exchange, of any pair, makes the mirror image of the mirror image. This is the molecule that you began with, perhaps in another position. So the rule is:

- an odd number of exchanges gives the mirror image;
- an even number of exchanges gives the molecule itself.
:::

::: lean der:dep-exchange
**A computer checked this.** Lean checked the rule for four bonds in space with the same angle between each two of them, and for any number of exchanges. One exchange does the same as a mirror. After an even number a turn brings the four groups to their new places. After an odd number only the mirror image fits, and no turn brings the groups there. The equal angles went in as they are. In a real molecule the angles differ a little, and the rule still holds, because no turn makes a left hand into a right one. But this is not a part of the proof.
:::

@fig:dep-two shows two exchanges in a row. After the second, all four groups are in new places. Nothing about the drawing looks like the start. Still it is L-alanine: compare it with the third drawing of @fig:dep-free.

::: figure fig:dep-two {fig=f4-06-two-exchanges width=1 interactive=exchange-counter}
Two exchanges. The discs show which two groups change places next.
:::

This gives you a way to compare any two drawings. Change one into the other by exchanges, one pair at a time, and count.

::: example ex:dep-count (Three exchanges)
Somebody has drawn a molecule with $\ce{NH2}$ and $\ce{CH3}$ on the plain lines, left and right, H on the full wedge and $\ce{COOH}$ on the broken one. Is it L-alanine?

Start from L-alanine: $\ce{CH3}$ and $\ce{COOH}$ on the plain lines, $\ce{NH2}$ on the full wedge, H on the broken one. We bring one group after the other to its new place, as in @fig:dep-count.

- $\ce{NH2}$ must go to the plain line at the left. $\ce{CH3}$ is there, so exchange these two. That is 1.
- $\ce{CH3}$ must go to the plain line at the right, where $\ce{COOH}$ is. Exchange them. That is 2.
- H must go to the full wedge, where $\ce{COOH}$ is now. Exchange them. That is 3, and $\ce{COOH}$ has arrived too.

Three is odd. The drawing shows the mirror image, D-alanine.
:::

::: figure fig:dep-count {fig=f4-06-count-the-exchanges width=1}
From L-alanine to the drawing of the example. You could take another way, with five exchanges. You will find none with two or four.
:::

You never need more than three exchanges, because after three groups are in place, the fourth has no other place to go.

## Why there are two and not more {#sec:dep-two}

Could there be a third alanine, which is neither of these? Count the ways to put four different groups on four places. The first has four places to choose from, the second three, the third two, and the last takes what is left: $4 \times 3 \times 2 \times 1 = 24$.

Many of these 24 are one molecule in different positions. How many positions are there? Any of the four groups can point up, and then you can turn the model about this group into three positions. That makes $4 \times 3 = 12$. So the 24 ways fall into two sets of 12: all the positions of the molecule and all those of its mirror image. There is no room for a third.

@fig:dep-orders shows the difference between the two sets at one glance. Hold the model so that the black ball points at your eye. Then go round the other three from blue to red to white. In one set you go with the clock, in the other against it. No turn of the model can change that, and one exchange always does.

::: figure fig:dep-orders {fig=f4-06-two-orders width=0.85}
Both models with the black ball toward your eye. The grey ball is hidden behind it.
:::

A thing that does not match its mirror image is called chiral, after the Greek word for hand. Here you need only the drawing. Chapter 11 gives each of the two hands a letter, and Volume O1, Chapter 6, tells what the hands mean for substances, for smells and for medicines.

When two of the four neighbours are equal, the picture changes. In dichloromethane, $\ce{CH2Cl2}$, exchange the two hydrogen atoms. You get the mirror image, says the rule. You also get what you had before, because the two atoms are alike. So this molecule is its own mirror image, and there is only one dichloromethane. For such a centre the wedges show the shape, but they do not have to tell two substances apart.

The rule speaks about one centre. In a molecule with two or more centres, you count for each centre. The mirror image of the whole molecule has an odd count at every one of them. If the count is odd at one centre and even at another, you have neither the molecule nor its mirror image. You have a third substance. The sugars in Section 6.5 differ in this way.

Now count for yourself. @fig:dep-same-or-mirror has five drawings for the first question below.

::: figure fig:dep-same-or-mirror {fig=f4-06-same-or-mirror width=1}
L-alanine in the frame, and five other drawings with the same four groups.
:::

::: check chk:turn
1. Which of the drawings A to E in @fig:dep-same-or-mirror show L-alanine, and which show its mirror image?
2. A friend turns the paper with a wedge drawing upside down on the table and says: "Now I have the mirror image." What do you answer?
3. A drawing has two centres, each with one full wedge. You draw the molecule as seen from behind. What happens to left and right, and what happens to the two wedges?
4. How many exchanges are needed at least to go from drawing A to drawing B?
:::
