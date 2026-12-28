---
title: Rough can be dry
---

The wax of a leaf, in a smooth piece, would hold water at an angle near 105°. The leaf of a lotus holds it at 163° [@ensikat2011]. No chemistry can bridge this gap, for hardly any smooth coat is cheaper than wax. So it must be the form of the floor. But why should a rough floor be drier? It has *more* surface, and more surface should hold more water.

It can go both ways. We take them one after the other.

## Follow the ground {#sec:wtn-follow-the-ground}

First let the water follow the ground and fill each valley. Then a piece of floor that looks like 1 mm² from above has more than that. Call the ratio $r_\mathrm{w}$: the true area divided by the area seen from above. For a smooth floor it is 1, and for a rough one it may be 2.

The rim moves on by a little. On the smooth floor it covers one square millimetre of dry solid, and it wins or loses $\gamma_\mathrm{sg}-\gamma_\mathrm{sl}$ for it. On the rough floor it covers $r_\mathrm{w}$ square millimetres. So it wins or loses $r_\mathrm{w}$ times as much. The surface of the water is the same as before.

::: theorem thm:wtn-wenzel (Wenzel: the valleys are full) {lean="none: it rests on the balance at the rim, which is a law of measured tensions"}
A liquid has the angle $\theta_\mathrm{c}$ on a smooth piece of a solid. On a rough piece with $r_\mathrm{w}$ times the area, and with all valleys full, it shows from afar the angle $\theta_\mathrm{c}^*$ with
$$ \cos\theta_\mathrm{c}^* = r_\mathrm{w}\cos\theta_\mathrm{c}. $$ {#eq:wtn-wenzel}
:::

::: proof
Seen from afar, the balance at the rim is $r_\mathrm{w}\gamma_\mathrm{sg} = r_\mathrm{w}\gamma_\mathrm{sl}+\gamma\cos\theta_\mathrm{c}^*$. With @eq:wtn-young, $r_\mathrm{w}(\gamma_\mathrm{sg}-\gamma_\mathrm{sl}) = r_\mathrm{w}\gamma\cos\theta_\mathrm{c}$.
:::

Look at the sign. If the cosine is positive, more area makes it larger, and the angle gets smaller. If it is negative, more area makes it more negative, and the angle gets larger. *Roughness does not choose a side. It makes the choice of the solid stronger* [@wenzel1936].

::: example ex:wtn-rough (Half as much area again)
Two solids have smooth angles of 70° and 110°. Both are roughened until they have 1.5 times the area. Which angles do they show?

*The one that likes water.* $1.5\times\cos 70° = 0.513$, so $\theta_\mathrm{c}^* = 59°$.

*The one that does not.* $1.5\times\cos 110° = -0.513$, so $\theta_\mathrm{c}^* = 121°$.

*Look back.* They started 40° apart and are now 62° apart. The same scratches made one wetter and the other drier.
:::

::: pitfall pit:wtn-rough-is-wetter (More area does not mean more wetting)
"A rough thing has more surface, so it holds more water." The first half is right. But each square millimetre of a waxy floor costs the water something. More area then means a higher bill, and the water covers less of the floor.
:::

Can this explain the lotus? Put its numbers in. From 105° to 163° the cosine must go from −0.259 to −0.956. The leaf would need 3.7 times the area. That may be so. But a second fact does not fit. If water filled all these valleys, it would touch a great deal of leaf, and a drop would hold on well. On the lotus it rolls off.

## On the tops {#sec:wtn-on-the-tops}

::: figure fig:wtn-two-ways-to-sit {fig=p8-03-two-ways-to-sit width=1}
The same floor and two ways to sit on it. On the left the water has filled the valleys. On the right it rests on the tops, with air below it.
:::

A drop does not have to go down into the valleys. On a waxy floor this costs energy. It can stay on top, like a mattress on a bed of nails. Under it there is then a little solid and much air.

::: figure fig:wtn-leaf-from-afar-and-near {fig=p8-03-leaf-from-afar-and-near width=1}
A lotus leaf in two steps. (b) Hills, one for each cell of the skin. The bar is 10 µm. (c) The top of one hill with its tubes of wax. The bar is 1 µm. Photographs with an electron microscope from [@ensikat2011].
:::

The leaf has about 3400 hills on each square millimetre. They are covered with tubes of wax that are a tenth of a micrometre thick. The tops are round, and not all of them are equally high [@ensikat2011]. A drop touches only the highest ones.

Let $f$ be the share of the floor, seen from above, on which water touches solid. On the rest it touches air. An interface of water with air costs $\gamma$, the full price. So over each square millimetre the water has $f$ parts of the usual exchange and $1-f$ parts of new surface to pay.

::: theorem thm:wtn-cassie (Cassie and Baxter: water on the tops) {lean="none: it rests on the balance at the rim, which is a law of measured tensions"}
A liquid rests on flat tops that take the share $f$ of the floor, with air between them. If the smooth solid has the angle $\theta_\mathrm{c}$, the drop shows from afar the angle $\theta_\mathrm{c}^*$ with
$$ \cos\theta_\mathrm{c}^* = f\,(1+\cos\theta_\mathrm{c}) - 1. $$ {#eq:wtn-cassie}
:::

::: proof
Let the rim move over one square metre of the floor. On the share $f$ dry solid becomes covered solid. That gives back $f(\gamma_\mathrm{sg}-\gamma_\mathrm{sl}) = f\gamma\cos\theta_\mathrm{c}$. On the share $1-f$ a new surface of water appears, and it costs $(1-f)\gamma$. From afar this looks like a floor with $\gamma\cos\theta_\mathrm{c}^* = f\gamma\cos\theta_\mathrm{c}-(1-f)\gamma$. Divide by $\gamma$.
:::

There is a shorter way to say it. Add 1 on both sides and multiply by $\gamma$. Then @eq:wtn-cassie says $W_\mathrm{a}^* = f\,W_\mathrm{a}$. The hold of the floor is the hold of the solid, times the share that is touched. The law was found for porous surfaces [@cassiebaxter1944].

::: example ex:wtn-tops (Wax with less and less to touch)
A wax has 105° when it is smooth. A drop touches it on 20 %, 10 % and 5 % of the floor. Which angles does it show?

*Compute.* $1+\cos 105° = 0.741$. So $\cos\theta_\mathrm{c}^*$ is $0.20\times0.741-1 = -0.852$, then $-0.926$ and $-0.963$. The angles are 148°, 158° and 164°.

*The lotus.* Go backwards from 163°. $f = (1-0.956)/0.741 = 0.059$. The drop touches six hundredths of the floor. The rest is air.

*Look back.* This is an estimate. The formula is made for flat tops, and the tops of the leaf are round and rough themselves.
:::

Now go back to the opening picture. The silver edge under the water in @fig:wtn-opening-lotus is this air. Light that comes from the water at a flat angle cannot get out into the air, and it is turned back as from a mirror. Hold a leaf of cabbage under water, and you see the same silver.

## Which way will it sit? {#sec:wtn-which-way}

A drop has two ways, and one of them is cheaper. Compare @eq:wtn-wenzel and @eq:wtn-cassie. The way with the smaller angle has the lower price. The tops win if

$$ r_\mathrm{w} > \frac{1-f\,(1+\cos\theta_\mathrm{c})}{-\cos\theta_\mathrm{c}} \qquad\text{for}\quad \theta_\mathrm{c}>90°. $$ {#eq:wtn-tops-win}

For the wax with 105° and $f = 0.10$ this is 3.6. A floor that is only a little rough gets its valleys filled. A floor with high and steep hills stays dry below. Wax without hills is not enough, and hills without wax are not enough either. With 70° the cosine is positive, and full valleys are always cheaper than air.

::: figure fig:wtn-rough-both-ways {fig=p8-03-rough-both-ways width=0.95}
The angle that is seen, against the angle on a smooth piece. The straight grey line is the smooth floor. The curve that crosses it at 90° is a floor with full valleys and 1.8 times the area. The upper line is a drop on tops with $f = 0.10$. Computed from the two laws.
:::

@fig:wtn-rough-both-ways is the whole section in one picture. Start at 90° and go to the left: roughness makes wet things wetter. Go to the right: it makes dry things drier. High up lies a second way, which only a dry solid with steep hills can keep.

A drop can also be caught on the wrong way. If water is pressed on the floor, it may be pushed into the valleys although the tops would be cheaper. Then the floor looks rough and dry, but its drops stick.

## What the leaf has {#sec:wtn-what-the-leaf-has}

::: definition def:wtn-superhydrophobic (Surfaces that stay dry) {lean="none: a definition of a measured quantity"}
A **superhydrophobic surface** shows water an angle of more than 150°. If its drops also roll off at a tilt of less than 10°, the rain can clean it.
:::

::: figure fig:wtn-dust-goes-along {fig=p8-03-dust-goes-along width=1}
Dirt on two floors. On the smooth floor the drop glides over the grain and leaves it behind. On the leaf the grain lies on a few tops and is held by little, and the rolling ball takes it along.
:::

These two limits are a convention [@barthlott2017]. The second one matters more. A grain of dust lies on the same few tops as the drop, so the leaf holds it weakly. Water holds it better. The drop rolls over it and carries it away [@barthlott1997]. This is the answer to the opening question. *The leaf has wax and hills, and between the hills it has air. The rain lies on air.*

The lotus is not the only one. More than 200 kinds of plants were found with angles above 150°. White cabbage shows 161°. It has no hills on its cells, and its small rods and tubes of wax do all the work [@ensikat2011]. One estimate gives 250 million square kilometres for all such leaves on Earth together, about half of the area of the planet [@barthlott2017].

Why is your raincoat not made like this? Because fine wax breaks. Wipe a leaf of cabbage once with a finger, and its angle falls from 160° to about 130°. The lotus stands the same test much better. The finger breaks only the wax on the tips of the hills, and the rest is protected [@ensikat2011]. Technical coats that are thin and rough have the same weakness, and they do not last long [@barthlott2017].

::: figure fig:wtn-check-which-case {fig=p8-03-check-which-case width=1}
Four floors, A to D. The angle on a smooth piece of the same solid stands below each of them.
:::

::: check chk:rough-can-be-dry
1. Look at @fig:wtn-check-which-case. On which floors will the water fill the valleys, and on which can it lie on the tops?
2. A smooth solid has exactly 90°. What does a rough piece of it show when its valleys are full?
3. A drop shows 150° on a floor of wax with 105°. Which share of the floor does it touch, if it lies on the tops?
4. Somebody rubs a leaf of cabbage between two fingers. After that its drops stick. What has changed, the kind of molecules or the form of the floor?
:::
