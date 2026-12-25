---
title: Go and Stop
---

How can two things start together, move in the same water, and end in two places? You know the answer from any long walk with a friend.

## Two walkers and many benches {#sec:ppr-benches}

Two people walk along a river. They walk side by side, step for step, and at the same speed. But there are benches on the way. One of them sits down on nearly every bench. The other one looks at the view for a moment and walks on.

::: figure fig:ppr-benches {fig=a3-08-walk-and-bench width=1}
Two walkers with the same speed. One sits down more often, and after an hour she is behind.
:::

After an hour there is a long gap between them. Did the first one walk faster? No, and you can check it with a film: whenever both are walking, both make the same way in each second. The gap in @fig:ppr-benches is made on the benches. It is a gap of *time*, and speed has nothing to do with it.

Put molecules in the place of the walkers. The water that climbs is the walk, and the paper is a row of benches. A molecule that floats in the water goes with it, exactly as fast as the water goes. A molecule that holds on to a fibre stands still. Then it lets go and floats again.

::: figure fig:ppr-three-views {fig=a3-08-three-views-paper width=1}
A strip in three views. The eye sees a place. The particles hold on and let go. The symbols count time.
:::

The two sides of this game have names, and you know them. The paper with everything that is fixed to it is the stationary phase (@def:tlc-stationary-phase), and the water that climbs is the mobile phase (@def:tlc-mobile-phase). In a laboratory you will hear one more word.

::: definition def:ppr-eluent (Eluent) {lean="none: a name for a liquid in a method"}
The **eluent** is the liquid that is chosen to carry the substances along a paper, a plate or a column. On the paper it is the mobile phase.
:::

So tap water is the eluent of our strip, and salted water is another eluent. The word says who does the carrying. It does not say how well.

## The diary of one molecule {#sec:ppr-diary}

Suppose that you could follow a single molecule and write down its place every few seconds. What would the diary look like?

::: figure fig:ppr-diary {fig=a3-08-one-molecule-diary width=1}
The diary of one molecule, a model with chance from a computer. Level pieces are stops on a fibre. The rising pieces follow the water.
:::

Look at the rising pieces of @fig:ppr-diary first. They are parallel to the line of the water, for a molecule on its way is as fast as the water around it. There is no quick piece and no slow piece. Then look at the level ones. They are of all lengths, because nobody tells a molecule when to let go.

The model has about a dozen stops, so that you can see them. A real molecule stops far more often. You will estimate the number in @exr:ppr-how-often, from nothing more than the width of a spot.

What about another molecule of the same colour? Its diary has other stops at other times. But both sit for about the same *share* of their time, because both are held by the same fibres in the same way. And this share is all that we need.

## A share of time {#sec:ppr-share}

::: figure fig:ppr-share {fig=a3-08-share-of-time width=1 interactive=go-and-stop}
Ten molecules of each colour at one moment. Of the lower colour four are in the moving water, of the upper colour eight. In the web edition you choose how long each colour stays, and the spots move.
:::

::: law law:ppr-share-of-time (The share of time) {evidence=lab:ppr-three-waters lean="none: a statement about a mean over many molecules, derived below"}
A substance that spends the share $p$ of its time in the moving liquid has gone, on average, the same share of the way of the front:
$$ R_\mathrm{f} = p. $$ {#eq:ppr-share}
This holds when the liquid fills the paper equally well from the start line to the front, and when the molecules change places so often that a mean has a meaning.
:::

One thing should worry you. Water does not climb with a constant speed. It runs up the first centimetre and creeps along the sixth. Is a share of the *time* still a share of the *way*?

::: derivation der:ppr-share (Why a slow front does no harm) {lean="none: an integral over any speed of the front"}
Let the water have the speed $v(t)$. It may change with the time as it likes. From the start to the end the front goes the way
$$ L = \int_0^{T} v\,\mathrm{d}t . $$
In a little time $\mathrm{d}t$ a molecule goes $v\,\mathrm{d}t$ when it is in the water, and nothing when it is held. Many molecules of one kind are in the water for the share $p$ of this little time. So their mean way is $p\,v\,\mathrm{d}t$, and in the whole run
$$ \bar{y} = \int_0^{T} p\,v\,\mathrm{d}t = p \int_0^{T} v\,\mathrm{d}t = p\,L . $$
Divide by $L$, and $\bar{y}/L = p$.
:::

The speed has dropped out. It may be quick or slow, on a hot day or a cold one, and the share stays as long as $p$ does. That is why $R_\mathrm{f}$ is a useful number and "24 mm" is not.

::: example ex:ppr-minutes (Minutes on the bench)
*The run of the opening question takes 15 minutes, and the front goes 60 mm. How long does a molecule of each colour float, and how long is it held? How fast is it on its way?*

*Solution.* The shares are $24/60 = 0.40$ and $48/60 = 0.80$. The first colour floats for $0.40 \times 15 = 6$ minutes and is held for 9. The second one floats for 12 minutes and is held for 3. While they float, both have the speed of the water, 4 mm per minute on average.

*Check.* $6 \times 4 = 24$ mm and $12 \times 4 = 48$ mm. (With a front that slows down this short check is only right if the stops are spread over the whole run, and they are.)
:::

So choice C was right. Nobody was overtaken by speed. And how were the other 24 mm lost? The first colour sat six minutes longer.

It is often handy to compare the two times with each other. For each minute of floating a substance is held for
$$ \frac{1 - p}{p} $$ {#eq:ppr-held}
minutes. That makes 1.5 minutes for the first colour and 0.25 for the second. The first one is held *six* times as strongly, although it went half as far. Keep this ratio in mind, for in Chapter 9 it gets a name.

::: remark rem:ppr-front
A front is honest only when the paper behind it is full. In real paper the water runs ahead in the finest gaps, and the wide ones fill later. Then there is a little less water near the front than farther down, and $R_\mathrm{f}$ comes out somewhat smaller than the share of time. This is our own reasoning, and we have no number for a coffee filter. For the rest of the chapter we take the two as equal.
:::

::: figure fig:ppr-check-faster {fig=a3-08-check-who-is-faster width=1}
Two diaries from a model, for @chk:ppr-faster.
:::

::: check chk:ppr-faster
1. In @fig:ppr-check-faster, which molecule is faster while it moves?
2. Read both shares of time from the picture.
3. A substance has $R_\mathrm{f} = 1$. What has it done all the time? And one with $R_\mathrm{f} = 0$?
4. You run the same strip on a cool day, and it takes 25 minutes instead of 15. The front goes as far as before. What do you expect for the two values of $R_\mathrm{f}$, and what must stay the same for that?
:::
