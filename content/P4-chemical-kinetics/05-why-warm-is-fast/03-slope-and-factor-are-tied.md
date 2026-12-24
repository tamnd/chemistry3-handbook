---
title: Slope and factor are tied
---

Two groups measure the same reaction. The first reports $E_\mathrm{a} = 102$ kJ/mol and $A = \qty{2.7e13}{s^{-1}}$. The second has $E_\mathrm{a} = 105$ kJ/mol and $A = \qty{8.3e13}{s^{-1}}$. The two factors differ by three times. Which group has made a mistake?

Compute the constant at 45 °C from each pair before you answer. The first gives $\qty{4.8e-4}{s^{-1}}$, and the second gives $\qty{4.8e-4}{s^{-1}}$. They agree. So they do not disagree about the reaction. They disagree about a place where nobody ever stood.

## The long lever {#sec:war-long-lever}

We take the five constants of Daniels and Johnston for $\ce{N2O5}$ in the gas, at 25, 35, 45, 55 and 65 °C [@daniels1921]. You know the line from P2, where the slope was enough. Now ask for $A$. In @eq:war-arrhenius, $\ln A$ is the height of the line where $1/T = 0$. That is not at 0 °C and not at 0 K. It is where $T$ is endless.

::: figure fig:war-long-lever {fig=p4-05-long-lever width=1}
The five points of 1921 and the way to $1/T = 0$. All that was measured lies in the small box at the right. The factor $A$ is read at the left edge. The light band shows how far the line may turn.
:::

The five points stand between $2.957 \times 10^{-3}$ and $3.354 \times 10^{-3}\ \mathrm{K}^{-1}$. Their middle is at $3.149 \times 10^{-3}$. So from the middle to the left edge it is eight times as far as from the first point to the last. Hold a ruler by a short piece at its end, and move your hand a little. The far end swings.

How much does it swing? The line turns about the middle of its points. If $E_\mathrm{a}$ grows by 1 kJ/mol, then $\ln A$ grows by
$$ \frac{1000}{\qty{8.314}{}} \times \qty{3.149e-3}{} = \qty{0.379}{}, $$
and $A$ grows by the factor $\mathrm{e}^{0.379} = 1.46$. One kilojoule in the slope is worth 46 percent in the factor. This is the whole secret of the two groups.

::: example ex:war-n2o5 (Slope, factor and their tie)
What do the five points of 1921 give, with equal weights for the five logarithms?

The formulas are those of F3 (@eq:fit-slope, @der:fit-slope-error, @eq:fit-constant-error), with $x = 1/T$ and $y = \ln k$. The scatter of the points about the line is $u = 0.039$, about 4 percent of a constant.

- Slope: $E_\mathrm{a} = 103.6 \pm 1.0$ kJ/mol. That is a good number, 1 percent.
- Factor: $\ln(A\,\mathrm{s}) = 31.5 \pm 0.4$. So $A$ is $\qty{4.8e13}{s^{-1}}$, but anything from 3.3 to 7.2 in place of 4.8 is as good.
- Tie: the errors of the two go together. The number that measures this, the correlation, is $-0.999$ between the slope of the line and its height at the edge. If the true barrier is one kilojoule higher, the true $\ln A$ is 0.38 higher, almost for certain.

Each ± here is one standard uncertainty from five points. With three free distances, a range that should catch the truth 95 times in a hundred is 3.2 times as wide (F3, @sec:fit-n-minus-two).
:::

::: figure fig:war-tied {fig=p4-05-tied-slope-and-factor width=0.85}
All pairs of slope and factor that fit the five points about equally well. They fill a thin leaf, and not the box that the two ± would draw. The two dots are the two groups of our opening.
:::

Look at the box in @fig:war-tied. If you print the two uncertainties and nothing else, you tell your reader that every pair inside the box is possible. Nearly all of them are not. The corner with 104.6 kJ/mol and $\ln A = 31.1$ gives constants that are 55 percent too small, in the middle of the points.

## Move the axis {#sec:war-move-the-axis}

There is a simple cure, and you met it in F3 (@sec:fit-move-to-the-middle). Put the vertical axis into the middle of the points. Let $T_\mathrm{m}$ be the temperature there, with $1/T_\mathrm{m}$ the mean of all $1/T$, and let $k_\mathrm{m}$ be the constant that the line has at this place.

::: derivation der:war-centred-line (The line without a lever) {lean="none: a straight line written from another point, and the rule for adding independent errors"}
1. Write @eq:war-arrhenius for $T$ and for $T_\mathrm{m}$, and subtract:
$$ \ln k = \ln k_\mathrm{m} - \frac{E_\mathrm{a}}{R}\left(\frac{1}{T} - \frac{1}{T_\mathrm{m}}\right). $$ {#eq:war-centred}
2. In a line of least squares the height at the mean and the slope have errors that do not know of each other. For the slope $B = -E_\mathrm{a}/R$ we have $u_B = u/\sqrt{S_{xx}}$, and for the height $u_\mathrm{m} = u/\sqrt{N}$ (@der:fit-constant-error).
3. So at any temperature the squares add, and
$$ u_{\ln k}^2 = u_\mathrm{m}^2 + \left(\frac{u_{E}}{R}\right)^2\left(\frac{1}{T} - \frac{1}{T_\mathrm{m}}\right)^2. $$ {#eq:war-band}
4. The factor is the same formula at $1/T = 0$. There the bracket is $1/T_\mathrm{m}$, the longest lever of all.
:::

For 1921 the middle is at $T_\mathrm{m} = 317.5$ K, which is 44.4 °C. There $\ln(k_\mathrm{m}\,\mathrm{s}) = -7.728 \pm 0.018$. Compare: the height at the edge was known to $\pm 0.4$, and the height in the middle is known to $\pm 0.018$. It is the same line with the same five points. Only the question is better.

::: figure fig:war-shift-the-axis {fig=p4-05-shift-the-axis width=1}
The same line, asked in two places. At the left the axis stands at $1/T = 0$, and the height there is uncertain by a factor of 1.48. At the right it stands in the middle of the points, and the height is uncertain by 2 percent.
:::

So if you want to tell somebody what you measured, give three numbers: the slope with its uncertainty, the constant in the middle with its uncertainty, and the temperature of the middle. These two uncertainties are independent, and @eq:war-band does the rest. If you print $A$ as well, as is the custom, give the tie, or print one or two digits more than the ± allows. That sounds like a sin against F3. Here is why it is not one. If you round 103.6 kJ/mol to 104 and leave $A$ at $\qty{4.8e13}{s^{-1}}$, the constant at 45 °C gets 15 percent too small. Each number for itself was rounded within its uncertainty. Together they left the leaf.

::: figure fig:war-lever {fig=p4-05-lever-in-your-hand width=1 interactive=lever-in-your-hand}
Tilt the line. As long as it stays within the points, the constants hardly change. Watch the number at the left edge.
:::

## Forecasts inside and outside {#sec:war-forecast}

What is a line good for? You read a constant at a temperature where nobody measured. @eq:war-band says how good this is.

::: figure fig:war-line-with-a-band {fig=p4-05-line-with-a-band width=0.85}
What the line knows. The height above the axis is the uncertainty of the line, in percent, against the temperature. The five points stand where the band is narrow. The curve is @eq:war-band with the numbers of 1921.
:::

::: example ex:war-forecast-zero (A forecast at the ice point)
What does the line of 25 to 65 °C say for 0 °C?

By @eq:war-centred, $1/273.15 - 1/317.52 = 5.116 \times 10^{-4}\ \mathrm{K}^{-1}$. Multiply by $E_\mathrm{a}/R = 12{,}459$ K and get 6.374. So $\ln k = -7.728 - 6.374 = -14.102$ and $k = \qty{7.5e-7}{s^{-1}}$.

*How sure?* By @eq:war-band, the slope brings $\frac{1039}{8.314} \times 5.116 \times 10^{-4} = 0.064$ and the middle brings 0.018. Together this is 0.066, or 7 percent. (A single new point has its own scatter too. With it you get the 8 percent of P2.)

*If you forget the tie.* Take $A$ and $E_\mathrm{a}$ as two independent numbers, and the uncertainty comes out as 0.61, a factor of 1.8. The same data, and nine times as much doubt, out of nothing.

*The answer of 1921.* The authors have one value at 0 °C, for solid $\ce{N2O5}$: $\qty{7.9e-7}{s^{-1}}$. It is 5 percent above the line, well inside the band.
:::

Does this show that the solid reacts like the gas? No. It says that five points in a gas cannot tell the two apart. A band is a fine tool, because it also tells you when you may *not* be surprised.

::: figure fig:war-forecast {fig=p4-05-forecast-inside-outside width=1}
Measured constants divided by the line, with its band. At 0 °C stands the value for the solid, the open ring. The right edge shows what the same band would say for 100 °C.
:::

Outside the points the band gets wider, and @eq:war-band says by how much. It cannot tell you about the second danger: the line itself may stop being a line. The band is computed as if the law held everywhere. At 0 °C we are 25 degrees outside, and one value agrees. At 150 °C the same formula says 10 percent. Would you bet on it? There, other ways of reacting may take over, and no point between 25 and 65 °C can warn you. An uncertainty from a fit is a promise with a condition: *if the law goes on*.

::: check chk:slope-and-factor-are-tied
1. Your points lie between 20 and 40 °C. At which temperature is your line most certain, about?
2. A paper gives $E_\mathrm{a} = 87.4 \pm 0.9$ kJ/mol and $A = 1.3 \times 10^{11}\ \mathrm{s}^{-1}$, with points around 300 K. By about which factor is $A$ uncertain?
3. Two papers differ by a factor of 10 in $A$ for the same reaction near 320 K. By how much may their slopes differ, if both have good constants?
4. How should the factor in @fig:war-check-digits be written?
:::

::: figure fig:war-check-digits {fig=p4-05-check-digits-of-a width=1}
For the check question 4. Four ways to print the same fit.
:::

So the slope is a number with an uncertainty. But it is a number *of what*? People say "the height of the hill". Let us see.
