---
title: What this does not tell
---

A sum with the word "about" in it has given a number that is right to one part in two thousand. You should not trust this, and you should ask how it came about.

## The lucky factor {#sec:col-lucky-factor}

In @eq:col-room-momentum we said that the wave goes once round at the distance $r$. Why not half a wave from one side to the other? Why not half a wave from the nucleus to the edge? These choices are as good as ours. Each of them gives the price $A/r^2$ again, with a factor $C$ in front:
$$ E(r) = C\,\frac{A}{r^2} - \frac{B}{r}. $$ {#eq:col-with-factor}
Go through @der:col-best-size once more with $CA$ in place of $A$. The size is $C\,a_0$, and the energy is $-13.606\ \text{eV}/C$.

| The longest wave that fits | $C$ | size, pm | energy, eV |
| --- | ---: | ---: | ---: |
| the smallest spread that Heisenberg allows, $p = \hbar/(2r)$ | 1/4 | 13.2 | −54.4 |
| once round, $\lambda = 2\pi r$ | 1 | 52.9 | −13.6 |
| half a wave from side to side, $\lambda = 4r$ | $\pi^2/4$ = 2.47 | 130.6 | −5.5 |
| half a wave from the nucleus to the edge, $\lambda = 2r$ | $\pi^2$ = 9.87 | 522 | −1.4 |

::: figure fig:col-guess-of-the-room {fig=q1-01-guess-of-the-room width=1}
The four choices. The lowest place is somewhere else each time. That there is one, and only one, does not change.
:::

So the number 13.6 was a lucky choice, and we made it because we knew the answer from P1. This is no shame, as long as we say it. What stands without luck is this: the size is a few times $a_0$ or a part of it, the energy is of the order of ten electronvolts, and everything in @law:col-scaling holds, since $C$ is the same for all atoms with one electron. The *ratio* of $\ce{He+}$ to H is 4 with each of the four choices. The factor itself must come from a real calculation, and Chapter 5 does it. There $C$ comes out as 1, and nobody has to guess.

::: remark
Physicists call such a sum an *estimate*. You keep the powers and the constants, and you give up the factor in front. It is a fine tool: with two lines you know if a thing is picometres or kilometres large. It is no tool for the second digit.
:::

## The hole in the argument {#sec:col-hole}

There is a deeper gap, and few books mention it. We said: a small room is dear, so the electron cannot be near the nucleus. But an electron need not be in *one* room. Let 99 percent of its wave stay in a comfortable cloud. Put the last percent into a tiny room of 0.01 pm. The pull there is enormous, and one percent of it is still
$$ \qty{0.01}{} \times \frac{\qty{1440}{eV.pm}}{\qty{0.01}{pm}} = \qty{1440}{eV}. $$
What does this cost? Heisenberg's rule speaks about the *spread* of the electron. With 99 percent in the large cloud the spread is as large as before, so the rule asks for hardly anything more. It would allow this atom to go down to −1440 eV, and further with a still smaller room. So the rule of Heisenberg by itself does *not* prove that atoms last. Many books say that it does.

::: figure fig:col-what-is-r {fig=q1-01-what-is-r width=1}
A circle, a ball and a cloud. For which of them can you say what $r$ is? The last one has a small dense part near the nucleus. One number for the spread does not see it.
:::

The true price is another one. Each part of a wave pays for its own room, and one percent in a room of 0.01 pm pays about
$$ \qty{0.01}{} \times \frac{\qty{38100}{eV.pm^2}}{(\qty{0.01}{pm})^2} = \qty{3.8e6}{eV}. $$
This is two and a half thousand times more than it gains. One can prove that the price is at least $\tfrac14 A/r^2$ for each part of the wave, whatever its form. The notes have the proof, and it takes five lines. Then the energy cannot go below the first line of the table, −54.4 eV. That is not the energy of hydrogen, but it is a *floor*, and a floor is all that the question of this chapter needs. An atom cannot collapse.

::: law law:col-floor (A floor for one electron) {lean="none: proved in the notes for waves that depend only on the distance; a formal proof needs integrals over all functions"}
Whatever form the wave of one electron takes, its energy in a hydrogen atom is never below $-\qty{54.4}{eV}$. The true lowest value is $-\qty{13.6}{eV}$.
:::

## What is still missing {#sec:col-still-missing}

Our sum knows one number, $r$. A real electron in an atom is spread out, and it has a chance to be at each place. So there must be a function that says how much of it is where, and an equation that finds this function. The two costs do not tell you:

- *the form of the cloud*, and so nothing about bonds, which hang on it;
- *the other levels*, and so nothing about the lines of hydrogen;
- *what two electrons do*, since they push each other away and, as P1 told you, do not share a state with the same spin.

::: figure fig:col-next-question {fig=q1-01-next-question-two-atoms width=0.9}
Two atoms of a chair. Each of them has its lowest place. Why do they not sink into each other?
:::

The last point is not a small one. A pebble of three grams has some $10^{24}$ electrons. Each atom by itself is safe, as you know now. But why does the pebble as a whole not shrink? Why do two pebbles take twice the room of one? This is a new question, and two costs do not answer it. The answer needs the principle of Pauli (@law:orb-spin-pair in P1), and Elliott Lieb wrote a review of the whole proof in 1976 [@lieb1976]. Chapter 6 has the first half of it.

::: check chk:what-this-does-not-tell
1. Which results of this chapter hang on the factor $C$, and which do not?
2. Somebody finds the lowest place of @eq:col-with-factor at 60 pm for hydrogen. Which $C$ is this, and which energy?
3. Why is Heisenberg's rule not enough to forbid the collapse?
4. Name one thing that you can measure on hydrogen and that the sum of two costs cannot give.
:::

You have a size, an energy and a list of what is missing. Now take a pencil.
