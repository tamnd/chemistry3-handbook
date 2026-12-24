---
title: Silver Counts Chloride
---

A filter, an oven and three weighings take a day. But the reaction itself is over in a moment. Could you not count the silver ions that go in, and leave the solid where it is?

## Do not weigh, count {#sec:grv-count}

You can. It is a titration, as in the chapters before this one. The solution in the burette is silver nitrate, and its concentration is known. Each silver ion takes one chloride ion. When all the chloride has a partner, the volume in the burette says how much there was.

This page tells how a laboratory works. Silver nitrate burns skin and eyes, and it is a danger for life in water [@pubchem2026]. So the people who do this wear glasses and gloves, and nothing of it goes down the sink.

A curve in Chapter 5 went along an axis of pH, because the question was how much $\ce{H+}$ is left. Here the question is how much silver and how much chloride are left, so we take the same kind of number for them:
$$ \mathrm{pAg} = -\lg \frac{[\ce{Ag+}]}{\unit{mol/L}}, \qquad \mathrm{pCl} = -\lg \frac{[\ce{Cl-}]}{\unit{mol/L}} . $$
As long as solid silver chloride is there, the two numbers have a fixed sum. From $K_\mathrm{sp} = 1.8 \times 10^{-10}$ (@law:sto-ksp) it follows that
$$ \mathrm{pAg} + \mathrm{pCl} = \qty{9.74}{} . $$ {#eq:grv-sum}
If one of them goes up, the other one goes down by the same amount.

::: example ex:grv-silver-curve (Four points of a silver curve)
A flask holds 50.0 mL of a solution with 0.0500 mol/L of chloride. Silver nitrate with 0.100 mol/L goes in. Find pCl at the start, just before the end, at the end, and just after it.

*The end.* The flask holds $50.0 \times 0.0500 = 2.50$ mmol of chloride. This needs 25.0 mL.

*At the start* $[\ce{Cl-}] = 0.0500$ mol/L, and pCl is 1.30.

*At 24.9 mL* there are 2.49 mmol of silver in the flask, and 0.010 mmol of chloride have no partner. The volume is 74.9 mL. So $[\ce{Cl-}] = 0.010/74.9 = 1.34 \times 10^{-4}$ mol/L, and pCl is 3.87.

*At 25.0 mL* there is neither too much of the one nor of the other. Both concentrations are $\sqrt{K_\mathrm{sp}} = 1.34 \times 10^{-5}$ mol/L, and pCl is 4.87.

*At 25.1 mL* there are 0.010 mmol of silver too much, in 75.1 mL. So $[\ce{Ag+}] = 0.010/75.1 = 1.33 \times 10^{-4}$ mol/L, and pAg is 3.88. With one digit more in @eq:grv-sum, pCl is $9.745 - 3.876 = 5.87$.

*Look back.* From 24.9 to 25.1 mL pCl climbs by 2.00. In the whole first half of the titration, from 0 to 12.5 mL, it climbs by 0.40.
:::

@fig:grv-pag-curve shows both numbers. The two curves are mirror images, and they cross at the end.

::: figure fig:grv-pag-curve {fig=a1-09-pag-curve interactive=silver-step width=1}
The titration of @ex:grv-silver-curve. pCl goes up, pAg goes down, and they cross at 25.0 mL, where both are 4.87. In the web edition you can add the silver nitrate in steps of 0.1 mL.
:::

What do you see in the flask meanwhile (@fig:grv-silver-step)? White, and more white. The solid grows in step with the volume, evenly, and it gives no sign at 25 mL. All that happens at the end happens in the clear part of the liquid, to the few ions that are left.

::: figure fig:grv-silver-step {fig=a1-09-silver-step width=1}
The flask at four moments of the titration. The solid grows evenly until 25 mL and then stops. The chloride left in the water falls faster and faster. The small numbers count the ions of the drawing, not of a real flask.
:::

How high the step is depends on the solubility product. The smaller it is, the higher the step. For iodide in the place of chloride pAg falls from 12.20 to 3.88 between 24.9 and 25.1 mL.

## Three in one flask {#sec:grv-order}

Now take a flask with iodide, bromide *and* chloride, 0.0500 mol/L of each. All three make a solid with silver. Do they fall together?

Each solid begins when the product of its two concentrations reaches its own $K_\mathrm{sp}$. The three numbers are far apart: $8.5 \times 10^{-17}$ for silver iodide, $5.4 \times 10^{-13}$ for silver bromide, $1.8 \times 10^{-10}$ for silver chloride. So silver iodide needs the least silver and falls first.

::: example ex:grv-two-halides (How much of the first is left?)
A solution holds 0.0500 mol/L of iodide and 0.0500 mol/L of chloride. Silver comes in slowly. At which concentration of silver does each solid begin? How much iodide is still dissolved when the chloride begins? Leave out that the volume grows a little.

Silver iodide begins at
$$ [\ce{Ag+}] = \frac{\qty{8.5}{} \times 10^{-17}}{\qty{0.0500}{}} = \qty{1.7e-15}{mol/L} $$
and silver chloride at
$$ [\ce{Ag+}] = \frac{\qty{1.8}{} \times 10^{-10}}{\qty{0.0500}{}} = \qty{3.6e-9}{mol/L} . $$
At this second moment there is still solid silver iodide in the flask, so its product holds too:
$$ [\ce{I-}] = \frac{\qty{8.5}{} \times 10^{-17}}{\qty{3.6}{} \times 10^{-9}} = \qty{2.4e-8}{mol/L} . $$
*Look back.* Of two million iodide ions one is left. The chloride waits until nearly all of the iodide is gone.
:::

That is why the curve of the mixture has stairs (@fig:grv-halides). There is one step for each halide, and the distance between two steps is the volume for one of them.

::: figure fig:grv-halides {fig=a1-09-halides-in-order width=1}
50 mL with iodide, bromide and chloride, 0.0500 mol/L of each, titrated with silver of 0.100 mol/L. Computed with the three solubility products, as if each solid were pure.
:::

::: figure fig:grv-second-begins {fig=a1-09-when-the-second-begins width=1}
The moment when the second solid begins. In the drawing no iodide ion is left in the water, and in a real glass it is one of two million.
:::

The three steps are not equally sharp. Between bromide and chloride the products differ only by a factor of about 330. When the chloride begins, 0.3 percent of the bromide is still dissolved. That would be good enough for many questions.

But look at the last words under @fig:grv-halides: *as if each solid were pure*. You know better since @fig:grv-crystal-guest. Bromide and chloride sit in the same crystal, on the same places. So in a real flask chloride goes into the silver bromide before its turn, as a guest, and the second step comes a little too late. The computation knows nothing of this. It knows only what you told it.

## Who sees the end? {#sec:grv-ends}

The solid gives no sign, so somebody else has to. There are three ways (@fig:grv-three-ends).

*A second colour.* A little yellow chromate is in the flask from the beginning. Silver chromate dissolves better than silver chloride does, so it has to wait. When the chloride is used up, the next silver ions find chromate, and a red-brown solid appears. This is the way of Mohr. It is a little late, always, because some extra silver is needed before anybody sees the colour. So the chemist titrates water without chloride too, and takes this volume off [@harveyac21grav, Section 9.5]. Chromates can cause cancer [@pubchem2026], and that is a good reason to choose one of the other two ways.

*A dye on the surface.* This is the way of Fajans, and it uses what you know about surfaces. Before the end the grains have too much chloride on them. They are negative, and the dye is negative too, so it stays away. After the end silver ions sit on the grains, the dye comes to them, and on the surface it has another colour. What was a trouble in @sec:grv-three-places is the signal here.

*An electrode.* A silver wire has a voltage that follows pAg. It reads the whole curve, also with three steps in it, and it works in brown or cloudy water. Chapter 12 has it.

::: figure fig:grv-three-ends {fig=a1-09-three-ends width=1}
Three ways to see the end of a titration with silver, before it and after it.
:::

::: check chk:grv-order-of-falling
@fig:grv-check-order shows three titrations with silver of 0.100 mol/L. Each flask held 25.0 mL.

1. How many halides are in each of the three flasks?
2. Which flasks held iodide? How do you know?
3. One flask holds two halides. What is the ratio of their amounts?
4. A flask with bromide and chloride gives the volume of the *first* step a little too large. Which kind of guest is the reason?
:::

::: figure fig:grv-check-order {fig=a1-09-check-order-of-falling width=1}
For the check. Three curves, computed with the solubility products of this section.
:::
