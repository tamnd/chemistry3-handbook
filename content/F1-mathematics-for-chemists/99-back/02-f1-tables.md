---
title: Tables
---

All the rules of the volume, in one place. Each table names the section where the rule is explained. A rule without its reason is quickly forgotten, so go back when one looks strange. The letters $a$, $b$, $n$ and $x$ in the first four tables stand for pure numbers, or for quantities whose units fit.

## The rules of logarithms

For $a > 0$ and $b > 0$. All of them hold in the same way for $\log_{10}$.

| Rule | In words | Where |
| -------------------------- | ------------------------------------- | -------- |
| $\ln(ab) = \ln a + \ln b$ | a product becomes a sum | @eq:lgs-product |
| $\ln(a/b) = \ln a - \ln b$ | a quotient becomes a difference | @eq:lgs-quotient |
| $\ln a^n = n\ln a$ | a power comes down as a factor | @eq:lgs-power |
| $\ln 1 = 0$, $\ln\mathrm{e} = 1$ | two values to test a rule with | @sec:the-number-e |
| $\ln x = 2.302585\,\log_{10} x$ | from one logarithm to the other | @eq:lgs-change |
| $\mathrm{e}^{\ln x} = x$ and $\ln\mathrm{e}^{x} = x$ | each undoes the other | @sec:the-number-e |

There is no rule for $\ln(a + b)$. If you catch yourself writing one, stop: $\ln(1 + 1)$ is 0.693, and $\ln 1 + \ln 1$ is zero.

## Slopes, and the chemistry in them

| Quantity | Its slope | You use it for |
| ---------------- | -------------------- | ------------------------------------------ |
| $x^n$ | $n\,x^{n-1}$ | the surface of a grain, the pressure of a gas @eq:slo-power |
| $1/x$ | $-1/x^2$ | a gas in a syringe @eq:slo-gas |
| $\mathrm{e}^{x}$ | $\mathrm{e}^{x}$ | growth in which the speed is the amount @eq:slo-exp |
| $\mathrm{e}^{-kt}$ | $-k\,\mathrm{e}^{-kt}$ | a decay, a first-order reaction @eq:slo-decay-rate |
| $\ln x$ | $1/x$ | the relative change @eq:slo-ln |
| $\ln c$ | $(1/c)\,\mathrm{d}c/\mathrm{d}t$ | the share that reacts in each second @eq:slo-relative |
| $\ln k$, against $T$ | $E_\mathrm{a}/(R\,T^2)$ | how much faster in warm water @eq:slo-arrhenius |

And three ways to join them:

| Joined | The slope | Where |
| ------------------ | ------------------------------------------ | -------- |
| a sum $f + g$ | the slopes add | @eq:slo-sum |
| a product $f\,g$ | the slope of $f$ times $g$, plus $f$ times the slope of $g$ | @eq:slo-product |
| $y$ of $u$ of $x$ | $(\mathrm{d}y/\mathrm{d}u) \times (\mathrm{d}u/\mathrm{d}x)$ | @eq:slo-chain |

## Slopes when something is held

A quantity with two inputs has two slopes, and the small letter says which input stays (@def:var-partial).

| Rule | In words | Where |
| ------------------------------------------ | ------------------------------------- | -------- |
| $\mathrm{d}f = (\partial f/\partial x)_y\,\mathrm{d}x + (\partial f/\partial y)_x\,\mathrm{d}y$ | small changes add | @eq:var-total |
| $(\partial p/\partial T)_V = \alpha_V/\kappa_T$ | a closed bottle, from two tables about open ones | @eq:var-bottle |
| the slope of $a$ with $y$ is the slope of $b$ with $x$ | then $a\,\mathrm{d}x + b\,\mathrm{d}y$ belongs to a state function | @eq:var-exact-test |
| $C_p - C_V = nR$ | the work of an ideal gas, for one kelvin | @eq:var-cp-cv |
| both slopes are zero | the lowest point, the highest one, or a pass | @eq:var-flat-point |
| $ac > b^2$, with $a > 0$ | a flat point is the bottom of a bowl | @thm:var-bowl-or-pass |

## Areas, and the chemistry in them

| Area | Its value | You use it for |
| -------------------- | -------------------- | -------------------------------------- |
| $\int_a^b f\,\mathrm{d}x$ | $F(b) - F(a)$, if $F$ has the slope $f$ | everything below @eq:are-ends |
| $\int_a^b x^n\,\mathrm{d}x$, not for $n = -1$ | $(b^{n+1} - a^{n+1})/(n + 1)$ | heat from a heat capacity @eq:are-power |
| $\int_a^b (1/x)\,\mathrm{d}x$ | $\ln(b/a)$ | the work of a gas, first order @eq:are-log |
| $\int_a^b \mathrm{e}^{kx}\,\mathrm{d}x$ | $(\mathrm{e}^{kb} - \mathrm{e}^{ka})/k$ | the charge from a fading current @eq:are-exp |
| $\int_0^\infty \mathrm{e}^{-kt}\,\mathrm{d}t$ | $1/k$ | the mean life @eq:are-endless |
| the area of a bell with the height $h$ and the width $\sigma$ | $2.507\,h\,\sigma$ | a peak in a chromatogram @eq:are-gauss |
| the same, with the width $w$ at half height | $1.064\,h\,w$ | a peak and a ruler @eq:are-half-width |

From a table of readings, take the rule of trapezoids @eq:are-trapezoid. Halve the step and take it again. The difference of the two results tells you the error @eq:are-better.

## The first terms of six functions

Near $x = 0$. Take the tangent, or the tangent and the square. The next term tells you how wrong you are, if $x$ is small beside 1 (@sec:one-more-term).

| Function | Tangent | With the square | The next term | You use it for |
| ----------- | ----------- | ------------- | ----------- | ------------------- |
| $\mathrm{e}^x$ | $1 + x$ | $1 + x + x^2/2$ | $+x^3/6$ | a decay just after the start |
| $\ln(1 + x)$ | $x$ | $x - x^2/2$ | $+x^3/3$ | a small change in percent |
| $\sqrt{1 + x}$ | $1 + x/2$ | $1 + x/2 - x^2/8$ | $+x^3/16$ | the pH of a weak acid |
| $1/(1 + x)$ | $1 - x$ | $1 - x + x^2$ | $-x^3$ | a dilution |
| $\sin x$ | $x$ | $x$ | $-x^3/6$ | small angles, in radians |
| $\cos x$ | $1$ | $1 - x^2/2$ | $+x^4/24$ | a bond that turns a little |

## The rate equations and their curves

One substance with the concentration $c$, and $c_0$ at the start (@sec:other-single-equations):

| What happens | Rule for the slope | Curve | Halfway after |
| -------------- | ------------------ | ------------------------ | ---------------- |
| first order | $-k\,c$ | $c_0\,\mathrm{e}^{-kt}$ | $\ln 2/k$, each time |
| second order | $-k_\mathrm{II}\,c^2$ | $c_0/(1 + k_\mathrm{II}c_0t)$ | $1/(k_\mathrm{II}c_0)$, then twice as long |
| A to B and back, for $[\mathrm{B}]$ | $k_\mathrm{f}[\mathrm{A}] - k_\mathrm{r}[\mathrm{B}]$ | rests at $k_\mathrm{f}\,c_0/(k_\mathrm{f} + k_\mathrm{r})$ @eq:req-approach | $\ln 2/(k_\mathrm{f} + k_\mathrm{r})$ |
| a tank with a flow, time $\tau$ in the tank | $c_\mathrm{in}/\tau - (1/\tau + k)\,c$ | rests at $c_\mathrm{in}/(1 + k\tau)$ @eq:req-approach | $\ln 2/(1/\tau + k)$ |

Two steps in a row, $\ce{A -> B -> C}$, with only A at the start (@sec:two-steps-in-a-row):

| What you ask | The answer | Where |
| ------------------------ | ---------------------------------------- | -------- |
| B at the time $t$ | $[\mathrm{A}]_0\,k_1\,(\mathrm{e}^{-k_1t} - \mathrm{e}^{-k_2t})/(k_2 - k_1)$ | @eq:req-chain |
| the same, when $k_1 = k_2 = k$ | $[\mathrm{A}]_0\,kt\,\mathrm{e}^{-kt}$ | @eq:req-equal |
| the time of the most B | $\ln(k_2/k_1)/(k_2 - k_1)$ | @eq:req-tmax |

For any other rate equation, let a computer walk in small steps, with the rules of the next table.

## Numbers by steps

| You look for | The rule | What it costs you | Where |
| ------------------ | ------------------------------------ | -------------------------------- | -------- |
| a zero of $F$ | test the middle, keep the half with the zero | ten halvings give three more digits, and it never fails | @sec:num-halving |
| the same, faster | $x_{n+1} = x_n - F(x_n)/F'(x_n)$ | near the zero the digits double; from a bad start it can go anywhere | @eq:num-newton |
| a curve from its slope | new $y$ = old $y$ + $\Delta t$ times the slope | half the step, half the error | @eq:num-euler |
| the same, better | the mean of the slopes at both ends | half the step, a quarter of the error | @sec:num-heun |
| the same, with a fast part in it | the slope at the *end* of the step | an equation to solve in each step | @eq:num-backward |

A forward step for a decay needs $k\,\Delta t < 2$ @eq:num-stable. Otherwise the walk explodes.

## Can you trust this number?

@fig:f1-number-test is a card for the end of each problem. It asks five questions, and none takes longer than a minute. Copy it and keep it beside your calculator.

::: figure fig:f1-number-test {fig=f1-00-number-test width=1}
Five tests for a number that you have calculated a moment ago. A number that fails one of them is wrong. A number that passes all five can still be wrong, but you have to work hard for it.
:::

Suppose that a friend dissolves 0.50 mol of salt in 250 mL of water, and tells you a concentration of 125 mol/L. Or that somebody calculates how much A is left. Here is what the card says:

| Test | A mistake that it catches | Learn it in |
| -------- | -------------------------------------------------- | -------- |
| Unit | $0.50 \times 250$ gives mol times mL and not mol/L | Chapter 1 |
| Size | 125 mol/L: one litre of pure water has only 55 mol of molecules | Chapter 2 |
| Ends | $c = c_0\,\mathrm{e}^{kt}$ grows without an end, and A cannot | Chapters 5 and 7 |
| Back | you took $k = 1/t_{1/2}$; after one half-life 37 percent is left, and it should be 50 | Chapters 7 and 12 |
| Twice | a slope from two points and a slope from all points are far apart | Chapters 4 and 13 |

Then ask one more thing: *how sure is it?* A result is no better than its worst reading. Write no more digits than you could defend, and Chapters 4 and 11 say how to count them.
