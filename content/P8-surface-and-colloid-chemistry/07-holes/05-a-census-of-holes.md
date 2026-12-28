---
title: A Census of Holes
---

MCM-41 has one step, so we gave it one width. A dried gel has holes of all widths, and its curve climbs without a clear step. *Can one count them, class by class, like the people in a town?*

## From a step to a list {#sec:por-step-to-list}

Go down the curve from the right in small steps. In each step $x$ gets a little lower. Then the holes between two widths lose their liquid, and the balance tells how much it was. So each step of the curve gives one bar in a drawing: *this much volume belongs to holes of this width.*

::: definition def:por-size-distribution (Pore size distribution) {lean="none: a definition"}
The **pore size distribution** of a solid says how the volume of its holes is spread over their widths. On its upright axis stands the volume for each nanometre of width, $\Delta v/\Delta d$, in mL/(g nm). So the *area* of a bar is a volume, and all bars together give the volume of the holes.
:::

::: figure fig:por-step-to-list {fig=p8-07-from-step-to-list interactive=step-to-list width=1}
Above, a curve with one step. Below, the list that comes out of it. A step far to the right means wide holes, and a steep step means that they are all alike. A computed solid.
:::

Three people made this into a recipe that is still in use, Barrett, Joyner and Halenda, and it has their letters, BJH. We did not see their paper. The recipe has one more idea, and you can do it by hand.

::: example ex:por-census (Two bars for MCM-41)
*Question.* On the way down MCM-41 holds 8.66 mmol/g at $x = 0.422$, then 7.21 at 0.394, and 5.76 at 0.362. Which holes became empty, and how much volume do they have?

*Widths.* The three pressures belong to 3.48, 3.29 and 3.08 nm. So the first step is about holes near 3.4 nm and the second about holes near 3.2 nm.

*Liquid that left.* Each step gives 1.45 mmol/g, and as a liquid this is $1.45\times0.0346 = \qty{0.050}{mL/g}$.

*The idea.* This is not the volume of the holes. When a hole empties, only its middle goes out, and the coat stays. The middle has the radius $r = \qty{1.07}{nm}$, and the whole hole has $d/2 = \qty{1.69}{nm}$. So the hole is larger than its middle by the factor $(1.69/1.07)^2 = 2.5$.

*Bars.* $0.050\times2.5 = \qty{0.125}{mL/g}$ for each of the two steps. Divide by the widths of the steps, 0.19 and 0.21 nm. The bars are 0.65 and 0.60 mL/(g nm) high.

*Check.* Two small bars stand beside them, from 0.44 to 0.42 and from 0.36 to 0.33. All together give 0.30 mL/g. In @ex:por-mcm the whole solid held 0.31 mL/g just above the step. So the census has found all the holes.
:::

The coat that stays also gets thinner in each step, and this gives a little gas too. A program takes care of it. Here it changes the bars by less than a tenth.

## Three models, three sizes {#sec:por-three-models}

Look at what went into the list: a round hole, open at its ends, a face like a ball, a tension as in a pond, a coat as on an open wall. The curve knows nothing of all this. *We* put it in. What if somebody puts in other things?

::: figure fig:por-which-model {fig=p8-07-which-model width=1}
The same points of MCM-41, read in two ways. With the face of a ball the holes are 3.3 nm wide. With the face of a tube, on the way up, they are 2.3 nm wide. The third mark is the width from volume and wall, without any face. Computed by us from the points in [@pygaps2026].
:::

| Model | Points | Width | Volume of the holes in the list |
| :-------------------------- | :------------- | -------: | -------: |
| ball face | way down | 3.3 nm | 0.31 mL/g |
| tube face | way up | 2.3 nm | 0.51 mL/g |
| four times room over wall | layer and volume | 3.5 nm | 0.31 mL/g, taken from the curve |

Table: One solid, three widths.

Which one is right? Do not ask which formula looks better. Let the solid answer. With the tube face the list has 0.51 mL of holes in a gram. But a gram held only 0.31 mL when the holes were full. *A census that finds more people than the town has beds is wrong.* So the tube face is out. The reason was in @sec:por-chance: in holes this fine a plug comes by chance, and nobody waits for the end of the coat.

The other two are close, and they are not the same. A preprint from Belgium has a like case, a silica with wider holes. Nitrogen gave 10.0 nm, X-rays gave 9.0 nm, and the pictures of an electron microscope gave 5.2 nm [@gommes2026]. Each of the three looks at another thing: at a volume of liquid, at a mean over many holes, at the shadow of a few. *A width of a hole belongs to its method.* Write the method beside the number.

::: figure fig:por-room {fig=p8-07-room-in-a-gram width=1}
How much liquid nitrogen four solids hold in a gram. The dark part is there at $x = 0.01$, the middle part comes until $x = 0.5$, and the pale part until $x = 0.9$. From the points in [@pygaps2026].
:::

@fig:por-room puts four solids side by side. The zeolite has most of its room in its narrowest holes. The carbon too, and it has more of it. MCM-41 fills in the middle, and the silica of solid balls fills last. If you had to name each solid from three numbers, you could.

## How to read a size plot {#sec:por-read-a-plot}

A size plot in a paper looks like a photograph of the holes. It is a sum with assumptions. Before you believe it, ask:

1. *Which gas, which way, which model?* If it is not written there, the peak has no meaning.
2. *Is there a peak near 3.7 nm from the way down?* It may belong to the nitrogen (@sec:por-false-step).
3. *Do the bars add up?* Their volume must be that of the flat part of the curve.
4. *Is a step in the curve?* A peak without a step comes from the sum and not from the solid.

::: check chk:por-census
1. A curve has two steps, one at $x = 0.50$ and one at 0.90. Where are the peaks in the list?
2. Why must one multiply the liquid that left by a factor larger than 1?
3. In which holes is this factor larger, in narrow or in wide ones?
4. A list for a solid adds up to 0.80 mL/g. The curve is flat at 23 mmol/g. Is the list good? (1 mmol/g is 0.0346 mL/g.)
:::
