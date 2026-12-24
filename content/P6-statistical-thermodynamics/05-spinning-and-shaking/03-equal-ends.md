---
title: Equal ends
---

Nitrogen and carbon monoxide have nearly the same $\theta_\mathrm{r}$. So the short formula gives them nearly the same number of states, 104 and 108. But the tables say that nitrogen has only half as many. Where did the other half go?

## Half a turn {#sec:stp-half-turn}

Give each molecule half a turn, end over end (@fig:stp-half-turn). Carbon monoxide now looks different: the oxygen is where the carbon was. This is another position of the molecule. Nitrogen looks as before. And it does not only *look* as before. The two atoms of nitrogen are of one kind, and an exchange of two such atoms is nothing new (@sec:mon-no-names). *The molecule is in the same position as at the start.*

::: figure fig:stp-half-turn {fig=p6-05-equal-ends-half-turn width=1}
Half a turn. Upper row: CO ends in a new position. Lower row: a molecule of nitrogen ends in the position that it had. The small ring marks one end, so that you can follow it. The atoms have no such mark.
:::

So when we let nitrogen turn through all directions, we counted each position two times. We have to divide by two. It is the same care that we took with the beads of the last chapter. There the names of the *atoms of a gas* were too many. Here it is the names of the two *ends*.

## Half of the levels {#sec:stp-even-odd}

But a molecule has levels and no positions. Which of the levels are gone? Q1 gave a hint. Two equal nuclei may not make a new state when they are exchanged, and this takes out some combinations of the turn and of the spins of the nuclei. In the plainest case it takes out *every second level*. Either only the even $J$ are left, or only the odd ones. Which ones, that depends on the nuclei.

How much do the even levels hold of the whole sum?

::: example ex:stp-half-the-states (Even and odd)
Take $T = 100\,\theta_\mathrm{r}$ and add the terms of the even $J$ and of the odd $J$ apart from each other. A program found 50.167 for the even ones and 50.167 for the odd ones. For lower temperatures the two sums are:

| $T/\theta_\mathrm{r}$ | even $J$ | odd $J$ | all |
| ----: | ------: | ------: | -------: |
| 1 | 1.0124 | 0.4060 | 1.4184 |
| 3 | 1.6881 | 1.6690 | 3.3571 |
| 10 | 5.1701 | 5.1701 | 10.3401 |
| 100 | 50.167 | 50.167 | 100.334 |

Table: The sum over the turning levels, in two parts.

*Look back.* From $T = 3\,\theta_\mathrm{r}$ on the two halves are equal to one percent. So in a warm gas you need not know which half is left. It is one half in both cases.
:::

::: figure fig:stp-even-or-odd {fig=p6-05-even-or-odd width=1}
The terms of the sum at $T = 30\,\theta_\mathrm{r}$. The even levels have full bars, and the odd ones have oblique lines. Both kinds rise and fall together, so both have the same area.
:::

Nuclei with a spin bring more states of their own. Some of them go with the even $J$ and others with the odd $J$. Tables of entropy leave the states of the nuclei out, and we do the same. In a chemical reaction the nuclei stay as they are, and in a warm gas their states cancel. For the turning it leaves the factor one half. In cold hydrogen this simple bill fails, and Chapter 6 opens the case.

## The symmetry number {#sec:stp-symmetry}

What holds for the half turn of nitrogen holds for other molecules, too. Give a molecule of ammonia a third of a turn round its axis. Each hydrogen sits where another one sat, and the position is the old one. So we count the turns that change nothing.

::: definition def:stp-symmetry-number (Counting turns) {lean="none: a definition, with nothing to prove"}
The **symmetry number** $s$ of a molecule is the number of turns that bring it onto itself, atom of one kind onto atom of the same kind. The turn by nothing counts as one.
:::

::: law law:stp-symmetry (Divide by the symmetry number) {lean="none: each position was counted s times; the text tests it for a line with the even and the odd levels"}
In a warm gas the sum over the turning states is divided by $s$. For a molecule on a line
$$ q_\mathrm{rot} = \frac{T}{s\,\theta_\mathrm{r}}. $$ {#eq:stp-rot-s}
:::

Only turns count, for a molecule can do a turn and it cannot do a mirror image. To count without an error, choose one atom and ask two questions. To how many places can a turn bring it? And how many turns leave it where it is? The product is $s$.

::: figure fig:stp-counting-turns {fig=p6-05-counting-turns width=1 interactive=counting-turns}
Water, ammonia and methane, each with a turn that brings it onto itself. The dashed line is the axis. In the moving figure you do the turns, and a counter goes with you.
:::

::: example ex:stp-methane (The twelve turns of methane)
Methane has a carbon in the middle and four hydrogens at the corners of a tetrahedron. Choose one hydrogen. A turn can bring it to four places. When it stays where it is, the molecule can still turn about the bond of this hydrogen. There are three turns that bring the other three onto each other: by nothing, by one third and by two thirds. So $s = 4\times3 = 12$.

Count in another way. There is the turn by nothing. There are four bonds as axes with two turns each, and that makes 8. Then there are three axes that go between the bonds, with half a turn each. In all $1 + 8 + 3 = 12$.

*Look back.* A warm methane has only a twelfth of the turning states that it would have with four different corners.
:::

::: figure fig:stp-symmetry-table {fig=p6-05-symmetry-table width=1}
The symmetry number of ten molecules, and what it takes from the entropy: $R\ln s$.
:::

## The twins {#sec:stp-twins}

Now the question of the first page. Carbon monoxide has $s = 1$, and nitrogen has $s = 2$. So carbon monoxide has twice as many states of turning, and its entropy is larger by $R\ln2 = 5.76$ J/(K mol). A small rest comes from $\theta_\mathrm{r}$, which is a little smaller for CO. @exr:stp-six-apart adds it up. The tables have 197.65 and 191.61, and the difference is 6.04.

The heat capacity knows nothing of this. The number $s$ is a fixed factor in $q$, and the slope of a logarithm does not see it. Both gases have the same second stair. *Some things show in the heats, and some show only in the entropy.*

::: check chk:stp-symmetry
What is $s$ for ethene, for benzene and for chloromethane? @fig:stp-check-symmetry shows the three.
:::

::: figure fig:stp-check-symmetry {fig=p6-05-check-symmetry width=1}
Three molecules. Ethene and benzene are flat. Chloromethane has one chlorine and three hydrogens.
:::
