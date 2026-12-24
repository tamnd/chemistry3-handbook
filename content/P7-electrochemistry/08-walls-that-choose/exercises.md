---
title: Problems
---

You need $RT/F = \qty{25.7}{mV}$ at 25 °C and 26.7 mV at 37 °C, $F = \qty{96485}{C/mol}$, and 1 µF/cm² for a wall. "The cell of this chapter" has 100 mmol/L of $\ce{K+}$ and 12 of $\ce{Na+}$ inside, 4 and 145 outside, and 37 °C. Take concentrations in place of activities. All solutions here are solutions on paper.

## Short ones {#sec:wal-short-ones}

::: exercise exr:wal-sixty-millivolts {level=1 kind=computation}
A round cell has a radius of 5 µm and 0.14 mol/L of potassium. How many ions sit on each square centimetre of its wall when the inside is 60 mV more negative? How many are that for the whole cell, and which part of its potassium is it?
:::

::: exercise exr:wal-point-on-the-curve {level=1 kind=computation views=true}
A gel in potassium chloride at 25 °C holds 0.20 mol/L of $\ce{K+}$ and 0.050 mol/L of $\ce{Cl-}$. Find this point in @fig:wal-products-are-equal. (a) How much salt is outside, and how many fixed charges are in the gel? (b) Compute the voltage. (c) Draw the potential along a line from the water into the gel. (d) Say in one sentence, without a symbol, why the gel is negative although it is neutral.
:::

::: exercise exr:wal-chloride-too {level=1 kind=computation}
The cell of this chapter has $P_{\ce{Na}}/P_{\ce{K}} = 0.04$. Compute the voltage. Now chloride can cross as well, with $P_{\ce{Cl}}/P_{\ce{K}} = 0.45$, and there are 10 mmol/L inside and 110 outside. Compute again. Why does such an easy ion change so little?
:::

::: exercise exr:wal-read-a-glass {level=1 kind=computation}
A glass electrode shows 0 mV at pH 7. In a sample it shows −118 mV, inside the glass minus sample as in @eq:wal-selectivity. Which pH has the sample at 25 °C? Somebody notes later that it was a cold room with 5 °C. Which pH was it then?
:::

## Two ideas in each {#sec:wal-two-ideas}

::: exercise exr:wal-ratio-from-voltage {level=2 kind=computation}
A meter shows −70 mV for the cell of this chapter. Only $\ce{K+}$ and $\ce{Na+}$ cross. How large is $P_{\ce{Na}}/P_{\ce{K}}$? How far does your answer move if the meter is wrong by 2 mV?
:::

::: exercise exr:wal-potassium-doubled {level=2 kind=computation}
The potassium outside the cell of this chapter grows from 4 to 8 mmol/L. Compute the new voltage for $P_{\ce{Na}}/P_{\ce{K}} = 0$, 0.01 and 0.04. Then keep 4 mmol/L and double the *sodium* outside, for the same three walls. In which wall does the potassium count most, and in which one the sodium? Explain with the numerator of @eq:wal-goldman.
:::

::: exercise exr:wal-strong-salt {level=2 kind=computation}
A sheet has 1.0 mol/L of fixed minus charges and lies in potassium chloride. (a) Show that inside the sheet $c_{\ce{Cl}}/c_{\ce{K}} = \mathrm{e}^{2u}$. (b) Compute this ratio for 0.010, 0.10 and 1.0 mol/L of salt outside. (c) At which salt concentration is there one chloride for ten potassium ions in the sheet?
:::

::: exercise exr:wal-pump-current {level=2 kind=estimation}
Take a wall that loses $8\times10^{-11}$ mol of $\ce{K+}$ on each square centimetre in a second. The sodium pump brings it back. (a) How much ATP does it use, and how much $\ce{Na+}$ does it carry? (b) Which net current does the pump make, in µA/cm²? Take 1000 ohm cm² for the resistance of the wall. How many millivolts does the pump add directly? (c) One mole of ATP gives about 50 kJ in a cell. How many watts does a square centimetre need?
:::

::: exercise exr:wal-flux-and-voltage {level=2 kind=data views=true}
Use @fig:wal-flux-against-voltage. (a) Read the voltages at which each of the three curves crosses zero, and say in words what each of them means. (b) Read both fluxes at −78 mV. What do you notice? (c) A cell opens more doors, and $P_{\ce{Na}}$ doubles. Draw the new curve of sodium and the new sum. In which direction does the zero move? (d) Compute it with @eq:wal-goldman and compare with your drawing.
:::

::: exercise exr:wal-where-are-the-volts {level=2 kind=estimation}
**Where are the volts?** A gel with 0.10 mol/L of fixed minus charges is at rest in 0.10 mol/L of potassium chloride at 25 °C. (a) You put one end of a salt bridge into the gel and one into the water, each with a quiet electrode behind it. What does a voltmeter show? (b) You take the bridges away and put two bare silver wires with silver chloride straight into the gel and into the water. $\ce{Cl-}$ takes part in their reaction. What does the voltmeter show now? Use @law:sit-equal-at-rest. (c) Where have the volts of (a) gone?
:::

::: exercise exr:wal-which-part-is-slow {level=2 kind=estimation}
**Which part is slow?** Two things happen in a nerve fibre of 0.50 mm: the wall takes up charge, and the concentrations change. Take 1.5 µF/cm² and 1000 ohm cm² for the wall, 345 mmol/L of $\ce{K+}$ inside, and a leak of $8\times10^{-11}$ mol/(cm² s). (a) How long does the wall need to fill, about? (b) How long does it take until a tenth of the potassium has gone, if no pump works? (c) How many signals of 88 mV would it take in place of the leak? (d) What does a poison of the pump do in the first second?
:::

## Longer ones {#sec:wal-longer-ones}

::: exercise exr:wal-flux-in-a-field {level=3 kind=derivation}
Derive @eq:wal-flux-plus. An ion with one plus charge crosses a wall of the thickness $d$. The potential falls in a straight line from $\Delta\varphi$ at the inside to zero at the outside. At each depth $x$ the ion spreads out and is pushed by the field:
$$ J = -D\Bigl(\frac{\mathrm{d}c}{\mathrm{d}x} - \frac{u}{d}\,c\Bigr). $$
In the steady state $J$ is the same at each depth. In the wall next to the water the concentration is $\beta$ times that of the water. (a) Solve for $c(x)$. (b) Use the two ends and find $J$. (c) What is $P$ in terms of $D$, $\beta$ and $d$? (d) Test the result at $u = 0$ and for a large positive $u$, and say in words what happens there.
:::

::: exercise exr:wal-donnan-with-calcium {level=3 kind=derivation}
A gel has the concentration $c_\mathrm{X}$ of fixed minus charges, one on each place. It lies in calcium chloride with the concentration $c$. (a) Write the two balances with $y = \mathrm{e}^{u}$ and show that $2c\,(y^{-2} - y) = c_\mathrm{X}$. (b) Solve by trying for $c_\mathrm{X} = 0.10$ and $c = 0.10$ mol/L, and for $c = 0.010$. Give the voltage at 25 °C and both ions in the gel. (c) Compare with potassium chloride that has the same chloride outside. Why does calcium make a smaller voltage?
:::

::: exercise exr:wal-goldman-to-nernst {level=3 kind=derivation}
(a) Show that a small ease $p = P_{\ce{Na}}/P_{\ce{K}}$ moves the voltage from the balance of potassium by about
$$ \frac{RT}{F}\Bigl(\frac{c_{\ce{Na}}^\mathrm{out}}{c_{\ce{K}}^\mathrm{out}} - \frac{c_{\ce{Na}}^\mathrm{in}}{c_{\ce{K}}^\mathrm{in}}\Bigr)p. $$
(b) How far does the voltage move for $p = 10^{-4}$, $10^{-3}$ and $10^{-2}$ in the cell of this chapter, with this short form and with the full equation? (c) Up to which $p$ may you say "a wall for potassium only", if your meter is good to 1 mV? (d) Now take @eq:wal-batteries in place of Goldman. Which ratio $g_{\ce{Na}}/g_{\ce{K}}$ gives −77.8 mV? Why is it not 0.01?
:::

::: exercise exr:wal-energy-of-leaks {level=3 kind=estimation}
What does a brain pay for its leaks? Take 10 W for all its sodium pumps; this is an assumption for the estimate. One mole of ATP gives about 50 kJ in a cell (@ex:cou-atp-in-the-cell). (a) How many moles of ATP are that in a second, and how many kilograms in a day, with 507 g/mol? How can that be? (b) How much $\ce{Na+}$ is pumped out in a day? (c) Take the leak of @exr:wal-pump-current. How large is the wall that leaks so much? (d) How many kilojoules does one turn of the pump store for one mole of ATP in the cell of this chapter at −70 mV? Which part of the 50 kJ is that? (e) Which of your numbers would you trust to a factor of two?
:::
