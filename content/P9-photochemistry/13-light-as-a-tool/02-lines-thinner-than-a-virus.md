---
title: Lines Thinner Than a Virus
---

A film keeps light and dark. A chip needs more. It needs a wall that stands here and does not stand there, with an edge between them. *How does light cut?*

## A picture in a layer {#sec:lgt-resist}

The trick is an old one. Cover the thing with a thin layer that light can change. Send light through a pattern. Take away the part of the layer that has changed, or the part that has not. What is left protects the ground below it, and the bare places can be worked on (@fig:lgt-mask).

::: figure fig:lgt-mask {fig=p9-13-mask-light-resist width=1}
Four pictures of one idea. A layer lies on the ground, light falls through a pattern, one part of the layer leaves, and the pattern stands in the layer. No steps to follow, only the idea.
:::

::: definition def:lgt-photoresist (Photoresist) {lean="none: a definition, with nothing to prove"}
A **photoresist** is a layer that dissolves differently after light than before. If the lit part goes away, one calls it *positive*. If the lit part stays, one calls it *negative*.
:::

How fine can the lines be? Light is a wave, and a wave cannot draw lines much finer than itself. So the machines went to shorter and shorter waves: 248 nm, 193 nm, and now 13.5 nm [@wikipediaeuv2026]. A photon of 13.5 nm brings 92 eV, forty times as much as a photon of green light. Such light goes through nothing, not even through air. The whole machine must be empty of gas. It is a matter for factories, and its light hurts eyes and skin like all ultraviolet light.

## One photon, many cuts {#sec:lgt-acid}

A machine that draws lines must be quick. So few photons must be enough, and here the third question of this chapter comes in: what makes the small first step large?

In 1982 Hiroshi Ito, Grant Willson and Jean Fréchet had an answer [@wikipediaphotoresist2026]. The layer is a polymer with a small group on each unit of its chains. With the groups the chain does not dissolve in a basic liquid. Without them it does. Now put a little of a second substance into the layer, one that falls apart in light and leaves a strong acid. The acid cuts a group off. In the end the acid is there again, and it cuts the next one (@fig:lgt-acid).

::: figure fig:lgt-acid {fig=p9-13-acid-does-the-rest width=1}
One photon makes one acid, and the acid makes many cuts. It wanders from group to group and comes out of each cut unchanged. The number of groups here is a drawing and no measurement.
:::

So the photon makes a *catalyst*, and the catalyst makes the change. The yield of the acid is one or less for each photon of 193 nm. The yield of the cuts can be much more than one. The rule of @sec:qyd-three-ways holds here too: a large yield means that there is something behind the light.

What does the gain cost? The acid walks. If it makes a hundred cuts, some of them are a few nanometres away from the place where the photon fell. The edge of the line gets soft. In a film this does not matter so much, for the bath stops at the edge of the grain. *A tool with a large gain needs a wall that ends it.*

## Count, and see the chance {#sec:lgt-scatter}

Now back to your prediction. Suppose that on average 20 photons fall on each square nanometre. Is it always 20?

No. Each photon falls where it falls and knows nothing of the others. So one spot gets 14 and its neighbour 25. You have met this law in the counting of rare events (@eq:cha-poisson).

::: law law:lgt-photon-noise (Photons scatter like a count) {evidence=lab:lgt-photons-on-a-spot lean="none: the spread of the law for rare events, checked where it has its home in F1"}
Let photons fall independently of each other, and let a spot get $n$ of them on average. Then the numbers on many such spots scatter with the standard deviation $\sqrt{n}$. As a share of the mean this is
$$ \frac{\sqrt n}{n} = \frac{1}{\sqrt n} . $$ {#eq:lgt-scatter}
:::

::: example ex:lgt-spot (Twenty photons on a square)
*The question.* The dose is 30 mJ for each square centimetre, a value that is used in factories [@wikipediaeuv2026], and the light has 13.5 nm. How many photons fall on a spot of 1 nm², and how much does this number scatter? What about a spot of 5 nm by 5 nm? And what if the same energy comes as light of 193 nm?

*Guess first.* You did, in the opening of this chapter.

*Work.* One photon of 13.5 nm has $E_\mathrm{ph} = hc/\lambda = 1.47 \times 10^{-17}$ J. A square nanometre is $10^{-14}$ cm², so it gets $30 \times 10^{-3} \times 10^{-14} = 3.0 \times 10^{-16}$ J.
$$ n = \frac{3.0 \times 10^{-16}\ \mathrm J}{1.47 \times 10^{-17}\ \mathrm J} = 20 $$
The scatter is $1/\sqrt{20} = 0.22$. So 22 percent, and *(b)* was the answer.

On 25 nm² we expect $25 \times 20.4 = 510$ photons. They scatter by $1/\sqrt{510} = 0.044$, or 4.4 percent.

A photon of 193 nm has 14.3 times less energy. So the same energy brings 14.3 times as many photons, 291 on 1 nm². They scatter by 5.9 percent.

*Look back.* The larger photon draws a finer line, and it brings more chance with it. Both follow from the same fact, that a photon of a short wave has much energy.
:::

::: figure fig:lgt-rough {fig=p9-13-few-photons-rough-lines width=1}
A line that is written with 5, 20 and 80 photons on each square, on average. A program has thrown them by chance. A square turns dark if it gets at least half as many as the mean. The line is the same three times, and only the dose differs.
:::

What does the scatter do to a line? Look at @fig:lgt-rough. Along the edge a spot stays although it should go, and another one goes although it should stay. The edge gets rough. If a line is only some dozen atoms wide, a bite in its side can cut it.

How bad is it? A team worked this out with a computer model of lines that lie 36 nm apart, written with light of 13.5 nm [@parklines2025]. They let only the photons be random. With 40 mJ for each square centimetre the width of a line wavered by 2.2 nm. With half the dose it wavered by 7.9 nm. Then they let only the molecules of the layer be random, for they too lie where they lie. The two numbers were 2.1 and 3.8 nm. At the low dose the photons were the larger trouble. This is a model and no measurement, but it says which way things go.

So whoever draws with light has three wishes: fine lines, smooth lines and little light. One can have two of them. More light makes the lines smooth, and then the machine is slower and needs more power. More gain saves light, and then the acid walks farther. No cleverness gets around @eq:lgt-scatter. *A picture that is made of few things cannot be smooth.*

::: figure fig:lgt-check-scatter {fig=p9-13-check-scatter width=1}
For @chk:lgt-scatter. How often a spot gets so many photons, for three spots A, B and C with different means. Computed with the law for rare events.
:::

::: check chk:lgt-scatter
Look at the three spots in @fig:lgt-check-scatter.

1. Read the mean of each spot.
2. Which spot has the widest curve in photons? Which one has the widest curve as a share of its mean?
3. A spot fails if it gets less than half of its mean. For which one does this happen most often?
4. The spots A and C get the same dose for each square nanometre. How much larger is C?
:::

The three questions once more. *Who takes the photon?* A substance in the layer, or at 13.5 nm any atom. *The first step?* An acid is born. *What makes it large?* The acid is a catalyst, and it cuts group after group. We leave out how such a layer is made and worked. This book has no recipe for it.
