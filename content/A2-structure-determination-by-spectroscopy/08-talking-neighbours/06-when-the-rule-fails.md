---
title: When the Rule Fails
---

## Leaning roofs {#sec:cpl-roof}

Look once more at the ring of 4-ethylphenol. Two doublets, so four lines of the same height? In the measured curve they have the heights 0.86, 0.93, 1.00 and 0.92, from the left. The inner lines are a little higher than the outer ones. If you lay a ruler over the tops of each pair, you get two slopes that rise towards each other, like the two sides of a roof.

This is a help at first. The combs of two partners *lean* towards each other, so a comb tells you on which side its partner stands. But the roof is also a warning. It says that the two signals are not far apart. When they come closer, the roof gets steeper, and soon you can no longer count.

What is "close"? A distance in ppm says nothing here. Compare the distance of the two signals *in hertz*, $\Delta\nu$, with their step $J$, also in hertz. The pair of numbers decides.

## Two spins in one box {#sec:cpl-two-spins}

For two nuclei the problem can be solved exactly, with no more than a table of two rows and two columns. F1 solves a table of this kind (@sec:eig-levels). If you skip the box, take @eq:cpl-two-spins with you.

::: derivation der:cpl-two-spins (Four lines, exactly) {lean="none: a table of two by two, solved in the text"}
1. *The four states.* Two nuclei A and B, each up or down: both up, both down, up and down, down and up. Write energies in hertz. The mean frequency of the two is $\nu_0$, and they are $\Delta\nu$ apart.

2. *Same direction.* Both up and both down are states of their own. The coupling gives each of them $+\tfrac14J$.

3. *Opposite direction.* "A up, B down" and "A down, B up" get $-\tfrac14J$. Their energies differ by $\Delta\nu$. But they are not states of their own. The coupling can turn both spins over at once, one up and one down, and that costs almost nothing when the two are nearly alike. So the two mix. In the table the mixing is $\tfrac12J$:
$$ -\tfrac14J + \begin{pmatrix} +\tfrac12\Delta\nu & \tfrac12J \\ \tfrac12J & -\tfrac12\Delta\nu \end{pmatrix} . $$

4. *The energies.* The eigenvalues of the table are $\pm\tfrac12D$, with
$$ D = \sqrt{\Delta\nu^2 + J^2} . $$

5. *The lines.* A line is a jump that turns one spin over. From "both down" to each of the two mixed states, and from each of them to "both up", there are four. Their distances from the middle are
$$ \pm\tfrac12(D + J) \quad\text{and}\quad \pm\tfrac12(D - J) . $$

6. *The heights.* A mixed state is $c$ times the one plus $s$ times the other, with $c^2 + s^2 = 1$ and $2cs = J/D$. In a jump the two parts add up or work against each other, and the height goes with the square: $(c \pm s)^2 = 1 \pm 2cs$. So the inner lines have $1 + J/D$, and the outer ones $1 - J/D$.
:::

::: law law:cpl-two-spins (Two coupled nuclei) {lean="none: solved in the box above"}
Two nuclei with the distance $\Delta\nu$ and the step $J$ give four lines around their middle. With $D = \sqrt{\Delta\nu^2 + J^2}$ they are
$$ \begin{aligned} \text{outer:}\quad & \pm\tfrac12(D + J), & \text{height } 1 - J/D, \\ \text{inner:}\quad & \pm\tfrac12(D - J), & \text{height } 1 + J/D. \end{aligned} $$ {#eq:cpl-two-spins}
:::

Look at the two ends of this formula. If the signals are far apart, $J/D$ is nearly zero. All four lines are equally high, and you have two clean doublets. If the two shifts are *equal*, then $D = J$. The outer lines have the height zero, and the inner ones both stand in the middle. One line is left. This is the reason why three equal hydrogens of a $\ce{CH3}$ group show no comb among themselves (@sec:cpl-own-group). For two nuclei the box has proved it. For three it is true as well, and we do not prove it here.

::: figure fig:cpl-roof-slider {fig=a2-08-roof-slider width=1 interactive=roof-slider}
Two partners with a step of 8 Hz come closer. From the top, their distance is 200, 40, 20 and 0 Hz. The step stays, the outer lines fade, and in the end one line is left. On the screen you move them yourself. Computed with @eq:cpl-two-spins.
:::

::: example ex:cpl-roof (How steep is the roof of 4-ethylphenol?)
*The distance.* $(6.882 - 6.519) \times 500 = 182$ Hz, and $J = 8.0$ Hz. So $D = \sqrt{182^2 + 8.0^2} = 182$ Hz.

*The heights.* $J/D = 0.044$. Outer to inner is $(1 - 0.044)/(1 + 0.044) = 0.92$.

*The measurement.* $0.86/0.93 = 0.92$ on the left, and $0.92/1.00 = 0.92$ on the right. The roof is there, and it has the right slope.
:::

## Four lines that are no quartet {#sec:cpl-no-quartet}

Take $J = 8$ Hz and a distance of 20 Hz. The lines stand at $\pm14.8$ and $\pm6.8$ Hz, with the heights 0.63 and 1.37. Small, large, large, small. Doesn't it look like a quartet? Compare the two in @fig:cpl-no-quartet.

::: figure fig:cpl-no-quartet {fig=a2-08-four-lines-no-quartet width=1}
Left, two hydrogens that are partners and stand close together. Right, a true quartet, one group with three equal neighbours. Measure the gaps before you count. Computed with a step of 8 Hz.
:::

- In a quartet all three gaps are equal. Here they are 8.0, 13.5 and 8.0 Hz.
- In a quartet the heights are 1 to 3. Here they are 1 to 2.2.
- A quartet needs a partner with three hydrogens somewhere else in the spectrum. Here there is none, because the two partners are both in the picture.

The third test is the best one. A comb without a partner should make you stop.

## May I count here? {#sec:cpl-may-i-count}

| $\Delta\nu/J$ | outer to inner line | What you may do |
| ---: | ---: | --- |
| 20 and more | above 0.90 | Count, and measure the step. |
| 10 | 0.82 | Count. The roof is easy to see. |
| 5 | 0.67 | For two single partners you may still read the step. With larger groups count with care. |
| 2 to 3 | 0.4 to 0.5 | Do not count. Use @eq:cpl-two-spins or a computer. |
| 1 and less | below 0.2 | You see one or two lines with tiny ones beside them. |

The limit of 10 is a habit and no law. The step itself hardly suffers. In @eq:cpl-two-spins the gap between an outer line and the inner one beside it is always exactly $J$. What goes wrong is the count of lines, the heights, and the place of the signal, which is no longer in the middle of its doublet.

With more than two nuclei the number of lines grows fast, too. The four hydrogens of catechol have $\Delta\nu = 34$ Hz and steps of 8 Hz and less, and all four talk to one another. The list has ten lines in two groups, and nobody can name them one by one. "Two and two hydrogens, close together, each group a mirror picture of the other" is all that you should read from it, and it is enough to know the pattern.

What can you do about it? Go to a stronger magnet. The distance in hertz grows, and the step stays, so the ratio gets better (@fig:cpl-check-simple). This is the second reason why chemists pay for large magnets. Another solvent can help, too, because it moves the shifts (Chapter 7). And if the two hydrogens are equal by symmetry, nothing helps, because then there is nothing to see.

::: check chk:cpl-simple
@fig:cpl-check-simple has three pairs of partners.

1. For which of them may you use the simple rule? Compute $\Delta\nu/J$.
2. Pair B goes to an instrument with 1000 MHz. What is its ratio there?
3. Four lines have the gaps 7, 12 and 7 Hz. Is it a quartet? Give two reasons.
:::

::: figure fig:cpl-check-simple {fig=a2-08-check-is-it-simple width=1}
For the check. Three pairs at 500 MHz, with their shifts and their steps. Invented for this page.
:::
