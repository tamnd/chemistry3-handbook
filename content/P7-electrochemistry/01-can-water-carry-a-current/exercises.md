---
title: Problems
---

You need $F = \qty{96485}{C/mol}$, $R = \qty{8.314}{J/(mol K)}$, 298 K, the bricks of @sec:mob-bricks and a viscosity of water of $\qty{0.890e-3}{Pa s}$. Watch the 1000 between mol/L and mol/m³. All liquids here are liquids on paper, and all readings are invented unless a source stands beside them.

## Short ones {#sec:mob-short-ones}

::: exercise exr:mob-tube-of-sea {level=1 kind=computation}
A glass tube is 1.0 m long and has an opening of 1.0 cm². It is full of sea water with 5.0 S/m. How large is its resistance from end to end? How long would a tube with the same opening be if it had the same resistance and were full of the purest water, with $5.5\times10^{-6}$ S/m?
:::

::: exercise exr:mob-two-walls {level=1 kind=computation}
Compute $\Lambda^\circ$ at 25 °C for silver nitrate and for calcium chloride. The brick of $\ce{Ca^2+}$ is $120\times10^{-4}$ S m²/mol. For which of the two would a table with "equivalent" values show another number, and which one?
:::

::: exercise exr:mob-five-volts {level=1 kind=computation}
Between two plates at a distance of 2.0 cm there is a voltage of 5.0 V inside the liquid. How fast does $\ce{Na+}$ walk at 25 °C? How many minutes does it need for the 2 cm?
:::

::: exercise exr:mob-silver-share {level=1 kind=computation}
A thin solution of silver nitrate carries 2.0 mA. How large is the current that $\ce{Ag+}$ carries? How many silver ions cross a line in the middle in each second?
:::

::: exercise exr:mob-strip-to-strip {level=1 kind=estimation}
In the box of @lab:mob-far-and-thin a current of 0.3 mA goes through vinegar with 0.148 S/m. The liquid is 6.0 cm wide and 2.6 cm deep, and the way from wall to wall is 13 cm. How large is the field? How long does one $\ce{H+}$ walk from wall to wall, and how far does it come in an hour?
:::

## Two ideas in each {#sec:mob-two-ideas}

::: exercise exr:mob-acid-from-readings {level=2 kind=data}
A cell shows 713 ohm at 25 °C with the potassium chloride solution of 0.01 mol/kg. With ethanoic acid of 0.0100 mol/L it shows 6290 ohm. Find the acid constant.
:::

::: exercise exr:mob-calcium-spreads {level=2 kind=computation}
Compute $u$, $D$ and the radius from the drag for $\ce{Ca^2+}$. In 1 V/cm calcium is not much slower than potassium, and yet it spreads less than half as fast. Where does the difference come from?
:::

::: exercise exr:mob-silver-on-the-loose {level=2 kind=estimation}
A silver electrode stands in a cell, and a little $\ce{Ag+}$ leaks from it. Ten millimetres away is another electrode that silver would spoil. No current runs, and nobody stirs. After what time has silver spread over this way? Use $L^2 = 2Dt$. How does the answer change for a way of 1 mm?
:::

::: exercise exr:mob-which-is-which {level=2 kind=data}
Three ions have the radii 239, 181 and 122 pm by their drag. The radii in a crystal are 76, 102 and 181 pm. The ions are $\ce{Cl-}$, $\ce{Li+}$ and $\ce{Na+}$. Put the names to both lists. Which of the three has the most reason to be ashamed of the law of Stokes?
:::

::: exercise exr:mob-path-and-current {level=2 kind=data views=true}
@fig:mob-problem-paths shows the ways of four ions against the time, all in one liquid and one field. The four concentrations are equal. Turn the picture into another one: draw four bars for the part of the current that each ion carries, with the direction of its walk. Then answer: does the bar of an ion change if the field becomes twice as strong?
:::

::: figure fig:mob-problem-paths {fig=p7-01-problem-paths width=0.95}
For @exr:mob-path-and-current. The mean ways of four ions in the same field. An invented liquid.
:::

## Longer ones {#sec:mob-longer-ones}

::: exercise exr:mob-kink {level=3 kind=data views=true}
Somebody follows a titration with a conductivity meter. In the beaker are 100 mL of hydrochloric acid of unknown concentration, and from the tube comes $\ce{NaOH}$ of 1.00 mol/L, so little of it that you may neglect the added volume.

| $V$ of the base, mL | 0 | 0.4 | 0.8 | 1.2 | 1.6 | 2.0 | 2.4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\kappa$, S/m | 0.553 | 0.434 | 0.314 | 0.194 | 0.237 | 0.334 | 0.432 |

There are four parts: (a) Draw the points and find the volume at the kink. (b) Which concentration had the acid? (c) Say for both sides of the kink which ion comes and which one goes, and compute both slopes from the bricks. (d) Would the kink be as sharp for ethanoic acid? Sketch what you expect.
:::

::: exercise exr:mob-ions-of-water {level=3 kind=computation}
The purest water has $\kappa = \qty{5.5e-6}{S/m}$ at 25 °C [@wikipediaelectrolytic2026]. Suppose that all of it comes from its own $\ce{H+}$ and $\ce{OH-}$. How much of each is in it? Compare with the constant $K_\mathrm{w} = 1.0\times10^{-14}$. Then replace the brick of $\ce{OH-}$ by the newer value 198.6. Does the answer to two digits care?
:::

::: exercise exr:mob-last-digit {level=3 kind=derivation}
In @lab:mob-hcl-of-1970 the first three values may each be wrong by 0.1. The height of the line at $c = 0$ is a sum $w_1\Lambda_1 + w_2\Lambda_2 + w_3\Lambda_3$. Show that
$$ w_i = \frac{1}{3} - \frac{\bar{s}\,(s_i - \bar{s})}{\sum_j (s_j - \bar{s})^2}, \qquad s_i = \sqrt{c_i}, $$
and compute the three weights. Which of the three values counts most? How large is the uncertainty of the height if the three errors are independent?
:::

::: exercise exr:mob-two-acids {level=3 kind=computation}
A solution has 0.10 mol/L of ethanoic acid and 0.0010 mol/L of hydrochloric acid, with $K_\mathrm{a} = 1.74\times10^{-5}$. A student computes $\kappa$ of each acid by itself and adds. Do this sum. Then compute the true amount of $\ce{H+}$ in the mixture and the conductivity from the limiting bricks. Why is the sum too large?
:::

::: exercise exr:mob-moving-border {level=3 kind=context}
In a tube as in @fig:mob-borders-that-move the acid has 0.050 mol/L. A current of 5.0 mA runs for 20 minutes, and the border sweeps over 1.02 mL. (a) Find $t(\ce{H+})$. (b) With $\Lambda^\circ = 425.5\times10^{-4}$ S m²/mol, split the wall into its two bricks. (c) Above the border is $\ce{LiCl}$. Explain with the field on both sides why the border stays sharp. (d) What happens to it if you turn the current round?
:::
