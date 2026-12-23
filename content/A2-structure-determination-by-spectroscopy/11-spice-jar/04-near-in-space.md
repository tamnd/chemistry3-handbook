---
title: Near in Space
---

All clues so far went along the bonds. A comb goes over three bonds, a spot in HMBC over two or three. But a molecule is not only a list of bonds. It is a thing in space, and two atoms can sit side by side without having much to do with each other on paper. Is there a witness who sees *that*?

## A neighbour gets louder {#sec:noe-louder}

There is one, and he works like this. You measure the proton spectrum. Then you measure it again, and while you do so you keep one single signal silent. A weak radio wave at exactly its frequency does this. It shakes the protons of this one kind so long that they no longer give a signal.

Now you compare the two spectra. The silent signal is gone. That was to be expected. But another signal has *grown*, by some percent. And it belongs to a hydrogen atom that sits near the silent one in space.

::: figure fig:noe-three-views {fig=a2-11-three-views-near width=1}
The effect in three views. You see one signal vanish and another one grow. In the molecule the two hydrogen atoms are near each other. You write how fast the effect falls with their distance. A drawing; the heights are invented.
:::

::: definition def:noe-nuclear-overhauser-effect (Nuclear Overhauser effect) {lean="none: a name for an observation, with nothing to prove"}
The **nuclear Overhauser effect**, NOE for short, is the change in the area of one signal when the protons of another signal are disturbed. It passes from one nucleus to the other through space, and not along the bonds.
:::

Why does it happen? Each proton is a small magnet. In a liquid the molecule tumbles, and so each proton feels the field of its neighbour change all the time, millions of times in a millisecond. Through this trembling field the two hand each other a part of their order. When you disturb one of them, the other one notices it. How this makes a signal taller, and not smaller, is a longer story, and it is told in P15.

There is no more than one half to win. When two protons have only each other, and the molecule is small, the second signal can grow by 50 percent at most [@wikipedianoe2026]. In a real molecule there are more neighbours and other disturbances, and it is a few percent.

The effect has the name of Albert Overhauser, who in 1953 predicted something like it for the electrons and nuclei of a metal. In 1965 Frank Anet and Anthony Bourn used it for a question like ours [@anet1965; @wikipedianoe2026]. Look at one of their substances, 3-methylbut-2-enoic acid. It has two $\ce{CH3}$ groups on one carbon atom. One of them is on the side of the lone hydrogen atom of the double bond, and the other one on the side of the acid. The proton spectrum shows two lines for them, and no comb says which is which. Yet the first one is 2.3 Å from this hydrogen atom, and the second one 3.8 Å (computed from a model). Silence one line after the other, and look when the hydrogen atom grows.

## The sixth power {#sec:noe-sixth}

How near is near? The effect becomes weaker with the distance, and it does so faster than anything you know from daily life. For two protons at the distance $r$ the effect starts to grow at a rate

<!-- chb:allow N007 a proportion between a rate of growth and a distance, not an energy -->
$$\text{rate} \propto \frac{1}{r^6}.$$ {#eq:noe-sixth}

This is the rule for the first moment after the disturbance [@wikipedianoe2026]. Read what it does. At two times the distance the rate is $2^6 = 64$ times smaller. Light from a lamp becomes only four times weaker over the same way.

To use the rule as a ruler you do not need the constant in front. You need *one* pair in the same molecule whose distance you know. Then

$$\frac{\text{effect of the pair}}{\text{effect of the known pair}} = \left(\frac{r_\text{known}}{r}\right)^6.$$ {#eq:noe-ruler}

Two hydrogen atoms that are next door on a ring of benzene are a good known pair. They are 2.45 Å apart in the model of carvacrol, and the ring holds them there.

::: example ex:noe-ruler (A ruler with a cliff)
*The question.* Two protons are 2.0 Å apart, and we give their effect the size 100. What is left at 2.5, 3, 4 and 5 Å?

*Compute.* With $(2.0/r)^6$:

- 2.5 Å: $0.800^6 = 0.262$, so 26;
- 3.0 Å: $0.667^6 = 0.088$, so 8.8;
- 4.0 Å: $0.500^6 = 0.0156$, so 1.6;
- 5.0 Å: $0.400^6 = 0.0041$, so 0.4.

*Read.* From 2 to 3 Å more than nine tenths are gone. Beyond 4 Å hardly anything is left, and at 5 Å a real spectrum usually has only noise.

*Check.* From 2.5 to 5.0 Å the distance is doubled, so the effect must fall by 64. $26.2/64 = 0.41$. Right.
:::

::: figure fig:noe-sixth {fig=a2-11-sixth-power width=1}
The effect against the distance, with 100 at 2 Å. Computed with $1/r^6$. The four points are those of @ex:noe-ruler.
:::

::: figure fig:noe-slider {fig=a2-11-distance-slider width=1 interactive=distance-slider}
Pull two protons apart. The bars show what is left of the effect. On the screen you move the second proton yourself, and a second bar shows the light of a lamp over the same way.
:::

The cliff has a good side. When you *see* an effect, you know a lot: the two protons are near each other, within 4 Å or so. In work with proteins people sort the effects into strong, medium and weak, and they read them as "not more than" 2.5, 3.5 and 5.0 Å [@wikipedianoe2026]. Nobody reads the second decimal.

The cliff even forgives you a bad measurement. If you get the effect wrong by a third, then the distance is wrong by the sixth root of it, and that is only about 5 percent. (Take the sixth root of 1.33. It is 1.049.)

## Four bonds, and near all the same {#sec:noe-four-bonds}

::: figure fig:noe-near {fig=a2-11-near-without-a-bond width=1}
Carvacrol as a model. The hydrogen atom in the middle of the propan-2-yl group and the hydrogen atom b of the ring are 2.3 Å apart. Along the bonds there are four steps between them. The model was computed; it is not a measurement.
:::

In @fig:noe-near the two marked hydrogen atoms are four bonds apart, and they have no comb from each other. Yet in space they nearly touch. Two bonds side by side in the ring have more *steps on paper* than millimetres between their ends.

Here are some pairs from the same model. Count the bonds and compare the distances.

| Pair in carvacrol | Bonds between | Distance, Å | Effect, with 100 for a and b |
| --- | --- | --- | --- |
| a and b, next door on the ring | 3 | 2.45 | 100 |
| OH and the ring hydrogen c | 4 | 2.21 | 186 |
| CH of propan-2-yl and b | 4 | 2.31 | 142 |
| CH of propan-2-yl and c | 4 | 3.81 | 7 |
| b and c, meta on the ring | 4 | 4.31 | 3 |
| a and c, para on the ring | 5 | 4.96 | 1.5 |

Four pairs with four bonds, and the distances go from 2.2 to 4.3 Å. The number of bonds tells you nothing here. The last column is computed with @eq:noe-ruler, as if each pair had no other neighbours.

## Things that turn {#sec:noe-turn}

The table has a fault. It is taken from *one* model, and a molecule does not hold still. The ring is stiff, but the OH group turns about its bond, and so do the $\ce{CH3}$ group and the propan-2-yl group.

::: figure fig:noe-turn {fig=a2-11-turn-and-measure width=1 interactive=turn-and-measure}
The OH group of carvacrol in two positions. Turned to one side it is 2.2 Å from the hydrogen atom c. Turned to the other side it is 2.1 Å from the nearest hydrogen atom of the $\ce{CH3}$ group. On the screen you turn it, and the distances run along. Computed from a model.
:::

In @fig:noe-turn the hydrogen atom of the OH is 2.2 Å from c when it is turned to it, and 3.6 Å when it is turned away. A real molecule does both, billions of times in a second. What does the NOE show?

It shows a mean, but a strange one. The near moments count much more than the far ones, because of the sixth power. If a proton is half of the time at 2.5 Å and half of the time at 4.0 Å, the plain mean is 3.25 Å. The effect answers as if the distance were 2.8 Å. (You can compute this in @exr:noe-mean.) So an effect does not say "they are near each other". It says "they are near each other *often enough*".

## What a missing effect is worth {#sec:noe-missing}

You silence a signal, and another one does not grow. So the two are far apart. Is that so?

Not at all, or better: not yet. An effect can be missing for at least five reasons, and only the first one is about distance.

- The protons are far apart, more than about 4 Å.
- They are near, but the effect is a small percentage, and it is lost in the noise (@fig:noe-ruler-noise).
- The molecule has the wrong size. For small molecules in a thin liquid the effect makes a signal taller. For large and slow ones it makes it smaller. In between, for something like a small protein piece, it goes through *zero*, and two protons that touch have none.
- Something else disturbs the proton more than its neighbour does. Oxygen from the air that is dissolved in the tube is enough to hide a weak effect [@wikipedianoe2026].
- The proton has another partner that is much nearer, or it jumps away to other molecules, as that of an OH can do.

::: figure fig:noe-ruler-noise {fig=a2-11-ruler-with-noise width=1}
The same curve as before, with the scatter of a spectrum. Somewhere between 3 and 4 Å the points go under in the noise. From there on "no effect" and "a small effect" look the same. Simulated, with a scatter of 3 on our scale.
:::

So an NOE is a one-way witness. *An effect that is there* strikes out every suspect in which the two protons are far apart. *A missing one* strikes out nobody. If you want to use it, do it as a comparison: in the same tube, at the same time, another pair of the same kind gives a clear effect, and this one gives none. Then it is a hint. It is still not a verdict.

## What would it say about our jar? {#sec:noe-prediction}

Suppose you had the tube with our substance and an hour at the instrument. Which signal would you silence?

The $\ce{CH3}$ group on the ring, line f. Look at the empty corners beside it, because their hydrogen atoms are only 2.4 Å from its nearest one.

| Suspect | The $\ce{CH3}$ group has beside it | So this ring signal grows |
| --- | --- | --- |
| 6, carvacrol | the OH and one CH | one, the doublet a |
| 5, thymol | two CH | two, a doublet and the lonely one |
| 8 | the OH and one CH | one, the lonely one |

Three suspects, three different answers, and no carbon atom was needed. So the NOE could have done the work of the HMBC map, in one short experiment.

We must be honest about one thing. *This is a prediction.* The record of our substance has no NOE, and we did not find an open one. The table says what we would look for. It is not a clue in this case, and it strikes out nobody until somebody has measured it.

For many protons at once there is a map, called NOESY. It looks like a COSY map and is read like one, but a spot means "near in space" and not "coupled". If you put both maps side by side, the spots that stand only in the NOESY map are the interesting ones. They are the pairs that paper does not show.

::: figure fig:noe-check-pairs {fig=a2-11-check-noe width=1}
For @chk:noe-pairs. 1-Methyl-4-(propan-2-yl)benzene, with four pairs marked.
:::

::: check chk:noe-pairs
@fig:noe-check-pairs has a molecule with four marked pairs of hydrogen atoms: P, Q, R and S.

1. Order them by the number of bonds between them.
2. Order them by their distance in space, by eye.
3. For which pairs do you expect a clear effect?
4. For the pair S you find nothing. What do you write into your report?
:::
