---
title: Summary
---

You need no quick hand. You need something that starts all molecules together, and something that tells the time. @fig:jum-summary has the four ways side by side.

::: figure fig:jum-summary {fig=p4-13-summary-fast width=1}
Four ways to be fast. For each: what starts the reaction, what is the clock, and which times it reaches. The ranges are rounded.
:::

- *Mixing draws a border.* With a mixing time $t_\mathrm{mix}$ you reach constants of the second order up to about $1/([\mathrm{A}]_0t_\mathrm{mix})$. A thinner mixture helps until the signal is gone (@ex:jum-mixing-forbids).
- *A stream is a clock.* Each place in the tube has its own age, $t = d/v$. In a stopped flow the mixture is caught in a cell, and a detector follows it (@def:jum-stopped-flow).
- *The dead time* hides the beginning. For one reaction of the first order it does not hide the constant. A second, faster reaction can hide in it (@def:jum-dead-time).
- *A small push* on a mixture at rest needs no mixing. Near rest each reaction comes home as an exponential, whatever its order is (@law:jum-small-push).
- *One time, two constants.* For A + B ⇌ C the line of $1/\tau$ against $[\mathrm{A}] + [\mathrm{B}]$ has the slope $k_1$ and the start $k_{-1}$ (@law:jum-relaxation).
- *Water.* The ions need 36 µs. This gives $1.4 \times 10^{11}$ L/(mol s), and one water molecule splits about once in 11 hours (@ex:jum-water).
- *Two flashes.* The first makes much of a hidden substance at once, the second looks (@def:jum-flash-photolysis). The band that is missing at the start and at the end belongs to it.
- *A way of light.* 0.3 mm is 1 ps, and the mirror moves by half of it (@ex:jum-light-way). A bond opens in some hundred femtoseconds.
- *The labs.* Five curves on paper give both constants and a test with the equilibrium constant (@lab:jum-water). Carbonated water shows a class a reaction with protons that is slow (@sec:late-colour).

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $t = d/v$ | @ex:jum-flow | the stream is mixed and as fast in the middle as at the wall |
| $[\mathrm{A}]_\mathrm{first}/[\mathrm{A}]_0 = e^{-kt_\mathrm{d}}$ | @eq:jum-left-after-dead | first order, one reaction |
| $x = x_0e^{-t/\tau}$ | @eq:jum-small-push | one reaction, and a push that is small against the amounts at rest |
| $1/\tau = k_1([\mathrm{A}] + [\mathrm{B}]) + k_{-1}$ | @eq:jum-relaxation | $\ce{A + B <=> C}$, a small push, concentrations at the new rest |
| $1/\tau = k_1 + k_{-1}$ | @der:req-return | $\ce{A <=> B}$, any size of the push |
| $d_\mathrm{mirror} = ct/2$ | @ex:jum-light-way | light goes to the mirror and back on nearly the same line |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $t_\mathrm{mix}$, $t_\mathrm{d}$ | time that mixing takes, and dead time, s | @sec:a-length-is-a-time |
| $d$, $v$ | length from the mixer, m, and speed of the stream, m/s | @sec:a-length-is-a-time |
| $x$, $x_0$ | distance from the new rest, and its value just after the push, mol/L | @sec:a-small-push |
| $\tau$ | relaxation time, s | @sec:a-small-push |
| $K_\mathrm{d}$ | constant of falling apart, $k_{-1}/k_1$, mol/L | @sec:jum-how-small |
| $c$ | speed of light, $3.0 \times 10^{8}$ m/s | @sec:a-way-of-light |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. A stream with 10 m/s. How old is the mixture after 3 cm? (@sec:a-length-is-a-time)
2. What does a dead time hide, and what not? (@sec:a-length-is-a-time)
3. Why does the order of the reaction not matter near rest? (@sec:a-small-push)
4. Where on the line of $1/\tau$ do you find the way back? (@sec:a-small-push)
5. Which three things must a mixture have for a temperature jump? (@sec:the-jump)
6. A delay of 3 ps: how far does the mirror move? (@sec:a-way-of-light)
