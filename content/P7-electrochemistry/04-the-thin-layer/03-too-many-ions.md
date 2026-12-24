---
title: Too many ions
---

The law of the flat cloud has no upper end. Set 0.5 V into it, and the sinh gives a number with four digits. An hour with a calculator would tell you that something breaks long before.

## 240 moles in a litre {#sec:lay-too-many}

::: example ex:lay-impossible (What 200 mV would do)
A wall has $\varphi_0 = \qty{200}{mV}$ in a solution with 0.1 mol/L. How concentrated are the minus ions at the wall?

*Solution.* By @eq:lay-ions, $\mathrm{e}^{38.9\times0.200} = 2400$. So the answer is 240 mol/L.

*Is that possible?* Pure water has 55 mol of molecules in a litre. In 240 mol/L each ion would own a cube with an edge of 0.19 nm. A sodium ion without any water is 0.20 nm wide.
:::

It is not possible. The theory gave us points, and points can stand on top of each other. Real ions wear water. Take 0.8 nm for the width of an ion with one molecule of water on each side. Then a litre holds 3.2 mol of them, packed like boxes. Our solution with 0.1 mol/L reaches this limit at a potential of 90 mV.

::: figure fig:lay-two-hundred-forty-moles {fig=p7-04-two-hundred-forty-moles width=1}
Two cubes with an edge of 2.4 nm at the wall, seen from the side. Left: the law asks for 2000 points at 200 mV, and we draw one in ten. Right: the ions with their water that find a place. There are 27, three for each edge.
:::

Now you see why this trouble never came in Chapter 3. There the ion in the middle had one charge, and we stayed away from it. Here the voltage is in *our* hand. An ion cannot choose its potential, and an electrode must take the one that we give it.

## The hard layer {#sec:lay-hard-layer}

An ion with its water cannot come nearer than its own size. So between the metal and the first ions there is a space with no charge in it. In 1924 Otto Stern put the two pictures together: ions that stand at the wall in a sheet, and behind them the haze [@wikipediadoublelayer2026]. We call the empty space the *hard layer*. It has a fixed thickness, and it does not care how much salt there is.

::: figure fig:lay-hard-layer {fig=p7-04-hard-layer width=1}
The border of a metal and salt water. Molecules of water stand at the metal. The first ions come as near as their water lets them. Behind them the haze begins. The widths are to scale for 0.1 mol/L, and the ions are drawn as discs.
:::

It is a capacitor of the old kind. Its gap is 0.3 nm. With the permittivity of water, 78.4, it would have 230 µF/cm². With 20 µF/cm² in the books, something is off by a factor of ten. The gap cannot be so much wider. So the permittivity must be smaller. In a glass of water the molecules turn in the field, and that is where the 78 comes from. At the metal they are held and cannot turn freely (@fig:lay-water-that-cannot-turn). What is left is about 6 [@wikipediadoublelayer2026]:
$$ C_\text{hard} = \frac{6 \times 8.854\times10^{-12}}{0.3\times10^{-9}} = \qty{0.18}{F/m^2} = 18\ \text{µF/cm}^2. $$ {#eq:lay-hard}

::: figure fig:lay-water-that-cannot-turn {fig=p7-04-water-that-cannot-turn width=1}
Left: molecules in the middle of the water turn a little with the field, and their own fields weaken it. Right: molecules at the metal are held. They turn less, so the field stays strong.
:::

This number comes from one length and one permittivity, and both are rough. Do not read it as a measurement. It says that 20 is a sensible size, and that nobody should look for 200 or for 2.

## Two in a row {#sec:lay-two-in-a-row}

So there are two capacitors, one behind the other. Which one do you measure?

::: figure fig:lay-two-in-series {fig=p7-04-two-in-series width=1}
The hard layer and the cloud as two capacitors in a row. The same charge sits on both. The volts are shared, and the smaller capacitor gets more of them.
:::

::: derivation der:lay-two-in-series (The smaller one decides) {lean="none: a sum of two voltages"}
The voltage across the border is the sum of two steps, $E = \varphi_\text{hard} + \varphi_0$ and a constant. The charge $\sigma$ on the metal is the charge that stands behind both steps. So one more bit of charge $\mathrm{d}\sigma$ costs
$$ \mathrm{d}E = \frac{\mathrm{d}\sigma}{C_\text{hard}} + \frac{\mathrm{d}\sigma}{C_\text{cloud}}. $$
Divide by $\mathrm{d}\sigma$, and use @eq:lay-capacitance:
$$ \frac{1}{C_\mathrm{d}} = \frac{1}{C_\text{hard}} + \frac{1}{C_\text{cloud}}. $$ {#eq:lay-series}
The sum on the right is larger than each of its parts. So $C_\mathrm{d}$ is smaller than the smaller one of the two.
:::

Put 20 µF/cm² for the hard layer. At the bottom of the dip we get

| Salt, mol/L | $\lambda_\mathrm{D}$, nm | cloud, µF/cm² | both in a row, µF/cm² | part of a small voltage that lies in the cloud |
| --- | --- | --- | --- | --- |
| 0.0001 | 30.4 | 2.3 | 2.0 | 90 percent |
| 0.001 | 9.6 | 7.2 | 5.3 | 73 percent |
| 0.01 | 3.0 | 22.8 | 10.7 | 47 percent |
| 0.1 | 0.96 | 72 | 15.7 | 22 percent |
| 1 | 0.30 | 228 | 18.4 | 8 percent |

In thin salt the cloud decides, and in strong salt the hard layer does. That answers the question at the start of the chapter. A thousand times as much salt, from 0.0001 to 0.1 mol/L, makes the cloud 32 times better. This is answer C, and it forgets the partner. The two in a row grow from 2.05 to 15.7, and that is a factor of 7.6. B is right.

::: figure fig:lay-series-dial {fig=p7-04-series-dial width=1}
The capacitance of both layers in a row against the voltage, for four concentrations. The hard layer puts a ceiling of 20 µF/cm² over all of them. In 0.1 mol/L hardly a dip is left. Computed.
:::

The partner also saves the cloud from the 240 mol/L. Put 0.5 V across the border in 0.1 mol/L. The cloud gets only 80 mV, and the hard layer takes the other 420 (@fig:lay-fall-of-the-potential). The minus ions at the inner edge are then 23 times as dense as usual, 2.3 mol/L. That is a lot, and they find a place.

::: figure fig:lay-fall-of-the-potential {fig=p7-04-fall-of-the-potential width=1}
The potential from the metal into the water, for a step of 0.2 V in three concentrations. The straight part is the hard layer and the bent part is the cloud. In thin salt most of the fall is far from the metal. Computed.
:::

For Chapter 7 this figure is a warning. A reaction at the metal feels only the part of the voltage that lies between the metal and the place of the ion. In 0.1 mol/L that is nearly all of it. In thin salt, and at a small voltage, it is a small part. This is one reason why people add much salt before they measure a rate.

::: figure fig:lay-check-who-decides {fig=p7-04-check-who-decides width=1}
Four borders for the question below, with the hard layer and the cloud as numbers. Two of the four numbers for both in a row are missing.
:::

::: check chk:too-many-ions
1. Fill in the two missing numbers of @fig:lay-check-who-decides. In which of the four borders would a better cloud help?
2. The hard layer gets twice as thick, because the ions wear more water. What happens to $C_\mathrm{d}$ in 0.0001 and in 1 mol/L?
3. You plot $1/C_\mathrm{d}$ at the bottom of the dip against $1/C_\text{cloud}$ for many concentrations. What line do you get from @eq:lay-series? What are its slope and its height at the left end?
4. Why does the hard layer make the dip less deep, although it knows nothing of the salt?
:::
