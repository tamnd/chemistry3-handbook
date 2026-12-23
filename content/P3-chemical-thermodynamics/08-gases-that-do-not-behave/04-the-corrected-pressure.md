---
title: The Corrected Pressure
---

In Chapter 7 you had $\mu = \mu^\circ + RT\ln(p/p^\circ)$, and it was the most useful line of the book. It gave the drying of a shirt and the smell of a kitchen. It is also a line for ideal gases only. What do we do at 50 bar?

## Where p fails {#sec:fug-p-fails}

Go back one step, to $\mathrm{d}\mu = V_\mathrm{m}\,\mathrm{d}p$. This is true for every substance, because it comes from $G$ and not from a gas law. Only the next move used the gas law: it put in $V_\mathrm{m} = RT/p$, and then the logarithm came out. A real gas has another $V_\mathrm{m}$. So its $\mu$ leaves the straight line, and @fig:fug-p-fails shows how far.

::: figure fig:fug-p-fails {fig=p3-08-where-p-fails width=1}
$\mu$ of carbon dioxide at 320 K against the pressure on a scale of powers. The dashed line is the ideal gas. At low pressure the two are one. At 50 bar the real gas lies lower by 0.56 kJ/mol. Computed from [@nistgas2026].
:::

Why lower? The molecules pull each other, so the gas needs less room, and $\mu$ climbs more slowly. A reaction that makes this gas then goes a little further than the ideal formula says.

You could now throw the logarithm away and write a long formula for each gas. Gilbert Lewis had a better idea. Keep the formula, and correct the pressure.

::: definition def:fug-fugacity (Fugacity) {concept=fugacity lean="none: the name of a corrected pressure; the model is physics"}
The **fugacity** $f$ of a gas is the number, with the unit of a pressure, that makes
$$ \mu = \mu^\circ + RT\ln\frac{f}{p^\circ} $$ {#eq:fug-fugacity}
true at each pressure, with the $\mu^\circ$ of the ideal gas. At low pressure $f$ and $p$ become equal. The ratio $\phi = f/p$ is the *fugacity coefficient*.
:::

Is this a trick? It is a name, and a name explains nothing. The definition moves all the trouble into $f$. It pays only if somebody can tell you $f$ without measuring $\mu$. And that can be done with a gauge and a volume.

## An area gives the answer {#sec:fug-area}

::: derivation der:fug-phi-from-z (The coefficient from the volume) {lean="none: a difference of two integrals of measured quantities; the model is physics"}
Take one mole of the real gas and one mole of an ideal gas at the same temperature, and raise the pressure of both by $\mathrm{d}p'$:
$$ \mathrm{d}\mu = V_\mathrm{m}\,\mathrm{d}p', \qquad \mathrm{d}\mu_\text{ideal} = \frac{RT}{p'}\,\mathrm{d}p'. $$
Subtract, and add up from a tiny pressure $p_0$ to the pressure $p$:
$$ \left[\mu - \mu_\text{ideal}\right]_{p} - \left[\mu - \mu_\text{ideal}\right]_{p_0} = \int_{p_0}^{p}\left(V_\mathrm{m} - \frac{RT}{p'}\right)\mathrm{d}p'. $$
Now let $p_0$ go to zero. There each gas is ideal, so the second bracket goes to zero. And the first one? By @eq:fug-fugacity and the ideal formula it is $RT\ln(f/p^\circ) - RT\ln(p/p^\circ) = RT\ln\phi$. Divide by $RT$:
$$ \ln\phi = \int_0^p\left(\frac{pV_\mathrm{m}}{RT} - 1\right)\frac{\mathrm{d}p'}{p'}, $$ {#eq:fug-phi}
where $pV_\mathrm{m}/(RT)$ is taken at the pressure $p'$.

*But wait.* There is a $1/p'$ in it, and we start at zero. Does the integral explode? No. The bracket goes to zero as well, and @eq:fug-virial-p says how: it is $Bp'/(RT)$. So the function under the integral starts at $B/(RT)$, a plain number.

*At low pressure* it stays there, and the area is a rectangle:
$$ \ln\phi \approx \frac{Bp}{RT}. $$ {#eq:fug-phi-b}

*A check.* For an ideal gas the bracket is zero everywhere, so $\phi = 1$ and $f = p$.
:::

In words: plot how far the gas is from ideal, divided by the pressure, and take the area up to your pressure. @fig:fug-area does it for carbon dioxide.

::: figure fig:fug-area {fig=p3-08-fugacity-area width=1 interactive=fugacity-area}
Carbon dioxide at 320 K. Above: the function under the integral, and the area up to 50 bar. Below: $\phi$, which is e to the power of this area. The area lies below zero, so $\phi$ is smaller than 1 [@nistgas2026].
:::

::: example ex:fug-phi (Carbon dioxide at 50 bar, four ways)
$T = 320$ K, so $RT = 26.61$ L bar/mol. How large is $\phi$ at 50 bar?

- *With the constants of van der Waals.* $B = b - a/(RT) = 0.0428 - 3.66/26.61 = -0.0947$ L/mol. Then $\ln\phi = -0.0947 \times 50/26.61 = -0.178$, and $\phi = 0.837$. This $B$ is computed and not measured.
- *With the measured slope.* $B = -0.1045$ L/mol [@nistgas2026] gives $\ln\phi = -0.196$ and $\phi = 0.822$.
- *With the area.* The table of volumes and @eq:fug-phi give $\ln\phi = -0.2106$ and $\phi = 0.810$. This is the value to believe.
- *With the equation of Peng and Robinson.* The next derivation gives $\phi = 0.794$.

So $f = 0.810 \times 50 = 40.5$ bar. The gauge shows 50, and in $\mu$ the gas counts as 40.5.
:::

All four agree on the main thing: at 50 bar one fifth is missing. And at 10 bar? There $\phi$ is 0.96 at 320 K. At 25 °C and 10 bar nitrogen has 0.998, and you may forget it. That is the rule for daily work: *ask how far the gas is from becoming a liquid*, and then decide.

## From an equation of state {#sec:fug-phi-equation}

A table has a line for each pressure. An equation like the one of Peng and Robinson gives $p$ for a volume, and not the volume for a $p$. For it we turn the area on its side.

::: derivation der:fug-phi-from-v (The coefficient from an equation of state) {lean="none: a change of the variable in an integral and partial fractions, done by hand"}
In @eq:fug-phi multiply by $RT$. The two parts under the integral are $V_\mathrm{m}\,\mathrm{d}p$ and $RT\,\mathrm{d}p/p$. In the formulas for $\phi$ we write $z$ for $pV_\mathrm{m}/(RT)$.

*First part.* By the product rule $V_\mathrm{m}\,\mathrm{d}p = \mathrm{d}(pV_\mathrm{m}) - p\,\mathrm{d}V_\mathrm{m}$. At zero pressure $pV_\mathrm{m}$ is $RT$.

*Second part.* $p = zRT/V_\mathrm{m}$, so $\mathrm{d}p/p = \mathrm{d}z/z - \mathrm{d}V_\mathrm{m}/V_\mathrm{m}$. At zero pressure $z = 1$ and the volume has no end.

Put both together:
$$ RT\ln\phi = pV_\mathrm{m} - RT - RT\ln z - \int_\infty^{V_\mathrm{m}}\left(p - \frac{RT}{V}\right)\mathrm{d}V. $$ {#eq:fug-phi-v}
Now put in @eq:fug-peng-robinson. The part with $RT$ gives $RT\ln\big((V_\mathrm{m}-b)/V_\mathrm{m}\big)$. For the pull, split the bottom into two factors, $V^2 + 2bV - b^2 = \big(V + (1+\sqrt2)b\big)\big(V + (1-\sqrt2)b\big)$. Then
$$ \frac{1}{V^2+2bV-b^2} = \frac{1}{2\sqrt2\,b}\left[\frac{1}{V+(1-\sqrt2)b} - \frac{1}{V+(1+\sqrt2)b}\right], $$
and each piece gives a logarithm. Collect all terms and divide by $RT$:
$$ \ln\phi = z - 1 - \ln\frac{p(V_\mathrm{m}-b)}{RT} - \frac{a}{2\sqrt2\,bRT}\,\ln\frac{V_\mathrm{m}+(1+\sqrt2)b}{V_\mathrm{m}+(1-\sqrt2)b}. $$ {#eq:fug-phi-pr}

*A check with numbers.* For carbon dioxide at 320 K and 50 bar the equation has $a = 3.820$ L² bar/mol², $b = 0.02667$ L/mol, $V_\mathrm{m} = 0.4013$ L/mol and $z = 0.7541$. The three terms are $-0.2459$, $+0.3510$ and $-1.9036 \times 0.1767 = -0.3364$. The sum is $-0.2313$, so $\phi = 0.794$.
:::

The same formula has a gift in it. Put the liquid volume in, and you get $\phi$ of the *liquid*. A liquid has a fugacity too. On the flat piece of Andrews liquid and gas have the same $\mu$, so they have the same $f$. To find the pressure of boiling, a computer does not count squares. It changes $p$ until the two $\phi$ agree.

## One map, and four hot gases {#sec:fug-hot-gases}

By the law of corresponding states you need no new sum for each gas. @fig:fug-phi-map has $\phi$ for round molecules, with both axes in critical units.

::: figure fig:fug-phi-map {fig=p3-08-phi-map width=1}
$\phi$ for a gas with $\omega = 0$, by the equation of Peng and Robinson. Find your temperature and your pressure in critical units. For argon, methane and nitrogen it reads a little low: by 2 to 4 percent at the critical pressure and by 5 to 6 percent at three times that.
:::

Read it from the left to the right: at low pressure $\phi$ is 1. Near the critical temperature it falls fast. Above about three times the critical temperature it stays close to 1 and then goes over it.

And now to the furnace. @fig:fug-four-gases has four gases at 450 °C, where factories make ammonia.

::: figure fig:fug-four-gases {fig=p3-08-phi-of-four-gases width=1}
$\phi$ of four pure gases at 723 K. Nitrogen and hydrogen are over 1, and ammonia is below it [@nistgas2026].
:::

Do you remember your choice? One mole of nitrogen at 450 °C and 300 bar has $pV_\mathrm{m}/(RT) = 1.133$. It needs *more* room than the law gives it, 13 percent more. At 723 K nitrogen is far above its Boyle temperature of 325 K. The molecules are too fast to hold each other, and their size counts. If you thought of the tube of Andrews and wrote "less", you were in good company, and there $B$ had the other sign.

Its $\phi$ is 1.137. So nitrogen at 300 bar pushes like an ideal gas at 341 bar, and ammonia at 300 bar only like 276 bar. Both differences help the factory. The starting gases push more, and the product pushes less. How much more ammonia this gives is a question for Chapter 13.

@fig:fug-in-words has the whole way of this section in three steps.

::: figure fig:fug-in-words {fig=p3-08-corrected-pressure-in-words width=1}
From the volume to the chemical potential. A volume can be measured, and $\mu$ cannot.
:::

::: check chk:fug-phi
1. In @fig:fug-check-phi, which gas has $\phi > 1$ at the pressure of the dashed line? Which one has $\phi < 1$? For the third one you have to look twice.
2. A gas has $B = -50$ cm³/mol at 300 K. What is $\phi$ at 10 bar?
3. At one pressure $pV_\mathrm{m}/(RT)$ of a gas is exactly 1. Is $\phi$ also 1 there?
4. Liquid and gas stand side by side at 48.6 bar. The gas has $f = 35$ bar. What is $f$ of the liquid?
:::

::: figure fig:fug-check-phi {fig=p3-08-check-phi width=0.9}
For @chk:fug-phi. Three gases at one temperature. The area between a line and zero, up to the dashed line, decides.
:::

In a reactor ammonia is never pure. Its molecules fly among nitrogen and hydrogen, and they feel all of them. Is $\phi$ of ammonia the same there?
