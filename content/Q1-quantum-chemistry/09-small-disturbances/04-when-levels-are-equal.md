---
title: When levels are equal
---

The second level of hydrogen has four functions with the same energy: 2s and three 2p. Put a field on it and use the second order. The nearest neighbour of 2s is 2p, and the gap is zero. The formula says: divide by zero.

A formula that does this wants to tell you something. The second order said "a little of the other state mixes in, and the gap holds it back". Here nothing holds it back.

## Full mixing {#sec:nud-full-mixing}

Go back to two levels, and make the gap $D$ smaller and smaller. The exact answer for the shift was $\sqrt{(D/2)^2 + b^2} - D/2$. For a large gap it is $b^2/D$, a square. For $D = 0$ it is $b$. The shift is then as large as the coupling itself, with no square and no small denominator. And the shares are not small. The two states mix half and half, however weak the coupling is.

::: figure fig:nud-gap-closes {fig=q1-09-gap-closes interactive=gap-closes width=1}
Two levels against the strength of the disturbance, for three gaps. With a large gap the curves start flat, as parabolas. With a gap of zero they are two straight lines from the first moment on.
:::

How can a weak disturbance have such an effect? Think of a ball on a level table. The smallest push sets it rolling, and the ball in a bowl only trembles. The levels of a pair with equal energies are the level table. Every mixture of 2s and 2p has the same energy, so no mixture is better than another. The field chooses.

This gives a recipe for equal levels. First ask the disturbance for the mixtures that it does not couple any more. In other words, solve the matrix of the disturbance for the equal states, as in Chapter 7. After that the first order holds again, for each of these mixtures.

::: derivation der:nud-second-level (The second level of hydrogen in a field) {lean="none: one integral and a matrix with two rows; planned for the Lean phase of the volume"}
We count in bohr and hartree, and the disturbance is $Fz$.

*Step 1. Who is coupled?* The functions 2p that point along $x$ and $y$ have equal halves at $z$ and at $-z$, and so has 2s. So none of these three has an average of $z$. A product of $z$ with one factor $x$ or $y$ changes its sign with $x$ or with $y$, so the 2p along $x$ and the one along $y$ are coupled to nothing. Only one coupling is left, between 2s and the 2p along $z$.

*Step 2. The coupling.* The two functions are
$$ \psi_{2\mathrm{s}} = \frac{(2 - r)\,\mathrm{e}^{-r/2}}{4\sqrt{2\pi}}, \qquad \psi_{2\mathrm{p}} = \frac{z\,\mathrm{e}^{-r/2}}{4\sqrt{2\pi}}. $$
In the product with $z$ stands $z^2$, and in a round cloud its average is $r^2/3$. A thin shell has the volume $4\pi r^2\,\mathrm{d}r$. So
$$ \int\psi_{2\mathrm{s}}\,z\,\psi_{2\mathrm{p}}\,\mathrm{d}\tau = \frac{1}{24}\int_0^\infty(2r^4 - r^5)\,\mathrm{e}^{-r}\,\mathrm{d}r = \frac{48 - 120}{24} = -3. $$ {#eq:nud-minus-three}

*Step 3. The matrix.* On the diagonal stand two zeros, counted from $-\tfrac18$, because each function has equal weight on both sides. Beside the diagonal stands $-3F$. The matrix with the rows $(0, -3F)$ and $(-3F, 0)$ has the eigenvalues $+3F$ and $-3F$.

*Step 4. The mixtures.* They are $(\psi_{2\mathrm{s}} \pm \psi_{2\mathrm{p}})/\sqrt2$. In one of them the cloud leans up, in the other one down (@fig:nud-two-and-two).
:::

::: figure fig:nud-two-and-two {fig=q1-09-two-and-two width=1}
The 2s function and the 2p function, and their sum and difference. Blue is plus and orange is minus: the sign of the function and not a charge. In the lower row the clouds of the two mixtures lean to the two sides, by 3 bohr on average.
:::

The new functions have a dipole from the start, $3\,ea_0$. The field does not have to make it. It only has to choose the mixture. So the energy is a plain product of dipole and field, and it goes with the *first* power of the field.

::: example ex:nud-second-level (The same field, one level up)
*The field of @ex:nud-how-small, $10^7$ V/m, acts on the second level of hydrogen. How far is it split?*

*The shift.* $3F = 3 \times 1.945\times10^{-5} = 5.83\times10^{-5}$ hartree, up and down. That is $\pm1.59$ meV, or $\pm12.8$ per centimetre.

*The levels.* One goes down, one goes up, and the two others stay. So there are three positions: $-1.59$ meV, 0 (twice) and $+1.59$ meV.

*Compare.* The first level moved by $2.3\times10^{-8}$ eV. The second one moves nearly 70,000 times as far, in the same field.
:::

::: figure fig:nud-straight-or-square {fig=q1-09-straight-or-square width=1}
The levels 1 and 2 of hydrogen against the field. Both panels have the same scale of energy. The first level does not seem to move. The second one opens like a pair of scissors.
:::

Now you can answer the second part of the prediction. If the field is twice as strong, the first level shifts four times as far, and the second level twice as far.

## One line becomes several {#sec:nud-stark}

A splitting of 1.6 meV is easy to see in a spectrum. In 1913 it was seen.

::: experiment xp:nud-stark (A lamp in a field, 1913)
*The question.* A magnet splits the lines of many atoms, and people knew this already. Does an electric field split lines too?

*What was done.* Johannes Stark in Aachen let hydrogen shine inside a strong electric field and looked at two of its lines through a spectroscope, a blue-green one and a violet one. (This is history. A lamp of this kind needs a high voltage, and it has no place in a home or a class.)

*What was seen.* He wrote to the journal *Nature* in December 1913 that each of the two lines "are resolved by the electric field into five components". In the three middle ones the light swings across the field, and in the two outer ones along it [@stark1913].

*What it says.* The levels of hydrogen that take part are split by the field. A round atom with one level for each energy would show a tiny shift and no splitting.
:::

::: figure fig:nud-lamp {fig=q1-09-lamp-in-a-field width=1}
One line becomes several. The red line of hydrogen in a field, computed in first order from the levels 2 and 3. The upper level has five positions and the lower one three, and each jump between them is a line. The strengths of the lines are not in the figure.
:::

In 1913 nobody could compute this. Paul Epstein found the formula in 1916, with the older theory of orbits. In 1926 Erwin Schrödinger computed it again with his new waves, in the third of his great papers. There he first built the method of this chapter. His sentence for the first order is one that you can now read without help: the perturbation of the energy is, to a first approximation, "equal to the perturbing function, averaged over the unperturbed motion" [@schrodinger1928]. The result was Epstein's formula, and this was a strong argument for the waves.

## Nearly equal {#sec:nud-nearly}

Are 2s and 2p of a real hydrogen atom equal? Not to the last digit. The tables of NIST give the lowest 2p level 0.035 cm⁻¹ below 2s, and the other 2p level 0.33 cm⁻¹ above it [@kramida2024]. The equation of Chapter 5 leaves out relativity and some finer effects, and this is where they show. The gaps are tiny against the couplings of @ex:nud-second-level, 12.8 cm⁻¹. So the field wins, and the splitting is straight.

In a *weak* field it is the other way round. If the coupling is much smaller than the gap, then each level feels the field as a square. Where is the border? It lies where the coupling $3F$ is as large as the gap of 0.33 cm⁻¹. This is at about $3\times10^5$ V/m. Below it lie parabolas, above it straight lines, and between them the full matrix (@fig:nud-gap-closes).

So "equal" is not a property of two levels. It is a comparison: *are they nearer to each other than the disturbance can reach?* If yes, put them into a matrix together. If no, the second order is good enough. You can do both in one problem: the near states in a small matrix, all the far ones by @law:nud-second-order.

You can feel this with your hands. In @lab:eig-pendulums two bags with coins hang from one loose string and trade their swing. Two equal pendulums are two equal levels, and the swing goes over *completely*, however weak the string couples them. Only the time gets longer. Now a new question for this lab, with all the safety rules on its page: *what happens to the exchange if one thread is a tenth shorter than the other?* Write down a guess before you do it. We computed it for the measures of the lab. The exchange gets *faster*, about 16 s instead of 20 s. But it is not complete any more: at its smallest the swing of the first bag is still a little more than half as large as at the start. The gap holds the mixing back. (No person has tested this yet.)

::: check chk:nud-equal
1. A field $F$ splits the second level of hydrogen. What does it do to the second level of a *box*, if it acts along the box?
2. In @fig:nud-check-equal you see the lowest levels of three molecules against the field. Which molecule has two levels that are equal without a field? Which one has two that are nearly equal?
3. Two equal levels have a coupling of 0.01 eV. What are the new levels, and with which chance is the system in each of the two old states?
4. Why does the third level of hydrogen split into *five* positions and not into nine, though nine functions belong to it? Give a reason in words. (@exr:nud-three-equal)
:::

::: figure fig:nud-check-equal {fig=q1-09-check-equal-levels width=1}
For question 2 of the check. The two lowest levels of three made-up molecules A, B and C against the electric field.
:::

You have two tools and a rule for the choice. It is time to break them.
