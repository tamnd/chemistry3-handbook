---
title: Against a Reference
---

You want to know how many photons a flask has taken. You cannot see them, and you cannot stop the lamp and look inside. What now?

You do what a cook does who has lost the scale and still has a bag that says "1 kg". The bag goes on one side and the unknown on the other.

## Two flasks and one lamp {#sec:qyd-two-flasks}

::: figure fig:qyd-two-flasks {fig=p9-05-two-flasks-one-lamp width=1}
The idea of a reference. The same lamp shines for the same time, first into the flask with the reference and then into the flask with the unknown. The number of photons that arrive is the same, and it drops out of the result.
:::

Take a reaction with light that others have measured with great care. Its yield $\Phi_\mathrm{ref}$ is known. The lamp shines into it for a while, and $n_\mathrm{ref}$ moles of its product are found. Then you know how many photons it has *taken*:

$$ \text{photons taken by the reference} = \frac{n_\mathrm{ref}}{\Phi_\mathrm{ref}} . $$

Its absorbance is $A_\mathrm{ref}$, so it took the share $1 - 10^{-A_\mathrm{ref}}$ of those that arrived. Divide by this share, and you have the photons that *arrived*:

$$ N_0 = \frac{n_\mathrm{ref}}{\Phi_\mathrm{ref}\,(1 - 10^{-A_\mathrm{ref}})} . $$

Now the unknown stands in the same place, and the lamp shines for the same time. The same $N_0$ arrives. The unknown takes the share $1 - 10^{-A}$ of it and gives $n$ moles of product. Its yield is $n$ divided by the photons it took. Put the two lines together, and $N_0$ is gone:

$$ \Phi = \Phi_\mathrm{ref}\;\frac{n/(1 - 10^{-A})}{n_\mathrm{ref}/(1 - 10^{-A_\mathrm{ref}})} . $$ {#eq:qyd-relative}

Read it aloud: product for each share of light here, divided by product for each share of light there, times what is known. Nothing in it asks how bright the lamp is. You need two flasks, one lamp that does not change, and somebody else's number.

::: example ex:qyd-unknown-yield (An unknown reaction)
*The question.* A reference has the yield 0.50 and the absorbance 2.0. After ten minutes 2.00 µmol of its product are found. An unknown reaction with the absorbance 0.30 gives 0.90 µmol in the same ten minutes under the same lamp. What is its yield? (The numbers are invented.)

*The photons.* The reference has taken $2.00/0.50 = 4.00$ µmol. This is the share $1 - 10^{-2.0} = 0.990$ of what arrived, so $4.04$ µmol arrived.

*The unknown.* It took the share $1 - 10^{-0.30} = 0.499$ of them, or 2.015 µmol. Its yield is $0.90/2.015 = 0.447$.

*Look back.* We gave the reference two figures, so the result has no more than two: 0.45. And what if you forget the two shares? Then you find $0.50 \times 0.90/2.00 = 0.23$, about half of the truth. The unknown would be blamed for all the light that went past it.
:::

The two flasks must meet the *same* light. It is not enough that the lamp is the same. The colour must be the same, the size of the spot must be the same, and the lamp must not get tired in between. If the reference is measured at another wavelength, you also have to know how many photons the lamp gives there.

## How much is taken {#sec:qyd-how-much}

::: figure fig:qyd-absorbed-not-sent {fig=p9-05-absorbed-not-sent width=0.9}
The share of the light that a solution takes. The dashed line is $2.303\,A$, and it fits only at the start. At $A = 1$ the solution takes 90 percent, and no strength of solution can take more than all.
:::

The share $1 - 10^{-A}$ hides a trap. For small $A$ it is nearly $2.303\,A$, because $10^{-A} = \mathrm{e}^{-2.303A}$ and $\mathrm{e}^{-x}$ is about $1 - x$. In this region twice the absorbance takes twice the light. Many people keep this in mind as a rule and use it where it does not hold any more.

| Absorbance $A$ | 0.02 | 0.05 | 0.10 | 0.30 | 0.50 | 1.0 | 2.0 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Share that is taken | 0.045 | 0.109 | 0.206 | 0.499 | 0.684 | 0.900 | 0.990 |
| $2.303\,A$ | 0.046 | 0.115 | 0.230 | 0.691 | 1.15 | 2.30 | 4.61 |

Table: The share of light that a solution takes, and the straight line.

At $A = 0.10$ the line is wrong by 12 percent. At $A = 0.50$ it says that more light is taken than there is.

So there are two safe places. In a thick solution, from $A = 2$ on, nearly everything is taken, and it does not matter much what $A$ is exactly. This is a good place for a reaction. In a thin one, below $A = 0.05$, all layers of the liquid get the same light. This is a good place for a glow, because a thick solution of a dye swallows its own glow on the way out.

## Two glows side by side {#sec:qyd-two-glows}

For a glow the events are photons that come out. A detector sees only those that fly into its window, a small share of all. But if the reference stands in the same place, it loses the same share, and the lost part drops out like the lamp.

::: figure fig:qyd-two-dyes {fig=p9-05-area-against-absorbance width=0.95}
Two dyes at four strengths each, invented points. Across: the share of light that is taken. Up: the photons that the detector counts, in its own units. Each dye has a straight line through zero, and the slope belongs to its yield.
:::

One strength for each dye would be enough. Why take four? Because four points can disagree. If they lie on a line through zero, then nothing strange is happening: no dirt that glows by itself, no solution that swallows its glow, no absorbance read wrongly. A single point can never tell you that it is wrong.

The slope is "photons counted for each share taken". So the yields stand to each other as the slopes:

$$ \frac{\Phi}{\Phi_\mathrm{ref}} = \frac{\text{slope}}{\text{slope}_\mathrm{ref}} . $$

(This holds when both dyes are in the same solvent. Light bends when it leaves a liquid, and a detector catches a little more or less of it from another solvent. The correction is the square of the ratio of the refractive indices [@wikipediaquantumyield2026].)

::: example ex:qyd-two-slopes (A yield from two slopes)
*The question.* In @fig:qyd-two-dyes the reference is fluorescein in a weak base. Its yield is 0.90 ± 0.02 [@gaigalas2008]. The slopes are invented: 4.50 for the reference and 2.75 for the unknown, each with a doubt of 2 percent. Both are in the same solvent. What is the yield, and how sure is it?

*Compute.* $0.90 \times 2.75/4.50 = 0.55$.

*The doubt.* The reference has $0.02/0.90 = 2.2$ percent, and each slope has 2 percent. Independent doubts add by their squares: $\sqrt{2.2^2 + 2.0^2 + 2.0^2} = 3.6$ percent. This is 0.02.

*In full.* "The yield of the glow is 0.55 ± 0.02 for light of 490 nm, measured against fluorescein with 0.90." Now somebody can use it, and somebody can correct it.
:::

Look at the doubt again. The two slopes could be made better with patience. The 2.2 percent of the reference cannot. No care in your laboratory makes your result better than your reference.

::: figure fig:qyd-check-unknown {fig=p9-05-check-unknown-dye width=0.85}
For @chk:qyd-unknown. Invented points for two dyes in the same solvent. The upper line belongs to the reference.
:::

::: check chk:qyd-unknown
1. The reference in @fig:qyd-check-unknown has the yield 0.60. Read the two slopes and find the yield of the other dye.
2. A third dye has its four points on a straight line that does not go through zero. It cuts the axis above zero. What could be the reason?
3. You repeat everything with a lamp that is twice as bright. What happens to the slopes, and what happens to the yield?
:::
