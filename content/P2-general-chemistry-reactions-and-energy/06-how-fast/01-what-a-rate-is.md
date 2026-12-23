---
title: What a rate is
---

The clock shows you one moment and hides everything before it. So we start with a reaction that shows its whole course. In 1921 Farrington Daniels and Elmer Johnston filled a glass vessel with a gas, dinitrogen pentoxide, $\ce{N2O5}$, and kept it at \qty{55}{°C} in a water bath [@daniels1921]. The gas falls apart into nitrogen dioxide and oxygen.

::: reaction rxn:fas-n2o5 (Dinitrogen pentoxide falls apart)
$$
\ce{2N2O5(g) -> 4NO2(g) + O2(g)}
$$
:::

Two molecules of gas become five, so the pressure in the closed vessel rises. A gauge follows it. The authors plotted their readings, drew a curve through them, and took the pressures of their table from the curve. From each pressure they computed how much $\ce{N2O5}$ was left (@sec:fas-gauge shows why this takes some care). They gave it as a pressure, the pressure that this gas has when it fills the vessel with nothing else in it. Here are six of the 16 points of their run 26. The unit is the millimetre of mercury: \qty{1}{mmHg} is 133.322 Pa.

| Time, min | 3 | 6 | 9 | 12 | 22 | 30 |
| --- | --- | --- | --- | --- | --- | --- |
| $\ce{N2O5}$ left, mmHg | 258.4 | 196.1 | 148.5 | 113.5 | 45.6 | 22.3 |

You see a number that falls. @fig:fas-shrinking-boxes shows what the molecules do meanwhile. Each drawn molecule stands for a great many. Whole molecules vanish, and the atoms of two of them come back as four molecules of $\ce{NO2}$ and one of $\ce{O2}$.

::: figure fig:fas-shrinking-boxes {fig=p2-06-shrinking-boxes width=1}
One half of the $\ce{N2O5}$ is left after 7.75 minutes, and one half of that half after 7.75 minutes more (run 26, read between the points of the table). The boxes keep the atoms: 32 N and 80 O in each. A drawing, not to scale.
:::

Do not make this gas. It is a strong oxidizer, and the brown $\ce{NO2}$ that comes out of it damages the lungs. Here all the work was done a century ago.

## The rate over an interval {#sec:fas-average-rate}

How fast does the gas fall apart? Take two points and compare. From 3 to 9 minutes the pressure of $\ce{N2O5}$ falls by $258.4 - 148.5 = 109.9$ mmHg. That is \qty{18.3}{mmHg} in each minute, on the average. From 22 to 30 minutes it falls by 23.3 mmHg, which is only \qty{2.9}{mmHg} in each minute.

A change divided by the time that it took is an [average rate]{.idx}. In @fig:fas-two-averages it is the slope of the straight line through two points of the curve. The first line is steep and the second is nearly flat. So "the rate" of this reaction is not one number. The reaction gets slower while it runs.

::: figure fig:fas-two-averages {fig=p2-06-two-averages width=0.8}
The average rate falls. Run 26 of [@daniels1921] at 55 °C: 18.3 mmHg per minute from 3 to 9 min, 2.9 from 22 to 30 min. The curve is the fit of the 16 points.
:::

Chemists count in moles, so they want a rate in moles for each litre and each second. A gas at a pressure $p$ has the concentration $c = p/RT$, from the gas law of volume P1, Chapter 13.

::: example ex:fas-two-averages (A rate in mol/(L s))
What is the first average rate in mol/(L s)?

The pressure falls by $\Delta p = \qty{109.9}{mmHg}$ in $\Delta t = \qty{6}{min}$, at $T = \qty{328.15}{K}$. The concentration changes by $\Delta c = \Delta p / (R T)$, so
$$ \frac{\Delta p}{R\,T\,\Delta t} = \frac{\Delta p}{\const[4]{R} \times T \times \Delta t} = \qty{1.49e-5}{mol/(L s)}. $$
In one second, 15 millionths of a mole of $\ce{N2O5}$ vanish from each litre.

Is that slow? The authors computed a start of 331.3 mmHg, which is $\qty{331.3}{mmHg} / (\const[4]{R} \times T) = \qty{0.01619}{mol/L}$. At this rate all of it would be gone after $\qty{0.01619}{mol/L} / \qty{1.49e-5}{mol/(L s)} = \qty{1090}{s}$, about 18 minutes. The table says that some is still there after 30 minutes. That fits: the rate falls on the way.
:::

## The rate at one moment {#sec:fas-rate-at-a-moment}

How fast is the reaction at 9 minutes, and not over some interval around it? Make the interval shorter. The points are a minute or more apart, so use the curve that fits all 16 of them.

| Interval | Its length, min | Slope, mmHg/min |
| --- | --- | --- |
| 3 to 15 min | 12 | $-14.1$ |
| 6 to 12 min | 6 | $-13.6$ |
| 8.5 to 9.5 min | 1 | $-13.4$ |

The slopes settle down. The straight line through the two points turns into the [tangent]{.idx}, the line that touches the curve at 9 minutes and has its direction there. Its slope is the derivative $\mathrm{d}p/\mathrm{d}t$ of math3:N1, Chapter 7: $-13.4$ mmHg/min at this moment. In @fig:fas-tangent-on-curve you see the line turn.

::: figure fig:fas-tangent-on-curve {fig=p2-06-tangent-on-curve width=1 interactive=tangent-on-curve}
The slope at one time. The line through two points 12 min apart falls by 14.1 mmHg per minute, the curve at 9 min by 13.4. The closer the two points, the nearer the two slopes. The dots are the points of run 26 [@daniels1921], the curve is the fit to them.
:::

The minus sign says that $\ce{N2O5}$ goes away. It says nothing about the reaction running backward.

## One reaction, one rate {#sec:fas-one-rate}

There is a problem. Ask the same question about $\ce{NO2}$ and you get another number. Each time two $\ce{N2O5}$ vanish, four $\ce{NO2}$ appear. So $\ce{NO2}$ rises twice as fast as $\ce{N2O5}$ falls, and $\ce{O2}$ rises half as fast. One reaction has three slopes. Which one is the rate?

The equation settles it. Give each substance J its [stoichiometric number]{.idx} $\nu_\mathrm{J}$, as in Chapter 1. This is its coefficient, with a minus sign if J is used up. In @rxn:fas-n2o5 the numbers are $-2$ for $\ce{N2O5}$, $+4$ for $\ce{NO2}$ and $+1$ for $\ce{O2}$. Divide each slope by its number, and the three agree, as in @fig:fas-one-rate-three-slopes. We write $[\mathrm{J}]$ for the concentration of J.

::: figure fig:fas-one-rate-three-slopes {fig=p2-06-one-rate-three-slopes width=1}
Three slopes, one rate. Calculated for 10 mmol/L of $\ce{N2O5}$ at the start, with the speed of run 26. (a) At 5 min the three slopes differ. (b) Divide each by its stoichiometric number, and they are the same.
:::

::: definition def:fas-rate (Rate of a reaction) {lean="none: a definition, with nothing to prove"}
A reaction runs in a constant volume. For each substance J in its equation, the **rate of reaction** is
$$ r = \frac{1}{\nu_\mathrm{J}}\,\frac{\mathrm{d}[\mathrm{J}]}{\mathrm{d}t}. $$ {#eq:fas-rate}
Its unit is \unit{mol/(L s)}.
:::

Why must all substances give the same $r$? Count how often the reaction has happened.

::: derivation der:fas-rate-from-equation (One rate for all substances) {lean="none: one step, the derivative of a sum with one term that changes"}
Let $\xi$ be the [extent of reaction]{.idx} of @def:eqp-extent: the amount, in moles, by which the reaction as written has gone forward. When it goes forward by $\xi$, the amount of J changes by $\nu_\mathrm{J}\,\xi$. Let $[\mathrm{J}]_0$ be the concentration of J at the start and $V$ the volume. Then
$$ [\mathrm{J}] = [\mathrm{J}]_0 + \frac{\nu_\mathrm{J}\,\xi}{V}. $$
The volume is constant, so only $\xi$ depends on the time. Take the derivative and divide by $\nu_\mathrm{J}$:
$$ \frac{1}{\nu_\mathrm{J}}\,\frac{\mathrm{d}[\mathrm{J}]}{\mathrm{d}t} = \frac{1}{V}\,\frac{\mathrm{d}\xi}{\mathrm{d}t}. $$
The right side has no J in it. So each substance gives the same number, and it is positive while the reaction goes forward.
:::

The derivation uses two things, and each can fail.

- **The volume is constant.** In a balloon or a piston it is not. Then a concentration also changes because the gas spreads out, and @eq:fas-rate no longer counts only the reaction.
- **One equation describes everything.** When a substance in between piles up, $\ce{N2O5}$ can vanish before $\ce{O2}$ appears. For a while no single $r$ exists. In the clock two reactions run side by side, and each of them has its own rate.

::: pitfall pit:fas-half-an-equation (A rate belongs to an equation)
You may also write $\ce{N2O5 -> 2NO2 + 1/2 O2}$. The gas in the vessel does the same as before. But now the number of $\ce{N2O5}$ is $-1$, so the rate is twice as large. Always give the equation beside the rate, and look for it when you take a rate from a table. Daniels and Johnston count each molecule of $\ce{N2O5}$, as in the second equation. From here on, we do so too.
:::

A last word on the arrow. Products can meet and turn back, as in Chapter 5 of this volume. Then the slope shows the forward reaction minus the backward one. In this chapter we look at reactions, or at moments of them, where the way back is too slow to matter.

::: check chk:what-a-rate-is
1. A closed vessel holds 10 mmol/L of $\ce{N2O5}$. While it falls apart, one curve climbs toward 20 mmol/L and one toward 5 mmol/L. Which one is $\ce{O2}$?
2. The concentration of $\ce{N2O5}$ falls all the time. Why is the rate of the reaction still a positive number?
3. At some moment $\ce{NO2}$ rises by 1.2 mmol/L in a minute. How fast does $\ce{O2}$ rise and how fast does $\ce{N2O5}$ fall? What is $r$ for @rxn:fas-n2o5?
4. A table gives a rate of a gas reaction in mmHg/min. By what do you divide to get mol/(L min)?
:::

In the clock no gauge shows you a curve. You have a glass and a stopwatch. What does the stopwatch measure?
