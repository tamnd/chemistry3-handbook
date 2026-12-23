---
title: One number to turn
---

A radio with one knob is easy to tune. You turn until the sound is best, and past that place it gets worse again. We build a trial function with one knob. Then the principle of the last section tells you when to stop.

## A bell for an atom {#sec:gue-bell}

We take the hydrogen atom. Chapter 5 has its right answer, −0.5 $E_\mathrm{h}$, and the right function $\mathrm{e}^{-r/a_0}$. Forget both for a moment. All that we know is that the electron is somewhere near the nucleus and nowhere special. So let us guess a bell:
$$ \phi = \mathrm{e}^{-g r^2}, $$ {#eq:gue-bell}
with the distance $r$ from the nucleus in bohr. The number $g$ is the knob. A large $g$ makes a narrow bell, and a small $g$ a wide one.

Why a bell? It is a wrong guess, and we will see where it is wrong. But two bells multiplied give a bell again, and that makes areas easy. For this one reason nearly all programs for molecules build their functions from bells (Chapter 13).

The bell has to pay twice. A narrow bell is steep, so it costs energy of motion. A wide bell sits far from the nucleus, so it loses the pull. These are the two costs of Chapter 1, and now we can compute both without a guess about a factor.

::: derivation der:gue-one-gaussian (The two costs of a bell)
We count in hartree and bohr. The cloud is a ball, so we add up shells: a shell at the distance $r$ has the volume $4\pi r^2\,\mathrm{d}r$ (Chapter 5). The square of the bell is $\mathrm{e}^{-ar^2}$ with $a = 2g$.

*Step 1. Three areas.* We need $\mathrm{e}^{-ar^2}$ times $r$, $r^2$ and $r^4$, from 0 to far away. Get them from slopes, as F1 does (@eq:are-ends).

- The slope of $\mathrm{e}^{-ar^2}$ is $-2ar\,\mathrm{e}^{-ar^2}$. The curve falls from 1 to 0. So the area with $r$ is $I_1 = 1/(2a)$.
- The area with $r^0$ is half of a whole bell, $I_0 = \tfrac12\sqrt{\pi/a}$ (@eq:are-gauss).
- The curve $r\,\mathrm{e}^{-ar^2}$ is zero at both ends, so its slope has the area zero: $I_0 - 2a I_2 = 0$, and $I_2 = I_0/(2a)$.
- In the same way $r^3\,\mathrm{e}^{-ar^2}$ gives $3I_2 - 2aI_4 = 0$, and $I_4 = 3I_2/(2a)$.

*Step 2. The motion.* As in @der:gue-slope-form the energy of motion is half the area under the square of the slope, now over shells. The slope of the bell is $-2gr$ times the bell. So
$$ \frac{E_\mathrm{k}}{E_\mathrm{h}} = \frac12\cdot 4g^2\cdot\frac{I_4}{I_2} = 2g^2\cdot\frac{3}{4g} = \frac32\,g. $$

*Step 3. The pull.* The energy of the pull is $-1/r$, averaged over the shells:
$$ \frac{E_\mathrm{p}}{E_\mathrm{h}} = -\frac{I_1}{I_2} = -\frac{1}{I_0} = -2\sqrt{\frac{2g}{\pi}}. $$

*Step 4. The sum* is
$$ \frac{E(g)}{E_\mathrm{h}} = \frac32\,g - 2\sqrt{\frac{2g}{\pi}}. $$ {#eq:gue-bell-energy}
:::

@fig:gue-width shows the two costs and their sum. The cost of motion is a straight line in $g$. The gain from the pull grows only with the root. So for a small $g$ the pull wins, for a large $g$ the motion wins, and between them the sum has one lowest place.

::: figure fig:gue-width {fig=q1-07-width-of-the-bell width=1 interactive=width-of-the-bell}
The bell and its two costs. Above: the bell with the exponent $g$ and the right function. Below: the energy of motion, the energy of the pull and their sum, against $g$. Turn the knob until the sum is lowest.
:::

::: example ex:gue-one-bell (The best single bell for hydrogen)
*Where is the lowest place?* There the slope of @eq:gue-bell-energy is zero. The slope of $2\sqrt{2g/\pi}$ is $\sqrt{2/(\pi g)}$. So
$$ \frac32 = \sqrt{\frac{2}{\pi g}}, \qquad g = \frac{8}{9\pi} = \qty{0.283}{}. $$

*The energy.* The motion costs $\tfrac32 g = 4/(3\pi) = 0.424$. The pull gives twice as much, $-8/(3\pi) = -0.849$. The sum is
$$ \frac{E}{E_\mathrm{h}} = -\frac{4}{3\pi} = -\qty{0.4244}{}. $$

*In the units of the lamp* this is $-0.4244 \times 27.2114 = -11.55$ eV. The right value is −13.61 eV. The bell misses 2.06 eV, or 15 percent.
:::

Two things deserve a second look. First, the principle held: −0.4244 lies above −0.5. Second, the pull gives exactly twice what the motion costs. You saw this ratio in Chapter 1. It comes out for every trial function of an atom whose *size* has been tuned, however bad its shape is. Chapter 10 says why.

## What is wrong with the bell? {#sec:gue-bell-wrong}

An error of 15 percent is large. In chemistry it is hopeless: 2 eV is 198 kJ/mol, about half of a strong bond. @fig:gue-bell-for-atom shows where it comes from.

::: figure fig:gue-bell-for-atom {fig=q1-07-bell-for-an-atom width=1}
The best bell and the right function for hydrogen, both normalized. Left: the functions, cut through the nucleus. The right one has a sharp tip, and the bell has a round top. Right: the ratio of the two densities at each distance. At 2 bohr the bell has too much, and at the nucleus and far outside it has too little.
:::

*At the nucleus* the right function has a sharp tip. The pull has no bottom there, and only a tip can balance it. The bell is round, and its density at the nucleus is only a quarter of the right one.

*Far outside* the right density falls by the same factor with each bohr. The bell falls faster and faster. At 4 bohr it has 8 percent of the right density, and at 6 bohr almost nothing.

*Between them* the bell must put what it has left out at both ends. So at 2 bohr it has a third too much.

No turn of the knob can repair this. A bell with another width is still a bell. The knob finds the best member of the family, and the family has no member with a tip.

What happens if the family does have the right member? Try $\phi = \mathrm{e}^{-\zeta r}$, with the knob $\zeta$ (the Greek letter zeta).

::: example ex:gue-right-family (A family with the right answer in it)
*The areas* over the shells are $\int r\,\mathrm{e}^{-br}\,\mathrm{d}r = 1/b^2$ and $\int r^2\,\mathrm{e}^{-br}\,\mathrm{d}r = 2/b^3$, here with $b = 2\zeta$. You get them from slopes as before.

*The motion.* The slope of $\phi$ is $-\zeta\phi$, so the cost is $\tfrac12\zeta^2$.

*The pull.* It is $-\frac{1/b^2}{2/b^3} = -\frac{b}{2} = -\zeta$.

*The sum* is $E/E_\mathrm{h} = \tfrac12\zeta^2 - \zeta$. Its slope is $\zeta - 1$. So the lowest place is $\zeta = 1$, and the energy there is −0.5.
:::

This is the right function and the right energy. The method did not know that this family is the good one. It found the best member, and the best member was the truth. So the rule is: the method is as good as the family, and never better. We need this family again in Chapter 8, where a helium atom turns the knob.

The way is always the same, and it fits on a card.

::: algorithm alg:gue-one-knob (A guess with one number to turn)
1. Choose a function with one number in it. Check that it obeys the rules: no jumps, zero where it must be zero, and an area under its square that is finite.
2. Compute the average energy as a formula with this number in it.
3. Take the slope, set it to zero, and solve for the number.
4. Look at the curve: is it a lowest place, and not a top?
5. Put the number back. The energy that you get is a bound: the right lowest energy is this or lower.
:::

## More bells {#sec:gue-more-bells}

One bell has no tip. Can several bells make one? Put a narrow bell on a wide one, and a narrower one on top of these, like the tiers of a cake. Each bell gets its own width and its own height, and all these numbers are knobs. A computer turned them for us. The program is with the data of the volume.

| Bells | Exponents $g$ | Energy, $E_\mathrm{h}$ | Too high by, eV | Density at the nucleus, part of the right one |
| --- | --- | --- | --- | --- |
| 1 | 0.283 | −0.42441 | 2.057 | 0.24 |
| 2 | 0.202, 1.333 | −0.48581 | 0.386 | 0.55 |
| 3 | 0.151, 0.681, 4.500 | −0.49698 | 0.082 | 0.74 |
| 4 | 0.122, 0.445, 1.962, 13.01 | −0.49928 | 0.020 | 0.84 |

::: figure fig:gue-three-ways {fig=q1-07-three-ways-for-one-atom width=1}
Hydrogen from one, two, three and four bells. Left: the functions near the nucleus, with the right one dashed. Right: the energies come down toward the line at −0.5 hartree and never cross it.
:::

Each new bell takes away about four fifths of the error that was left. With four bells the energy is right to 0.02 eV. In @fig:gue-three-ways the function creeps up to the tip too, but it takes its time. The last column of the table is much slower than the energy, and we come back to it in @sec:gue-what-energy-hides.

But look at what the computer had to do. For four bells it turned seven knobs at once, four widths and three ratios of the heights. The widths are hard to turn, because they sit in the exponent. The heights are easy, and you will see that they need no turning at all. For them there is a direct way.

::: check chk:gue-knob
1. Somebody uses a bell with $g$ = 1 for hydrogen. Compute both costs and the sum. Which of the two is too large?
2. @fig:gue-too-narrow has the two costs for three bells. Which bell is too narrow, which is too wide, and which is the best? How do you see it without the sum?
3. Take $\phi = \mathrm{e}^{-\zeta r}$ with $\zeta$ = 1.1. By how much is the energy too high, in percent? Compare this with the 10 percent in $\zeta$.
4. A friend finds a family of functions whose best member for hydrogen has the energy −0.5000 $E_\mathrm{h}$. What can he say about this member?
:::

::: figure fig:gue-too-narrow {fig=q1-07-check-too-narrow width=1}
For question 2 of the check. The energy of motion and the energy of the pull for three bells around a proton. The bars of each bell stand side by side, and the sum is left out.
:::
