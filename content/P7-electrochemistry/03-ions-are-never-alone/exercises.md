---
title: Problems
---

You need the reach $r_\mathrm{c} = \qty{0.715}{nm}$, the short form $\lambda_\mathrm{D} = \qty{0.304}{nm}/\sqrt{I_m}$ for water at 25 °C, $RT = \qty{2.48}{kJ/mol}$ and $RT/F = \qty{25.7}{mV}$. In thin solutions you may read mol/kg as mol/L. All solutions here are solutions on paper.

## Short ones {#sec:com-short-ones}

::: exercise exr:com-two-clouds {level=1 kind=computation}
How thick is the cloud in table salt with 0.0010 mol/kg? How thick is it with 0.050 mol/kg? How many water molecules of 0.3 nm fit into each of the two?
:::

::: exercise exr:com-salt-at-five {level=1 kind=computation}
Compute $\gamma_\pm$ of table salt at 0.0050 mol/kg with the limiting law. The table has 0.928. By how many percent is the law wrong? How much energy does the cloud take from one mole of the ions, in kJ/mol?
:::

::: exercise exr:com-magnesium-mix {level=1 kind=computation}
A solution has 0.010 mol/kg of $\ce{NaCl}$ and 0.0050 mol/kg of $\ce{MgCl2}$. How large is its ionic strength? How thick is the cloud? Which of the three kinds of ions gives the largest part of the ionic strength?
:::

::: exercise exr:com-order-the-clouds {level=1 kind=data views=true}
Four glasses: (A) 0.020 mol/kg of $\ce{NaCl}$, (B) 0.0050 mol/kg of $\ce{MgSO4}$, (C) 0.010 mol/kg of $\ce{Na2SO4}$, (D) 0.0040 mol/kg of $\ce{LaCl3}$. Order them by the thickness of the cloud, the thickest first. Then draw the thickest and the thinnest of them as rings around a dot, one centimetre for each nanometre. Under each ring write the law with its number.
:::

## Two ideas in each {#sec:com-two-ideas}

::: exercise exr:com-half-the-permittivity {level=2 kind=computation}
A liquid has half the $\varepsilon_\mathrm{r}$ of water. A salt with single charges dissolves in it, 0.010 mol in a litre, and it falls apart completely. By what factor does the reach $r_\mathrm{c}$ change, by what factor $\lambda_\mathrm{D}$, and by what factor $\ln\gamma$? Compute $\gamma$. In water it is 0.889. What would you doubt in this liquid?
:::

::: exercise exr:com-ten-in-the-ball {level=2 kind=estimation}
In the ball with the radius $\lambda_\mathrm{D}$ there are on average 0.71 ions of each kind at 0.010 mol/L. How does this number change with the concentration? At which concentration is it 1, and at which is it 10? A friend says: "The haze is smooth, so the theory should be best where the ball has many ions." Does this fit what you know about the range of the limiting law?
:::

::: exercise exr:com-double-charges-dissolve {level=2 kind=computation}
A salt of $\ce{M^2+}$ and $\ce{X^2-}$ dissolves in clean water up to $1.0\times10^{-5}$ mol/L. How much of it dissolves with 0.010 mol/kg of potassium nitrate? Use the limiting law, and then the law with a size of 0.50 nm. Compare with silver chloride in the same water. May you leave out the salt's own ions in the ionic strength?
:::

::: exercise exr:com-size-from-one-point {level=2 kind=data}
Table salt has $\gamma_\pm = 0.822$ at 0.050 mol/kg. Find $a$. Then predict $\gamma_\pm$ at 0.20 mol/kg and compare with 0.734 in the table. How would you know from this comparison whether $a$ is a good number for this salt?
:::

::: exercise exr:com-from-pictures-to-a-curve {level=2 kind=data views=true}
Somebody counts 10,000 simulated pictures of one plus ion in a salt with single charges. For each shell the table has the number of minus ions minus the number of plus ions, in all pictures together.

| shell, nm | 0 to 2 | 2 to 4 | 4 to 6 | 6 to 8 | 8 to 10 | 10 to 12 |
| --- | --- | --- | --- | --- | --- | --- |
| surplus | 1413 | 2374 | 2081 | 1518 | 1015 | 644 |

Four tasks with this table. (a) Draw the sum from the ion out to $r$ as a curve. To which number must it go, and why? (b) Between which distances is the Debye length? Use that the ball with this radius holds 26 percent of the cloud. (c) Which concentration is it? (d) Draw what you would see in one single picture.
:::

::: figure fig:com-problem-shells {fig=p7-03-problem-shells width=0.9}
For @exr:com-from-pictures-to-a-curve. The counts of the table as bars. They are computed from the law of the cloud, as the mean that many pictures would give.
:::

::: exercise exr:com-where-is-the-gap {level=2 kind=computation}
**Where are the volts?** The cell of the opening shows 11.67 mV more at 0.10 mol/kg than the law of Nernst with $\gamma = 1$. Sort this gap to the borders of the cell. Take the same $\gamma$ for $\ce{H+}$ and $\ce{Cl-}$. (a) How much of the gap belongs to the step at the hydrogen electrode, and how much to the step at the silver chloride? (b) In which direction does each step move? (c) Can a meter confirm your two halves? (d) Is there any gap inside the acid?
:::

## Longer ones {#sec:com-longer-ones}

::: exercise exr:com-most-charge {level=3 kind=derivation}
Use the law of the cloud and @eq:com-charge-line. (a) Show that the charge in a shell between $r$ and $r + \mathrm{d}r$, in units of the ion's charge, is $-\frac{r}{\lambda_\mathrm{D}^2}\,\mathrm{e}^{-r/\lambda_\mathrm{D}}\,\mathrm{d}r$. (b) Find the $r$ at which it is largest. (c) Add up the shells from 0 to $R$. Show that the sum goes to −1. (d) How far out must you go to have half of the cloud?
:::

::: exercise exr:com-charge-of-three {level=3 kind=computation}
An ion with the charge number 3 is in a salt with single charges, 0.10 mol/kg. Look at a place 0.50 nm from its centre. (a) Compute $x = e\varphi/k_\mathrm{B}T$ with the law of the cloud. (b) How often is a minus ion there, compared with far away, by the curve $\mathrm{e}^{x}$ and by the line $1 + x$? And a plus ion? (c) By what factor is the charge of the line too small? (d) The line gives a negative number for one kind of ion. What does that tell you about the law of the cloud at this place?
:::

::: exercise exr:com-no-size-in-it {level=3 kind=derivation}
Now the cloud begins at the distance $a$ from the centre of the ion. Inside there is no charge but the ion's own. (a) Outside, $\varphi = C\,\mathrm{e}^{-r/\lambda_\mathrm{D}}/r$ as before. Find $C$ from the law of the field at $r = a$: the field there must be that of the bare ion. (b) Inside, the potential is that of the bare ion plus a constant. Show that the constant is $-z_\mathrm{B}e/[4\pi\varepsilon_\mathrm{r}\varepsilon_0(\lambda_\mathrm{D} + a)]$. (c) Conclude @eq:com-two-lengths-size. (d) Why is there no size in the limiting law, although every ion has one?
:::

::: exercise exr:com-blood-and-water {level=3 kind=context}
A laboratory measures calcium in blood with an electrode that feels the activity of $\ce{Ca^2+}$. Suppose that the ionic strength of the sample is 0.15 mol/kg, and that it has 1.2 mmol/L of free calcium. (a) Estimate $\gamma$ of $\ce{Ca^2+}$ with a size of 0.50 nm. How large is the activity? (b) Somebody makes a standard with 1.2 mmol/L of calcium chloride in clean water. What is $\gamma$ there? (c) How large a wrong value would the blood get from this standard? (d) What do you put into the standard to avoid the mistake? Why does nobody need to know $\gamma$ then?
:::

::: exercise exr:com-fast-field {level=3 kind=estimation}
**Which part is slow?** The field in a solution of $\ce{KCl}$ with 0.0010 mol/L turns round again and again. (a) How long does a cloud need to form again? Use $D = 2.0\times10^{-9}$ m²/s. (b) At about which frequency does the second brake begin to fall away, if this happens at $f \approx 1/(2\pi t)$? (c) By how many percent can $\Lambda$ grow at most? Use the two brakes of @ex:com-brakes. (d) A meter for conductivity works at a few kilohertz. Does it see this effect? (e) Somebody goes to 0.10 mol/L. Is the experiment easier or harder?
:::
