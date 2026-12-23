---
title: Summary
---

Why does the water in the open bottle make bubbles? The liquid is the same, but the other side of its balance is gone. The chemical potential of carbon dioxide above the water has fallen, and in the water it has not. @fig:mix-summary-mixing has the chapter on one page.

::: figure fig:mix-summary-mixing {fig=p3-10-summary-mixing width=1}
The chapter on one page. Follow the arrows: from a measured pressure to a push, from the push to an activity, and from the activities to the curve of $G$.
:::

Eight sentences hold it together.

1. A liquid and its vapour in balance have the same $\mu$ for each substance. So a pressure gauge measures the push inside a liquid (@eq:mix-mu-from-pressure).
2. The substance that is nearly pure obeys Raoult's law, and its line goes to the pressure of the pure liquid.
3. The substance that is rare obeys Henry's law, and its line goes to a constant that must be measured.
4. If one of the two obeys, the other must, by Gibbs and Duhem.
5. An activity is defined so that $\mu = \mu^\circ + RT\ln a$ is always true. It has no meaning until you say from which state you count.
6. An activity coefficient is the measured pressure divided by the pressure on the line that you chose.
7. Below 1, counted from Raoult's line, the strangers hold harder than the friends. Above 1, they hold less.
8. When strangers hold much less, the curve of $G$ gets a hump, and one liquid becomes two.

## The formulas and their limits

| Formula | Number | It holds when |
| --- | --- | --- |
| $p_\mathrm{B} = x_\mathrm{B}\,p_\mathrm{B}^*$ | @eq:mix-raoult | the molecules are alike, or B is nearly pure |
| $p_\mathrm{B} = K_\mathrm{H}\,x_\mathrm{B}$ | @eq:mix-henry | B is rare |
| $y_\mathrm{A} = p_\mathrm{A}/p$ | @eq:mix-vapour | the vapour is nearly ideal |
| $\mu_\mathrm{B} = \mu_\mathrm{B}^* + RT\ln(p_\mathrm{B}/p_\mathrm{B}^*)$ | @eq:mix-mu-from-pressure | the vapour is nearly ideal; the liquid may be anything |
| $\mu_\mathrm{B} = \mu_\mathrm{B}^\circ + RT\ln a_\mathrm{B}$ | @eq:mix-activity | always, because it defines $a_\mathrm{B}$ |
| $a_\mathrm{B} = \gamma_\mathrm{B}x_\mathrm{B}$ | @eq:mix-gamma | always, because it defines $\gamma_\mathrm{B}$ |
| $x_\mathrm{A}\,\mathrm{d}\ln\gamma_\mathrm{A} + x_\mathrm{B}\,\mathrm{d}\ln\gamma_\mathrm{B} = 0$ | @eq:mix-duhem-gamma | temperature and pressure are constant |
| $\Delta_\mathrm{mix}G_\mathrm{m} = RT(x_\mathrm{A}\ln a_\mathrm{A} + x_\mathrm{B}\ln a_\mathrm{B})$ | @eq:mix-delta-g | both activities are counted from the pure liquids |
| $G_\mathrm{m}^\mathrm{E} = \Omega\,x_\mathrm{A}x_\mathrm{B}$ | @eq:mix-regular | a model: molecules of one size, mixed by chance |
| $T_\mathrm{c} = \Omega/(2R)$ | @eq:mix-critical | the same model, with $\Omega$ the same at all temperatures |

## Symbols

| Symbol | Meaning and unit | Where |
| --- | --- | --- |
| $x_\mathrm{B}$, $y_\mathrm{B}$ | mole fraction in the liquid and in the vapour, no unit | @sec:mix-richer |
| $p_\mathrm{B}$, $p_\mathrm{B}^*$ | pressure of B over the mixture and over pure B, Pa or mmHg | @sec:mix-fewer-leave |
| $K_\mathrm{H}$, $k$ | Henry's constant as a pressure, Pa, and as an amount in 1 kg for 1 bar, mol/(kg bar) | @sec:mix-rare-end, @sec:mix-gas-in-water |
| $a_\mathrm{B}$, $\gamma_\mathrm{B}$ | activity and activity coefficient, no unit | @sec:mix-keep-the-form, @sec:mix-two-choices |
| $b_\mathrm{B}$ | molality, mol for 1 kg of solvent | @sec:mix-reference-states |
| $\Delta_\mathrm{mix}G_\mathrm{m}$ | $G$ of one mole of mixture less $G$ of the pure liquids, kJ/mol | @sec:mix-g-of-mixing |
| $G_\mathrm{m}^\mathrm{E}$ | excess Gibbs energy: what is there beyond the ideal mixture, kJ/mol | @sec:mix-g-of-mixing |
| $\Omega$ | interaction energy of a pair of liquids in the regular solution, kJ/mol | @sec:mix-regular |

## Close the book

Take a sheet of paper and answer without looking. Do it again in a week.

1. Draw the pressure of one substance over a mixture from $x = 0$ to $x = 1$, with both straight lines. Where does the curve touch which line?
2. Why does a solid have the activity 1, and when does it not?
3. A liquid has $\gamma = 3$ for a rare substance, counted from the pure liquid. What is its $\gamma$ counted from Henry's line?
4. How can one curve tell you that a liquid must part into two?

The third answer is 1, because a rare substance is on Henry's line. The others are in @sec:mix-two-choices, @sec:mix-solids and @sec:mix-hump.
