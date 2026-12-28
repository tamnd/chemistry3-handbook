---
title: Quartz that ticks
---

A cheap watch loses less than a second in a day. Inside it a tiny fork of quartz swings 32 768 times in each second. Why quartz? Why not a fork of salt, or of glass? And would the fork still work if it were hot?

## One push and one arrow {#sec:flp-push}

You met the first part of the answer in Volume F7. Press a crystal between two metal plates. If one plate becomes positive and the other one negative, the push has made an *arrow* of charge in the crystal. This is piezoelectricity (@sec:fbd-push).

You do not have to calculate to see who can do it. Take a move that leaves the crystal unchanged. When it leaves the push unchanged too, it must also leave the arrow unchanged, because nothing is different. So the way is always the same: *look for one move that keeps the crystal and the push, and turns the arrow around.* If there is one, the arrow is zero.

A centre of inversion is such a move for every push. It exchanges the two forces, so the push looks the same, and it turns each arrow around. A crystal with a centre gives no voltage, however hard you press it (@prop:fbd-voltage). This throws out salt, and the cube of barium titanate, and caesium chloride. Glass goes too. It has no moves at all, but in glass the small arrows point in all directions, and in a large piece they add up to nothing.

::: figure fig:flp-centre {fig=m2-14-with-a-centre-nothing width=1}
The same push from left and right on three crystals. In cold quartz an arrow is left. In hot quartz and in salt a half turn of the picture leaves the crystal and the push as they are, and it would turn the arrow around. So there is none.
:::

## The hot form is silent {#sec:flp-silent}

Quartz in the cold has a threefold axis along the crystal and three half turns across it, six moves in all, and no centre. A plate that is pressed along one of the axes of the half turns gives 2.31 pC for each newton [@aktas2021]. The watch lives on this number (@ex:fbd-quartz-numbers).

Now heat the plate over 573 °C. Nothing melts and no bond breaks. The tetrahedra stand straight, that is all. What does the plate do when it is pressed?

::: proposition prop:flp-hot-quartz (Hot quartz pressed along an axis) {lean="none: follows in three sentences from the moves of the hot form and the picture of two forces"}
Hot quartz gives no voltage when it is pressed along its main axis or along one of the half-turn axes across it.
:::

::: derivation der:flp-hot-quartz (One more move is enough) {lean="none: three sentences on moves that keep a push, with no calculation"}
The hot form has a sixfold axis along the crystal. Three steps of 60 degrees are a half turn, so the hot form has a half turn about its main axis. The cold form did not have this move.

*A push along x, across the crystal.* The half turn about the main axis exchanges the two forces, so the push stays the same. It turns an arrow along $x$ around. In the cold only an arrow along $x$ was allowed, and all moves of the cold form are still there. So nothing is left.

*A push along the main axis.* It gave nothing in the cold, for a reason that is still true (@ex:fbd-quartz-numbers).
:::

So a lean of the tetrahedra by a few degrees makes the voltage, and it goes when the lean goes. So is each push on hot quartz without effect? No. It still has no centre. A push that goes askew, and slides one layer over the next, may still make an arrow. But the plate that worked in the cold is silent.

This is a fine example of what one learns from symmetry. We did not use one number about silicon or oxygen. And we also got no number. *That* a voltage is allowed comes from the moves. *How large* it is, somebody has to measure.

## A second made of 32 768 parts {#sec:flp-watch}

The effect works backwards, too. A voltage makes the crystal a little longer or shorter. Put a voltage on a fork of quartz, and its arms bend. Take it away, and they swing back, and as they swing they make a voltage that a small circuit can count.

::: figure fig:flp-watch {fig=m2-14-watch-crystal width=1}
Three steps into a watch: the watch, the fork in its small can, the tetrahedra. The size of the fork is a few millimetres. Leave a watch closed, because its button battery is dangerous when a child swallows it.
:::

The circuit does the simplest thing one can do with a count. It halves it. After the first halving there are 16 384 beats in a second, then 8192, and so on. Fifteen halvings of 32 768 give 1, because $32\,768 = 2^{15}$ [@wikipediaquartzclock2026].

::: example ex:flp-watch (What one lost beat costs)
*A fork loses one beat in each second, so it makes 32 767 and not 32 768. How much is the watch wrong after a day, and after 30 days?*

*The share.* $1/32\,768 = 3.05\times10^{-5}$, or 30.5 parts in a million.

*A day* has 86 400 s, so the error is $86\,400 \times 3.05\times10^{-5} = 2.6$ s. In 30 days it is 79 s.

*Back.* A usual watch is wrong by about 15 s in 30 days [@wikipediaquartzclock2026]. That is five times better. So its fork keeps the count to about one beat in five seconds.
:::

What can make a fork go wrong? The temperature. The fork is cut so that its count has a flat top near 25 °C, about the temperature of a wrist. At a distance of $\Delta T$ from the top it loses 0.035 parts in a million times $(\Delta T)^2$ [@wikipediaquartzclock2026]. In a drawer at 5 °C this is $0.035\times20^2 = 14$ parts in a million, and the watch loses 1.2 s in a day. So wear it.

One temperature a fork must never see, and you know which one. A crystal that has gone over 573 °C and back is cold quartz again. Still it may be spoiled as a clock [@wikipediacrystaloscillator2026]. How can that be, when everything leans again as before? Take the question with you into the next section.

::: check chk:flp-which-can
::: figure fig:flp-check-can {fig=m2-14-check-which-can width=1}
Parts of four crystals. In B the small ion sits a little above the middle of its cell. C and D are two atoms of a crystal with their neighbours, in C all atoms are of one kind.
:::

1. Which of the four crystals in @fig:flp-check-can can give a voltage when they are pressed? Look for a centre first. It need not lie on an atom.
2. B turns into a cube when it is heated, with the small ion in the middle. What does this do to the voltage?
3. Somebody presses cold quartz along its main axis and gets nothing. "So my crystal is glass", he says. What do you tell him?
4. Why does the inversion never help you to rule out a push on *cold quartz*?
:::
