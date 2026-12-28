---
title: Half of the energy
---

A bead does not tell you that it sleeps. You measure a rate, it is a good clean number, and nothing in it says *I come from the skin only*. But when you warm the bead, or change its size, it gives itself away.

## What a fast reaction shows {#sec:pel-half-the-energy}

You measure the rate at several temperatures and draw the line of Arrhenius (@eq:fas-arrhenius-line). For a fast reaction in a large bead, what will the slope be?

The rate that you see in one cubic metre of bead is $k\,\eta_\mathrm{eff}\,c_\mathrm{s}$. For a large modulus, $\eta_\mathrm{eff}$ is $1/\varphi$:
$$ k\,\eta_\mathrm{eff} = \frac{k}{L}\sqrt{\frac{D_\mathrm{eff}}{k}} = \frac{\sqrt{k\,D_\mathrm{eff}}}{L} . $$ {#eq:pel-seen-rate}
Only the *root* of $k$ is left. The reason is easy to see. A faster reaction does more at each place, and it also makes the skin thinner. It works harder in less room.

Now put in the law of Arrhenius, once for $k$ with $E_\mathrm{a}$, and once for the diffusion, which gets faster with warmth in the same way, with an energy $E_D$. The root halves both exponents.

::: proposition prop:pel-half-the-energy (Half the energy) {lean="none: a sum of logarithms, shown in the text"}
When the pores are in charge, the line of Arrhenius shows the activation energy
$$ E_\text{seen} = \tfrac12\left(E_\mathrm{a} + E_D\right) . $$ {#eq:pel-half-the-energy}
$E_D$ is mostly small against $E_\mathrm{a}$, so what you see is a little more than half of $E_\mathrm{a}$.
:::

::: example ex:pel-false-energy (Ten degrees)
*The question.* A reaction has $E_\mathrm{a} = \qty{80}{kJ/mol}$. How much faster does it get from 320 to 330 K, in a fine powder and in a large bead?

*The powder.* All of it works, so the rate goes with $k$:
$$ \exp\!\left[\frac{80{,}000}{8.314}\left(\frac1{320} - \frac1{330}\right)\right] = 2.49 . $$

*The bead.* The rate goes with $\sqrt k$, and $\sqrt{2.49} = 1.58$. Who computes an activation energy from this gets 40 kJ/mol.

*With the diffusion.* In water the diffusion gets faster with about 18 kJ/mol, as the measured values from 0 to 50 °C say [@dietrich2018]. Then the bead shows 49 kJ/mol and gets 1.74 times faster.

*Look back.* No instrument was wrong, and the points lie on a straight line. The mistake is to believe that the number belongs to the *reaction*. It belongs to the bead.
:::

Why does this matter? Someone measures 40 kJ/mol on large beads and uses the number for a fine powder of the same catalyst. Then the forecast for a warmer day is much too low. If the reaction gives heat, this is the dangerous side: it speeds up more than anybody expected.

## Three parts of one line {#sec:pel-three-parts}

What does the whole line look like, from cold to hot?

::: figure fig:pel-bent-arrhenius {fig=t6-09-bent-arrhenius width=1}
The rate that one sees in beads of 0.2 mm, computed for an invented reaction with 80 kJ/mol. The dashed line shows what the catalyst could do if all of it had enough A.
:::

Follow @fig:pel-bent-arrhenius from the right, where it is cold, to the left, where it is hot.

*Cold.* The reaction is slow. A has time to get everywhere, and you see the true slope.

*Warmer.* The reaction gets fast and the diffusion hardly does. The modulus grows past 1. The line bends and goes on half as steep.

*Hot.* Now A reacts the moment it touches the bead. All that counts is how fast it gets through the still layer of fluid *around* the bead. This is wandering again, and warmth helps it little. The line is nearly flat. Chapter 10 has this layer as its subject.

In a reaction in several steps a line of Arrhenius can bend for a chemical reason as well. So a bend is a hint and no proof. For a proof you need another test.

## Take another size {#sec:pel-another-size}

Look at @eq:pel-seen-rate once more. $L$ stands below the line. In the skin region a smaller bead does more for each gram, in proportion. A powder that is awake does not care about its size.

::: figure fig:pel-two-sizes-test {fig=t6-09-two-sizes-test width=1}
The rate for each gram before and after the beads were cut to half their width, once for small beads and once for large ones.
:::

::: example ex:pel-test-with-two-sizes (Cut it in two)
*The question.* You halve the width of our beads. What does the rate for each gram do if they had 4 mm, and what if they had 0.1 mm?

*From 4 to 2 mm.* The shares are 0.0467 and 0.0919, and the ratio is 1.97. Nearly twice: the pores are in charge.

*From 0.1 to 0.05 mm.* The shares are 0.865 and 0.961, and the ratio is 1.11. The reaction is in charge, and the pores have a small say.

*Look back.* You did not need $k$, and you did not need $D_\mathrm{eff}$. Two sizes and one stopwatch are enough (@fig:pel-two-sizes-test). In between, for example from 1 to 0.5 mm, the ratio is 1.86, so even there the test speaks plainly.
:::

There is one more trap. If you change the size in a real bed, the fluid around the beads flows in a new way as well. So one also changes the flow or the stirring and keeps the size. When the rate follows the *stirring*, the layer outside has its hand in it. When it follows the size and not the stirring, it is the pores.

## Even the order can lie {#sec:pel-false-order}

One more number is changed by the pores. Take a reaction of second order: twice the A outside should give four times the rate. In a large bead the reaction then gets faster, the skin gets thinner, and part of the gain is lost. You see $2^{1.5} = 2.8$ times. In general an order $n$ looks like $(n + 1)/2$ [@davis2003]. Second order looks like one and a half. First order still looks like first order, for there the reach does not depend on the concentration. A problem of this chapter shows where the formula comes from (@exr:pel-false-order).

Here is all of it on one page. Each row is a test, and each column is an answer.

<!-- chb:allow H003 one table: what each test shows in three cases -->
| what you do | reaction in charge | pores in charge | layer outside in charge |
| ------------------ | ------------------ | ------------------ | ------------------ |
| slope of the line of Arrhenius | all of $E_\mathrm{a}$ | about half | nearly nothing |
| half the width, for each gram | the same | twice | twice or more |
| stir harder, or flow faster | the same | the same | faster |
| twice the A, second order | 4 times | 2.8 times | 2 times |

::: figure fig:pel-check-who-is-in-charge {fig=t6-09-check-who-is-in-charge width=1}
Three lines from three beads, with invented points. For the first check question.
:::

::: check chk:pel-half-of-the-energy
1. In @fig:pel-check-who-is-in-charge the lines have slopes of 82, 41 and 9 kJ/mol. Who is in charge in P, Q and R? Which of the three needs one more test before you may believe it, and which one?
2. A rate for each gram grows by the factor 1.02 when the beads are cut to half their width. What do you do with the activation energy that was measured on them?
3. In a large bead $D_\mathrm{eff}$ and $k$ are both twice as large. What happens to the rate, and what to $\eta_\mathrm{eff}$?
4. The first year with a new catalyst has passed. Its $k$ has fallen to a quarter, and the beads were large from the beginning. By how much has the rate fallen?
:::
