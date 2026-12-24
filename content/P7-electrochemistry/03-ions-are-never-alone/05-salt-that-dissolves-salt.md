---
title: Salt that dissolves salt
---

You have an energy of a few tenths of a kilojoule. What can it do? Two things that you can see in a glass. It lets more of a solid dissolve, and it slows down every ion that tries to walk.

## More dissolves {#sec:com-more-dissolves}

Silver chloride lies at the bottom of the glass. Its ions go into the water and come back. At rest the product of the two activities is fixed, whatever else swims in the water:
$$ (\gamma_\pm s)^2 = K_\mathrm{sp}, \qquad\text{so}\qquad s = \frac{s_0}{\gamma_\pm}. $$ {#eq:com-solubility}
Here $s$ is the solubility and $s_0$ the one in clean water. The strange salt sends no silver and no chloride. It sends a cloud. In the cloud each silver ion counts for less, so fewer come back per second. The solid goes on dissolving until the product is right again.

::: example ex:com-silver-chloride (Two spectators)
Clean water takes $1.34\times10^{-5}$ mol/L of $\ce{AgCl}$. How much dissolves with 0.010 mol/kg of $\ce{KNO3}$, and how much with 0.010 mol/kg of $\ce{Na2SO4}$? Take a size of 0.50 nm.

*Potassium nitrate.* $I_m = 0.010$, so $\lambda_\mathrm{D} = \qty{3.04}{nm}$. Then $-\ln\gamma = 0.715/(2\times3.54) = 0.101$, and $s = s_0\,\mathrm{e}^{0.101} = 1.106\,s_0 = 1.48\times10^{-5}$ mol/L.

*Sodium sulfate.* $I_m = \frac12(0.020\times1 + 0.010\times4) = 0.030$, so $\lambda_\mathrm{D} = \qty{1.76}{nm}$. Then $-\ln\gamma = 0.715/(2\times2.26) = 0.158$, and $s = 1.172\,s_0 = 1.57\times10^{-5}$ mol/L.

*The extra amount.* 10.6 percent and 17.2 percent. The second is 1.6 times the first.
:::

So the answer to the question at the start is B. Did you say C? Then you counted the ionic strength, 0.030 against 0.010, and that was half of the way. The cloud takes the root of it, $\sqrt3 = 1.7$, and the size of the ions takes a bit more. Did you say A? Then you are in good company. A salt "without a common ion" sounds like a salt without a job.

::: figure fig:com-silver-chloride-in-strange-salt {fig=p7-03-silver-chloride-in-strange-salt width=1}
The solubility of silver chloride in the water of two other salts, in units of the solubility in clean water. Against the molality the two curves differ. Against the ionic strength they would be one. Computed with a size of 0.50 nm.
:::

A sulfate ion counts four times in $I_m$, and @fig:com-add-strange-salt lets you see why. It carries two charges into the cloud, and the pull puts it there with twice the bend.

::: figure fig:com-add-strange-salt {fig=p7-03-add-strange-salt width=1}
A silver ion in three waters: clean, with potassium nitrate and with sodium sulfate. The bars show the solubility and the product of the activities. The first grows, and the second stays. The places of the ions are invented.
:::

Two warnings. The sum left out that a silver ion and a sulfate ion may stay together for a while as a pair, and so may others. And a salt *with* a common ion does two things at once. Its chloride pushes the solid back out of the water, and its cloud lets a little in again. The push wins by far.

You met the same cloud in Volume P4. There a salt that takes no part in a reaction changes its speed (@law:cro-salt). It is the same haze and the same root: once around an ion that wants to come back to a solid, and once around two ions on their way to each other.

## The brakes on a walking ion {#sec:com-brakes}

Chapter 1 left you with a debt. The molar conductivity of a salt falls with the root of the concentration, $\Lambda = \Lambda^\circ - S\sqrt{c}$, and nobody said why (@law:mob-root-line). Now you can pay. Switch on a field, and the ion in the cloud starts to walk. What does the cloud do?

**First brake: wind from the front.** The cloud of a plus ion is minus. The field pulls it the other way, and it takes the water along. So the ion has to walk against a wind of its own cloud. How strong is it? The cloud has the charge $-z_\mathrm{B}e$, and for the ion it is as good as a ball with the radius $\lambda_\mathrm{D}$. Take the law of the slow ball from @sec:mob-drag. The force $|z_\mathrm{B}|eE$ on a ball of this radius gives the speed
$$ v_\text{wind} = \frac{|z_\mathrm{B}|\,e\,E}{6\pi\eta_\mathrm{v}\lambda_\mathrm{D}}. $$ {#eq:com-wind}
Each ion loses this much of its speed. One over $\lambda_\mathrm{D}$ is a root of the concentration. There it is.

**Second brake: the cloud comes late.** When the ion has moved on, its cloud is still where it was. The haze must form again around the new place, and this takes a little time. So the cloud always stands a trace behind, and it pulls back.

::: figure fig:com-drag-of-the-cloud {fig=p7-03-drag-of-the-cloud width=1}
The two brakes on a plus ion that walks to the right. Left: the cloud and its water move to the left. Right: the middle of the cloud lies behind the ion. The shift is drawn far too large.
:::

::: example ex:com-brakes (Two brakes, one test)
At 25 °C water has $\eta_\mathrm{v} = \qty{0.890}{mPa s}$, and $\lambda_\mathrm{D} = \qty{0.304}{nm}$ at 1 mol/L. (a) How much does the wind take from the molar conductivity of a salt with single charges? (b) For hydrochloric acid $S = 158.6$ and $\Lambda^\circ = 426.0$, in units of $10^{-4}$ S m²/mol. How large is the second brake? (c) What do you predict for 0.010 mol/L of $\ce{KCl}$ with $\Lambda^\circ = 150.0$?

*(a)* For each ion the loss is $F\cdot e/(6\pi\eta_\mathrm{v}\lambda_\mathrm{D}) = 30.3\times10^{-4}$ S m²/mol at 1 mol/L. For the two ions of a salt it is 60.6, times $\sqrt{c}$.

*(b)* $158.6 - 60.6 = 98.0$. This is 0.230 of $\Lambda^\circ$. It makes sense to compare it with $\Lambda^\circ$: a cloud that pulls back with a certain part of the field takes the same part from every speed.

*(c)* $S = 60.6 + 0.230\times150.0 = 95.1$. At 0.010 mol/L the loss is 9.5, and $\Lambda = 140.5$. Chapter 1 has 141.2 from the measured standard (@sec:mob-per-mole).
:::

We used one acid to learn the second brake, and then we were right with another salt to half a percent. Nothing in the first brake was fitted at all. There is a charge, a viscosity and a length in it, and the length comes from the first pages of this chapter.

::: figure fig:com-two-brakes {fig=p7-03-two-brakes width=1}
What seven salts and acids lose at 2 mmol/L and 18 °C, against their molar conductivity at the limit. Dots: Table 422 of [@fowle1920]. Line: the wind, which is the same for all, and the late cloud, which takes a fixed part. Computed with the viscosity and $\varepsilon_\mathrm{r}$ of water at 18 °C [@iapws2011].
:::

@fig:com-two-brakes is a harder test, with numbers that are a hundred years old. The line says that *every* salt loses at least 2.3, and the quick ones lose more. Table salt lies on it, potassium chloride and silver nitrate are less than 0.2 above it, and the two acids are below it. Ammonium chloride is off by 1.0 of its 4.6, and sodium ethanoate by 0.5 of its 3.6. The old table gives one decimal, and its limits are long extensions of a line. So we cannot say if the salt or the table is to blame.

How long does a late cloud need? About the time in which an ion spreads over the length of the cloud, $\lambda_\mathrm{D}^2/(2D)$. At 0.010 mol/L that is 2.3 nanoseconds. In this time and in a field of 1 V/cm the ion walks 0.00002 nm. The shift is nearly nothing, and still you can measure it. The field between an ion and its own cloud is some twenty thousand times as strong as the field from outside.

::: figure fig:com-lag-time {fig=p7-03-lag-time width=1}
Two times against the concentration. One is the time that a cloud needs to form again. In the other one an ion walks the length of its cloud, in a field of 1 V/cm. The walk takes more than ten thousand times as long. Computed for potassium chloride.
:::

What if you turn the field round so fast that the cloud has no time to be late? Then the second brake must fall away, and the salt must conduct a little better. Peter Debye and Hans Falkenhagen said this in 1928 [@wikipediadebyefalkenhagen2026]. @exr:com-fast-field asks how fast is fast.

::: check chk:salt-that-dissolves-salt
1. Does more $\ce{BaSO4}$ or more $\ce{AgCl}$ dissolve *extra*, in percent, when you add the same potassium nitrate? Say why without a number.
2. You add so much sugar to the water that its viscosity doubles. What happens to the first brake? And to $\Lambda^\circ$?
3. Why does the first brake take the same amount from $\ce{H+}$ and from $\ce{Na+}$, and the second one not?
4. A friend says that more salt means more ions, so $\Lambda$ must grow. What does $\Lambda$ count?
:::
