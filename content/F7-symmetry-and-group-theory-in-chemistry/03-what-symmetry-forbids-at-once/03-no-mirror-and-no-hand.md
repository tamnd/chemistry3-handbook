---
title: No mirror and no hand
---

At the start you were asked if a molecule without a mirror plane must differ from its mirror picture. Most of the time it does. This section shows a thing where it does not. You can make it from a sheet of paper.

## Four flaps {#sec:fbd-four-flaps}

You know the paper with four flaps from @sec:kal-s4. It is a square with a narrow flap on each side. Each flap sits at the right end of its side, as you look at it from outside. The flaps are folded up, down, up, down.

Look for a mirror. One that stands upright and goes through the middles of two sides? It would carry a flap from the right end of its side to the left end. There is no flap at the left end. One that goes through two corners? It would carry an upper flap to the side of a lower one. The plane of the paper itself? It would turn all upper flaps into lower ones, at the same places. So there is no mirror. There is no centre either: the inversion would carry an upper flap to the opposite side and put it below. But the flap on the opposite side is an upper one.

::: figure fig:fbd-flaps {fig=f7-03-four-flaps-model width=1 interactive=four-flaps-model}
The paper with four flaps, tested with three mirrors and with the inversion. In each picture the flaps drawn with dashes show where the test would put them. None of the four tests ends with the same paper.
:::

A quick look now says: no mirror, no centre, so it has a hand. Do not trust the quick look. Make the mirror picture and see.

Think of a mirror that lies flat under the paper. In the picture each upper flap has become a lower one. The order is now down, up, down, up, and each flap still sits at the right end of its side. Turn this picture by 90° about the upright axis. The order is up, down, up, down again. The picture covers the paper.

::: figure fig:fbd-s4 {fig=f7-03-s4-covers-itself width=1 interactive=s4-covers-itself}
Left the paper, in the middle its picture in a mirror that lies flat, right the picture after a quarter turn. The last one and the first one are the same thing in the same position.
:::

We can check it with numbers. Let the middle of the square be the origin, and measure in half sides of it. The middles of the four free edges lie at
$$ (1\text{,}\ \qty{0.7}{}\text{,}\ h),\quad (-\qty{0.7}{}\text{,}\ 1\text{,}\ -h),\quad (-1\text{,}\ -\qty{0.7}{}\text{,}\ h),\quad (\qty{0.7}{}\text{,}\ -1\text{,}\ -h). $$
The flat mirror changes the sign of $z$. The quarter turn makes $(-y,\ x)$ from $(x,\ y)$. Follow the first point: $(1,\ 0.7,\ h)$ goes to $(1,\ 0.7,\ -h)$, and then to $(-0.7,\ 1,\ -h)$. This is the second point. The second one goes to $(-0.7,\ 1,\ h)$, and then to $(-1,\ -0.7,\ h)$, which is the third. The third goes to the fourth, and the fourth to the first. All four places are filled again.

So the list is $E$, $S_4$, $C_2$ and $S_4$ three times. The box is $\mathrm{S_4}$. It holds improper moves, and by @der:fbd-hand the paper has no hand. No mirror was needed for that.

## Is there such a molecule? {#sec:fbd-real-s4}

Nature seems to use this box rarely, but chemists have made such molecules on purpose. In 1955 McCasland and Proskow reported a compound whose molecule covers its mirror image and has no plane and no centre of symmetry. The title of their paper says it in these words [@mccasland1955]. A second paper on it followed in 1956 [@mccasland1956]. We have read only the titles.

Why should somebody take the trouble? Suppose that you believe the sentence: *no plane and no centre, so there are two forms*. A thousand molecules that fit do not prove it. One bottle with the opposite result ends it. So this is a good way to test a rule: look for the one example that should not exist.

You can draw a molecule of this kind yourself. Take the ring of cyclooctatetraene, $\ce{C8H8}$. It is not flat. It has the shape of a tub with the box $\mathrm{D_{2d}}$, the box of allene. Now put a fluorine atom in the place of every second hydrogen atom. Each mirror of the tub goes through the middles of two opposite double bonds. It carries an F to an H, so it is lost. The half turns across are lost too. $S_4$ carries the first carbon atom to the third, the third to the fifth and so on, always F to F. It stays.

Is a thing with $S_4$ always built of pieces up and down? Yes, in a sense. Go round the axis, and each piece is the mirror picture of the one before: left, right, left, right. That is the secret of the four flaps. The whole has no hand because its hands cancel in pairs. A problem at the end of the chapter asks for more.

## Which test is the right one? {#sec:fbd-tests}

::: figure fig:fbd-tests {fig=f7-03-test-by-mirror-fails width=1}
Four tests for a hand, and the thing at which each one fails. Only the last test has no such thing.
:::

Three tests are in use, and each of them is faster than the full one.

*"Look for an atom with four different groups."* It fails in both directions. Penta-2,3-diene has no such atom and has a hand. The *meso* form of tartaric acid has two such atoms and has no hand (@sec:han-meso).

*"Look for a mirror."* If you find one, you are done: no hand (@der:mir-plane). If you find none, you know nothing yet. The four flaps have none, and a molecule with only a centre has none.

*"Look for a mirror or a centre."* This one fails only at the boxes $\mathrm{S_4}$, $\mathrm{S_8}$ and their like. You may work for years and not meet one. But now you know where the hole is.

*"Look for any improper move."* This is the full test. By @der:fbd-hand it cannot fail.

The first three are good for a quick look. When it matters, take the full one.

::: figure fig:fbd-s4-or-not {fig=f7-03-check-s4-or-not width=1}
For the check: three square sheets with four flaps each, seen from the top. A plus marks a flap that goes up, a minus one that goes down.
:::

::: check chk:s4-or-not
1. In @fig:fbd-s4-or-not, which sheet has $S_4$ and no mirror? Which one has a hand? Which one has mirrors?
2. For the sheet with a hand: what does its mirror picture look like, and why does no turn help?
3. A friend says: "I looked at the molecule for ten minutes and found no mirror, so I need two bottles, one for the left and one for the right form." What do you ask him?
:::
