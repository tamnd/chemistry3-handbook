---
title: The flat cloud
---

In Chapter 3 a cloud stood around one ion. Now let the ion grow. Make it as large as a pea, then as large as a house, and stand in front of it. Its skin is a flat wall. The cloud is still there, and it is a flat haze in front of the wall (@fig:lay-ball-to-sheet).

::: figure fig:lay-ball-to-sheet {fig=p7-04-ball-to-sheet width=1}
The cloud around a small ball, around a larger one, and at a wall. The thickness is the same in all three, because it belongs to the solution.
:::

Everything that made the cloud is still true. The pull of the charge brings ions of the other sign, and the heat blurs them. The thickness is $\lambda_\mathrm{D}$ again. Two things are new. The wall is flat, and that makes the sum easier. And the voltage can be large, and that makes the straight line of Chapter 3 useless. We need the whole curve this time.

## Ions at a wall {#sec:lay-ions-at-a-wall}

Take a salt with single charges and the concentration $c$. Call the potential $\varphi$, and count it from the middle of the water, where it is zero. At the wall it is $\varphi_0$. With $f = F/(RT) = \qty{38.9}{V^{-1}}$, the law of Boltzmann gives
$$ c_+ = c\,\mathrm{e}^{-f\varphi}, \qquad c_- = c\,\mathrm{e}^{+f\varphi}. $$ {#eq:lay-ions}
A wall with $\varphi_0 = \qty{50}{mV}$ has $\mathrm{e}^{1.95} = 7.0$ times the usual number of minus ions in front of it, and a seventh of the plus ions (@fig:lay-sheet-and-cloud).

::: figure fig:lay-sheet-and-cloud {fig=p7-04-sheet-and-cloud width=1}
Both ions in front of a wall in 0.01 mol/L of salt, for 25, 50 and 100 mV. At 25 mV the extra minus ions carry 62 percent of the charge, and the lack of plus ions carries 38. At 100 mV the extra minus ions carry 88 percent. Each picture has its own scale. Computed.
:::

How much charge is in the haze? You could solve the equation for $\varphi(x)$ and add up. There is a shorter way that needs no solution. It asks what holds the haze in place.

## A push and a pull {#sec:lay-push-and-pull}

Look at a thin slice of the haze. The ions are crowded near the wall and thin out farther away. Such a crowd pushes outwards like a gas. Its pressure is $RT$ times the concentration of all particles. The field pulls the charge of the slice towards the wall. The slice stands still, so the push and the pull are equal, in each slice.

::: figure fig:lay-push-and-pull {fig=p7-04-push-and-pull width=1}
One slice of the haze. On its left the ions are denser, so their pressure pushes it to the right. The field pulls its charge to the left. In each slice the two are equal.
:::

::: derivation der:lay-balance (The charge from a balance) {lean="none: a balance of forces with calculus on named functions"}
Let $x$ be the distance from the wall and $\mathcal E$ the field. The charge for each volume is $\rho$, and $\varepsilon = \varepsilon_\mathrm{r}\varepsilon_0$.

*The push.* All ions together have the pressure $p = RT(c_+ + c_-)$. If it falls along $x$, the slice feels a push. At rest, the push and the pull of the field balance:
$$ \frac{\mathrm{d}p}{\mathrm{d}x} = \rho\,\mathcal E. $$

*The field.* Charge is what changes a field along a line: $\rho = \varepsilon\,\mathrm{d}\mathcal E/\mathrm{d}x$. Put it in:
$$ \frac{\mathrm{d}p}{\mathrm{d}x} = \varepsilon\,\mathcal E\,\frac{\mathrm{d}\mathcal E}{\mathrm{d}x} = \frac{\mathrm{d}}{\mathrm{d}x}\left(\tfrac12\varepsilon\,\mathcal E^2\right). $$

*From far away to the wall.* So $p$ and $\frac12\varepsilon\mathcal E^2$ change by the same amount everywhere. Far away the field is zero and the pressure is $2cRT$. At the wall
$$ \tfrac12\varepsilon\,\mathcal E^2 = RT\left(c_+ + c_- - 2c\right) = cRT\left(\mathrm{e}^{f\varphi_0} + \mathrm{e}^{-f\varphi_0} - 2\right). $$ {#eq:lay-pressure}

*A square.* The bracket is $(\mathrm{e}^{f\varphi_0/2} - \mathrm{e}^{-f\varphi_0/2})^2 = 4\sinh^2(f\varphi_0/2)$. The charge of the wall gives the field in front of it, $\sigma = \varepsilon\mathcal E$. Take the root.
:::

::: law law:lay-flat-cloud (The flat cloud) {lean="none: follows from the balance above"}
A flat wall with the potential $\varphi_0$ against the middle of a solution of single charges has the charge
$$ \sigma = \sqrt{8\,\varepsilon_\mathrm{r}\varepsilon_0\,RT\,c}\;\sinh\!\left(\frac{f\varphi_0}{2}\right). $$ {#eq:lay-flat-cloud}
Here $c$ is in mol/m³. The ions are points, and the water is a smooth stuff.
:::

The function sinh is half of $\mathrm{e}^x - \mathrm{e}^{-x}$. For small $x$ it is $x$ itself, and for large $x$ it grows like $\mathrm{e}^x/2$. So the charge starts as a straight line and then runs up steeply (@fig:lay-charge-grows-too-fast). In 0.1 mol/L the front factor is 3.7 µC/cm². At 50 mV the cloud holds 4.2 µC/cm², and at 100 mV 12.7. At 200 mV it would hold 91.

::: figure fig:lay-charge-grows-too-fast {fig=p7-04-charge-grows-too-fast width=1}
Charge against the voltage of the wall for the cloud of points, for three concentrations. The grey line at 16 µC/cm² is one single charge for each square nanometre. Computed.
:::

::: figure fig:lay-path-of-the-sheet {fig=p7-04-path-of-the-sheet width=1}
The derivation in four steps. The balance in the middle replaces the hard equation for the potential.
:::

## The dip {#sec:lay-the-dip}

Now the capacitance. Take the slope of @eq:lay-flat-cloud.

::: derivation der:lay-capacitance (The capacitance of the cloud) {lean="none: a derivative of a named function"}
The slope of $\sinh(f\varphi_0/2)$ is $\frac f2\cosh(f\varphi_0/2)$. So
$$ C_\text{cloud} = \frac f2\sqrt{8\,\varepsilon_\mathrm{r}\varepsilon_0\,RT\,c}\;\cosh\!\left(\frac{f\varphi_0}{2}\right). $$
Put $f = F/(RT)$ into the root: the front part is $\sqrt{2F^2c\,\varepsilon_\mathrm{r}\varepsilon_0/(RT)}$. With $\lambda_\mathrm{D} = \sqrt{\varepsilon_\mathrm{r}\varepsilon_0RT/(2F^2c)}$ this is $\varepsilon_\mathrm{r}\varepsilon_0/\lambda_\mathrm{D}$:
$$ C_\text{cloud} = \frac{\varepsilon_\mathrm{r}\varepsilon_0}{\lambda_\mathrm{D}}\,\cosh\!\left(\frac{f\varphi_0}{2}\right). $$ {#eq:lay-cloud-capacitance}
:::

Read the front part. It is the law of a capacitor with two plates, and the gap is $\lambda_\mathrm{D}$. *At small voltage, the haze is as good as a second plate at the Debye length.* You met this sentence in @sec:com-what-it-feels with a ball. The function cosh is 1 at zero and grows on both sides. So the capacitance has its lowest value at the voltage where the wall has no charge. It has a dip.

::: example ex:lay-dip (The bottom of the dip)
How large is the capacitance of the cloud at $\varphi_0 = 0$ in 0.001, 0.01 and 0.1 mol/L?

*Solution.* For 0.001 mol/L $\lambda_\mathrm{D} = \qty{9.61}{nm}$, and
$$ \frac{\qty{78.4}{} \times \qty{8.854e-12}{}}{\qty{9.61e-9}{}} = \qty{0.0722}{F/m^2} = \qty{7.2}{}\ \text{µF/cm}^2. $$
For ten times as much salt the length is smaller by $\sqrt{10}$, so we get 22.8, and then 72 µF/cm².

*Look at it.* A hundred times as much salt makes the bottom ten times higher.
:::

::: figure fig:lay-the-dip {fig=p7-04-the-dip width=1}
The capacitance of the cloud against the voltage of the wall. In thin solution the dip reaches far down. At 100 mV each curve is 3.6 times as high as at its bottom. Computed.
:::

Why is there a dip at all? At zero the wall has no cloud. A little more voltage brings the first ions, and they come from far away in a thin haze. At a higher voltage the haze is already dense and close to the wall. New charge finds its place nearer, so the gap is smaller. *The gap of this capacitor shrinks while you fill it.*

::: check chk:the-flat-cloud
1. In which of the four steps of @fig:lay-path-of-the-sheet do we use that the wall is flat?
2. The salt becomes four times as concentrated. By what factor do $\lambda_\mathrm{D}$, the charge at 20 mV and the bottom of the dip change?
3. At $\varphi_0 = \qty{100}{mV}$, what part of the ions at the wall is plus? Use @eq:lay-ions.
4. How hard does the crowd press on the metal in 0.1 mol/L at 50 mV? Use @eq:lay-pressure, and compare with the tyre of a car, about 2 bar above the air.
:::
