---
title: Spins choose the turns
---

A molecule of hydrogen has two electrons and two protons. The electrons make the bond. Most books then forget the protons, because they only sit at the two ends. But protons are particles with a spin, as electrons are, and nature has a rule for equal particles.

## To exchange is to turn {#sec:oph-exchange}

For two electrons the rule is the law of @law:spi-antisymmetry: exchange them, and the whole function changes its sign. Protons have the spin one half, too, and they keep the same rule. How do you exchange the two protons of a molecule? You need no knife. You turn the molecule by half a turn (@fig:oph-exchange).

::: figure fig:oph-exchange {fig=p6-06-exchange-is-a-half-turn width=1}
Two protons with two different spins. Left: the start. In the middle the molecule has made half a turn, and each spin went with its proton. Right: the spins are exchanged as well, and now the two protons have changed places in all respects.
:::

The figure has a second step in it. Half a turn exchanges the *places*. The spins sit on the protons and go with them. So the function of the molecule has two parts that feel the exchange: the part for the turning, and the part for the two spins. *The product of their two signs must be minus.*

(The electrons and the shaking have a part as well. In hydrogen these two keep their sign, and so we leave them out.)

What does the turning do? In Q1 you saw the functions of a turning molecule. The one for $J = 0$ is the same in all directions. Those for $J = 1$ are plus on one side and minus on the other. Give them half a turn, and plus stands where minus stood. Those for $J = 2$ have the same sign on opposite sides, and half a turn changes nothing (@fig:oph-signs). And so it goes on. *Even $J$ keep their sign, and odd $J$ change it.*

::: figure fig:oph-signs {fig=p6-06-sign-of-even-and-odd width=1 interactive=sign-of-even-and-odd}
One function each for $J$ = 0, 1 and 2, before and after half a turn. Blue with solid lines is plus, red with dashed lines is minus. In the moving figure you do the turn yourself.
:::

## Four states of two spins {#sec:oph-four-spins}

Now the spins. Two arrows can stand in four ways: ↑↑, ↓↓, ↑↓ and ↓↑. Q1 made four functions of them. Three keep their sign when the spins are exchanged, and one changes it (@def:spi-singlet-triplet). In the three the two spins go together. In the one they cancel.

::: figure fig:oph-four-spins {fig=p6-06-four-states-of-two-spins width=1}
The four states of the two protons. Three keep their sign, and one changes it. The sign at the end of each line is what the exchange does.
:::

Which part goes with which? The product must be minus.

- The *one* spin state brings the minus. So the turning must keep its sign, and only $J$ = 0, 2, 4, ... are allowed.
- The *three* spin states bring a plus. So the turning must bring the minus, and only $J$ = 1, 3, 5, ... are allowed.

@fig:oph-puzzle has this as a puzzle. Four pieces, and only two pairs fit.

::: figure fig:oph-puzzle {fig=p6-06-puzzle-of-signs width=1}
Turning times spins must give minus. Two of the four pairs fit, and the other two do not occur in nature.
:::

There is a name for each of the two pairs. In the paper of 1948 "ortho" is the kind that is more common in the warm gas.

::: definition def:oph-ortho-para (Ortho and para) {lean="none: two names, with nothing to prove"}
**Ortho and para hydrogen** are the two kinds of molecules of $\ce{H2}$. In *para* hydrogen the two spins cancel, and $J$ is even. In *ortho* hydrogen the two spins go together, and $J$ is odd. Two such kinds of one molecule, with the same atoms and other spins of the nuclei, are called **nuclear spin isomers**.
:::

## Two ladders and no bridge {#sec:oph-two-ladders}

Draw the levels once more, but now in two columns (@fig:oph-ladders). A para molecule can go from $J = 0$ to 2 and on to 4. An ortho molecule can go from 1 to 3. For a step from 0 to 1 a proton would have to turn its spin over in the same moment. A collision does not do this. It pushes the molecule, and it does not touch the tiny magnets inside.

::: figure fig:oph-ladders {fig=p6-06-two-ladders-no-bridge width=1}
The two ladders of hydrogen. Each short line is one state, with the spins counted. The arrows are steps that a collision can make. Between the ladders there is no such step.
:::

This is the missing step of @sec:oph-cold-gas. The level $J = 1$ is there, and light finds molecules on it. But a para molecule cannot get up to it, and an ortho molecule cannot get down from it.

How many states has each level now? Multiply the $2J+1$ states of the turning by the states of the spins, one for even and three for odd (@fig:oph-chairs).

::: figure fig:oph-chairs {fig=p6-06-weights-as-chairs width=1}
The states of the first four levels with the spins: $1\times1$, $3\times3$, $5\times1$ and $7\times3$. That makes 1, 9, 5 and 21.
:::

::: law law:oph-weights (The weights of the nuclei) {lean="none: the sign of the exchange is a law of nature; the four spin states are counted in the text"}
In hydrogen each state of turning with even $J$ comes with one state of the spins, and each one with odd $J$ comes with three:
$$ q = \sum_{\text{even }J}(2J+1)\,\mathrm{e}^{-J(J+1)\theta_\mathrm{r}/T} + 3\sum_{\text{odd }J}(2J+1)\,\mathrm{e}^{-J(J+1)\theta_\mathrm{r}/T}. $$ {#eq:oph-full-sum}
Below we write $q_\mathrm{even}$ and $q_\mathrm{odd}$ for the two sums.
:::

The spins have no energy of their own here. The magnets are so weak that ↑↑ and ↑↓ cost the same. *They act through the sign and through nothing else.* And yet they decide how a molecule may turn.

::: check chk:oph-which-j
A molecule of hydrogen has its two spins opposed, as a singlet. May it turn with $J = 3$? With $J = 4$? And may a molecule of HD, a proton and a deuteron, turn with $J = 3$? @fig:oph-check-j has the three cases.
:::

::: figure fig:oph-check-j {fig=p6-06-check-which-j width=1}
Three molecules, each with a turn that somebody asks for.
:::
