---
title: A Spring That Gets Tired
---

A rubber band that is pulled too far breaks. A parabola never breaks. It goes up and up, and with it the energy of the pull. So the parabola is a good picture near the bottom of the valley and a bad one farther out. In this section two lines of a spectrum show how bad.

## Shorter steps {#sec:shk-shorter-steps}

You made a forecast at the start of the chapter. Here is the answer. The lines of hydrogen chloride for one, two, three and four steps from the lowest state stand at 2885.98, 5667.98, 8346.78 and 10,922.83 cm⁻¹ [@exomolhcl]. The second is *lower* than two times the first, by 104 cm⁻¹.

Take the differences, and you have the single steps of the ladder: 2886, 2782, 2679 and 2576 cm⁻¹. Each one is shorter than the one before, and always by nearly the same amount, 103 to 104 (@fig:shk-steps-shrink).

::: figure fig:shk-steps-shrink {fig=p5-04-steps-that-shrink width=1}
The five lowest rungs of hydrogen chloride, and beside them the ladder of a perfect spring with the same first step. The steps are the differences of four lines.
:::

Q1 told the reason (@sec:vib-steps-shrink). A bond that is pulled far pulls back less than a perfect spring. So the valley opens wider at the top, and a wider room has smaller steps.

::: law law:shk-two-constants (Two constants for all lines from the lowest state) {evidence=lab:shk-four-lines-one-valley lean="none: a fit to measured lines, and no law of nature"}
The rungs of a real bond of two atoms are close to $\tilde G(v) = \tilde\omega_\mathrm e(v + \tfrac12) - \tilde\omega_\mathrm ex_\mathrm e(v + \tfrac12)^2$ near the bottom of the valley (@eq:vib-anharmonic). So the line for $n$ steps from the lowest state stands at
$$ \tilde\nu_n = \tilde G(n) - \tilde G(0) = n\,\tilde\omega_\mathrm e - n(n+1)\,\tilde\omega_\mathrm ex_\mathrm e. $$ {#eq:shk-line-n}
:::

Divide by $n$, and something neat happens:
$$ \frac{\tilde\nu_n}{n} = \tilde\omega_\mathrm e - (n+1)\,\tilde\omega_\mathrm ex_\mathrm e. $$ {#eq:shk-per-step}
This is a straight line in $n + 1$. All lines of one bond lie on it, and you can lay a ruler through them. @lab:shk-four-lines-one-valley does this.

::: derivation der:shk-two-lines-give-the-valley (Two lines give both constants) {lean="none: two lines of school algebra"}
Write @eq:shk-line-n for $n = 1$ and for $n = 2$:
$$ \tilde\nu_1 = \tilde\omega_\mathrm e - 2\,\tilde\omega_\mathrm ex_\mathrm e, \qquad \tilde\nu_2 = 2\,\tilde\omega_\mathrm e - 6\,\tilde\omega_\mathrm ex_\mathrm e. $$
Take twice the first and subtract the second. The first constant falls out, and $2\,\tilde\omega_\mathrm ex_\mathrm e$ is left. So
$$ \tilde\omega_\mathrm ex_\mathrm e = \tilde\nu_1 - \tfrac12\tilde\nu_2, \qquad \tilde\omega_\mathrm e = \tilde\nu_1 + 2\,\tilde\omega_\mathrm ex_\mathrm e = 3\tilde\nu_1 - \tilde\nu_2. $$ {#eq:shk-two-lines}
:::

::: example ex:shk-two-lines (From two lines to four)
*The constants.* For $\ce{HCl}$ @eq:shk-two-lines gives $\tilde\omega_\mathrm ex_\mathrm e = 2885.98 - 2833.99 = 51.99$ and $\tilde\omega_\mathrm e = 2989.96$ cm⁻¹.

*A forecast.* The line for three steps should stand at $3 \cdot 2989.96 - 12 \cdot 51.99 = 8346.0$. The line for four steps should stand at $4 \cdot 2989.96 - 20 \cdot 51.99 = 10{,}920.0$ cm⁻¹.

*The finding.* They stand at 8346.8 and 10,922.8. The forecast is wrong by one part in ten thousand for three steps and by three parts in ten thousand for four.

*Look back.* A formula with two constants meets four lines. This could have failed, and it did not. It fails farther up, as you will see.
:::

::: figure fig:shk-forecast {fig=p5-04-forecast-and-finding width=1}
Two lines are taken, and the next two are foretold. For hydrogen chloride and for carbon monoxide, in cm⁻¹. The places are from the lists of ExoMol.
:::

With the constant $\tilde\omega_\mathrm e$ in place of the first line the spring gets stiffer: $\ce{HCl}$ has 516 N/m at the bottom of the valley. Do the same for $\ce{DCl}$, and you get 516 again. The riddle of @sec:shk-one-line-is-silent is solved. There is one spring, and the line of the light atom had felt the tired part of it.

## A valley with a formula {#sec:shk-morse}

Two constants cannot describe each detail of a valley. But they are enough for a curve with the right shape. In 1929 Philip Morse wrote one down whose rungs follow the formula with two constants exactly [@wikipediamorse2026].

::: definition def:shk-morse (Morse curve) {lean="none: a definition"}
The **Morse curve** is the valley
$$ V(R) = D_\mathrm e\left(1 - \mathrm e^{-a(R - R_\mathrm e)}\right)^2. $$ {#eq:shk-morse}
$R_\mathrm e$ is the length at the lowest point, $D_\mathrm e$ is the depth, and $a$ says how narrow the valley is.
:::

Try it out. At $R = R_\mathrm e$ the bracket is zero, and so is the energy. For a large $R$ the exponential is gone, and the energy is $D_\mathrm e$, a flat plain. For a small $R$ the exponential grows without a limit, a steep wall. Close to the lowest point the bracket is nearly $a(R - R_\mathrm e)$, so the valley is a parabola with $k_\mathrm f = 2D_\mathrm ea^2$ (@fig:shk-parabola).

::: figure fig:shk-parabola {fig=p5-04-parabola-and-valley width=1}
The curve of Morse for hydrogen chloride, and the parabola with the same bend at the bottom. The rungs on the left belong to the parabola, the rungs on the right to the curve. Computed from two lines.
:::

The depth follows from the two constants. The levels of the curve give (we take this from its author, and do not derive it)
$$ D_\mathrm e = \frac{\tilde\omega_\mathrm e^2}{4\,\tilde\omega_\mathrm ex_\mathrm e}, \qquad a = \sqrt{\frac{k_\mathrm f}{2D_\mathrm e}}. $$ {#eq:shk-depth}
The first one gives the depth in cm⁻¹. For the second, put the depth into joules.

In @fig:shk-two-lines-valley you can play it. Move the second line closer to twice the first, and the valley gets deep. Move it away, and the valley gets shallow and the molecule breaks early. Two marks in a spectrum far below what breaks a bond tell something about its breaking.

::: figure fig:shk-two-lines-valley {fig=p5-04-two-lines-draw-a-valley width=1 interactive=two-lines-draw-a-valley}
Two lines and the valley that follows from them, for the masses of hydrogen chloride. The solid curve belongs to the measured lines. On the web page you move the two lines.
:::

A crooked valley does one thing more. The outer side is flatter than the inner side, so the molecule spends more time on the outside. The *mean* length grows with each rung. For the Morse curve it grows by about $3a(\Delta R)^2$ per step. That is 3.0 pm for $\ce{HCl}$ and 0.8 pm for $\ce{CO}$, and these are the lengths in the table of @sec:shk-which-way. Now you also know why things get longer when they get warm.

## How deep is it? {#sec:shk-how-deep}

::: example ex:shk-depth-that-is-too-deep (The price of a bond from two lines)
*The depth.* For $\ce{HCl}$ @eq:shk-depth gives
$$ D_\mathrm e = \frac{\qty{2989.96}{}^2}{4 \cdot \qty{51.99}{}} = \qty{42990}{}\;\mathrm{cm^{-1}}, $$
which is 514 kJ/mol. (One cm⁻¹ is 0.0119627 kJ/mol.)

*From the lowest rung.* A molecule starts half a step above the bottom, at $\tfrac12 \cdot 2990 - \tfrac14 \cdot 52 = 1482$ cm⁻¹, or 17.7 kJ/mol. So the forecast for the energy that breaks it is $514.3 - 17.7 = 497$ kJ/mol.

*From heat.* The tables say what it costs at 0 K to make one mole of H atoms and of Cl atoms from the elements, 216.0 and 119.6 kJ/mol, and what one mole of $\ce{HCl}$ gives back, 92.1 kJ/mol [@janaf1998]. So the bond costs $216.0 + 119.6 + 92.1 = 427.8$ kJ/mol.

*Look back.* The two lines promise 497, and the bond costs 428. The forecast is too high by 16 %.
:::

What went wrong? Not the lines: they are exact to one part in a million. We measured the lowest sixth of the valley and drew the rest with a formula. Near its end the pull between two atoms fades in its own way, and faster than the formula says (@fig:shk-why-too-deep). The atoms know nothing of Morse.

::: figure fig:shk-how-deep {fig=p5-04-how-deep-is-it width=1}
Three answers for the energy that breaks hydrogen chloride from its lowest state: from the last of four measured steps, from two lines with the curve of Morse, and from heats.
:::

::: figure fig:shk-why-too-deep {fig=p5-04-why-too-deep width=1}
Two valleys with the same bottom. The dashed one is the curve of Morse, the solid one flattens sooner. The four measured steps lie in the shaded part, and there nobody can tell the two apart. The solid curve is drawn to end at the right height, and it is not measured.
:::

One could think that the way through two lines always gives too much. Many books say so. Carbon monoxide does not obey. Its lines give 1050 kJ/mol, and breaking it costs 1072 [@koput2024]. Here the estimate is too *low*, by 2 %. So take such a depth as a guess with an error of ten or twenty percent, in either direction. A better way uses many steps, up to near the end. Chapter 8 goes it.

::: check chk:shk-which-curve
@fig:shk-check-curve shows two ladders, seen from the bottom up, and two valleys.

1. Which ladder belongs to which valley?
2. Which of the two molecules has its line for two steps closer to twice its first line?
3. A friend says: "The first step of A is larger, so A is harder to break." What do you answer?
:::

::: figure fig:shk-check-curve {fig=p5-04-check-which-curve width=1}
For the question. Two invented molecules with the same reduced mass.
:::
