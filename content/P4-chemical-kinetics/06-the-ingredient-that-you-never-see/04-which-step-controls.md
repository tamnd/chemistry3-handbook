---
title: Which step controls?
---

Two taps sit one behind the other in the same hose. Which one controls the water? If one is nearly closed and the other wide open, the answer is easy. If both are half open, turning either of them helps a little. And if there is a side pipe between them, with a pump that sends water back to the tank, as in @fig:nev-which-step-controls, you have to try it out.

::: figure fig:nev-which-step-controls {fig=p4-06-which-step-controls width=1}
Two taps in a row. Between them a small pump lifts some of the water back into the tank. Water that has passed the first tap can still go home. A drawing.
:::

Trying it out is the whole trick of this section. Do not ask which step is slow. Make a step a little faster, and look at what the whole does.

## One percent faster {#sec:nev-one-percent}

Make a step one percent faster *in both directions*. Why in both? A step has one pass, and to make it easier is to lower the pass. That helps those who come and those who go. The two ends stay where they are, and so does the equilibrium constant. It is what a catalyst for this one step would do.

If the whole reaction then goes 0.6 percent faster, the step has 60 percent of the control.

::: definition def:nev-rate-control (Degree of rate control) {lean="none: a definition, with nothing to prove"}
The **degree of rate control** of step $i$ is the relative change of the whole rate, divided by the small relative change of the constants of this step that caused it. All equilibrium constants and all other steps stay as they are:
$$ X_i = \left(\frac{\partial \ln r}{\partial \ln k_i}\right)_{K}. $$ {#eq:nev-control}
:::

This measure was proposed by Charles Campbell, and we take it from two later papers [@meskine2009; @mao2019]. For the mechanism with a way back you can compute it by hand.

::: derivation der:nev-control (The control of two steps) {lean="none: the derivative of a logarithm, taken two times"}
*Step 2.* In $k = k_1k_2/(k_{-1} + k_2)$ multiply $k_2$ by $1 + \varepsilon$ with a small $\varepsilon$. The upper line grows by the part $\varepsilon$. Below the line only $k_2$ grows, so the sum grows by the part $\varepsilon\,k_2/(k_{-1} + k_2)$. What remains is
$$ X_2 = 1 - \frac{k_2}{k_{-1} + k_2} = \frac{k_{-1}}{k_{-1} + k_2}. $$
*Step 1.* Now $k_1$ and $k_{-1}$ grow together. The upper line grows by $\varepsilon$, and the sum below by $\varepsilon\,k_{-1}/(k_{-1} + k_2)$. So
$$ X_1 = \frac{k_2}{k_{-1} + k_2}. $$ {#eq:nev-two-controls}
The two add up to 1.
:::

Read @eq:nev-two-controls with the picture of the doors. $X_1$ is the share of the B that go on, and $X_2$ is the share of those that turn back. *The control sits with the step after the one that comes to rest.* If most B go home, step 1 is in balance, and it helps nobody to make it faster.

::: example ex:nev-control (The control in three mechanisms)
Take the three mechanisms of @ex:nev-when-fair, with $k_1 = 1$ and $k_2 = 10$ per second.

| $k_{-1}$, 1/s | $X_1$ | $X_2$ | Which step? |
| --- | --- | --- | --- |
| 1000 | 0.010 | 0.990 | the second |
| 0.01 | 0.999 | 0.001 | the first |
| 10 | 0.50 | 0.50 | both |

*Test it without a formula.* For the first row the whole constant is $0.0099010$ per second. With $k_2 = 10.1$ it is $10.1/1010.1 = 0.0099990$, and this is 0.99 percent more. With $k_1 = 1.01$ and $k_{-1} = 1010$ it is $10.1/1020 = 0.0099020$, only 0.01 percent more.
:::

::: figure fig:nev-control-in-numbers {fig=p4-06-control-in-numbers width=0.9}
The control of the two steps in the three mechanisms of @ex:nev-control. Each pair of bars adds up to 1. Computed.
:::

::: figure fig:nev-one-percent-faster {fig=p4-06-one-percent-faster width=1 interactive=one-percent-faster}
Choose a mechanism, make one step a little faster and read how much the whole gains.
:::

Now look at the constants of the first row again: 1, 1000 and 10. The *smallest* constant is that of the first step, and the first step has one percent of the control. A list of constants does not show you the control. You could think that this is a trick with units, but here all three have the same unit. When a second step needs a partner, its constant is in L/(mol s), and then you cannot even compare it with the first one.

## The highest pass {#sec:nev-highest-pass}

Is there a way to see the control without any algebra? In a profile there is, for a chain of steps like this. Which pass counts: the one with the largest climb in front of it, or the highest one?

::: figure fig:nev-highest-point {fig=p4-06-highest-point-not-largest-climb width=1}
The first pass has a climb of 80, the second one only a climb of 30. But the second is 90 above the start, and the first 80. In kJ/mol, invented.
:::

In @fig:nev-highest-point the first climb is the larger one, by far. Now follow a molecule in the valley. Back to A it is 20, and on to C it is 30. If the two steps differ only in these heights, then at 25 °C the way back is $\mathrm{e}^{10/2.479} = 56$ times as fast as the way on. So $X_2 = 56/57 = 0.98$. *The highest pass has the control*, and the depth of the valley does not come into it. This is so as long as the valley is not lower than the start, because then B would not be rare.

The rule is a help and no law. The frequency factors differ too (Chapter 5), and a step with a partner changes its speed with the concentration of the partner. But it is right more often than "the largest climb", and more often than "the smallest constant".

## What does the slope of the whole mean? {#sec:nev-weighted}

A measured rate constant gives a straight line in the plot of Arrhenius, and a height comes out. Whose height is it? In the last section it was the second pass, for a pre-equilibrium. For the whole formula there is a fine answer: it is an average of the two passes, and the weights are the controls.
$$ E_\mathrm{a} = X_1 E_1 + X_2\,(E_1 - E_{-1} + E_2). $$ {#eq:nev-weighted}
You find it when you take the logarithm of $k = k_1k_2/(k_{-1} + k_2)$ and follow each term with the temperature. For many reactions with more steps, Mao and Campbell showed that the same kind of average holds [@mao2019].

In our profile the passes are 80 and 90 above A. So $E_\mathrm{a} = 0.017 \times 80 + 0.983 \times 90 = 89.8$ kJ/mol.

The weights change with the temperature. If the two passes have different frequency factors, one step can control in the cold and the other in the warm, and then the plot of Arrhenius bends. So a bend is a sign that there is more than one step, and sometimes it is the first sign.

And the gas of 1921? For $\ce{N2O5}$ the opening has a control of 1/1300, and the third step has none at all. Nearly all control is with the rare step in the middle, $\ce{NO2 + NO3}$, that nobody saw. Whoever wants to slow down this decay must know a step that happens once for 2600 openings.

::: check chk:which-step-controls
1. $k_1 = 2$, $k_{-1} = 6$ and $k_2 = 2$ per second. How large are the two controls? Which constant is the smallest?
2. Why must $k_1$ and $k_{-1}$ change together when you ask for the control of step 1?
3. In the decay of $\ce{N2O5}$ the step $\ce{NO + NO3 -> 2NO2}$ has the control zero. Could the reaction do without it?
4. Which pass has the control in each of the three profiles of @fig:nev-check-control?
:::

::: figure fig:nev-check-control {fig=p4-06-check-control width=1}
For the check question 4. Three profiles from A over a hidden B to C, in kJ/mol, invented. Say that the frequency factors are equal.
:::

All this rests on a substance that you have not seen. The law fits, the algebra is clean, and still the hidden B could be an invention. How would you go and look for it?
