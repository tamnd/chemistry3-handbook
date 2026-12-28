---
title: The Sixth Power
---

Hang two pendulums of the same length on one loose string and push the first. After a while it stands still, and the second one swings. Nobody threw anything from one to the other. The string carried a small pull, again and again, in the right beat.

Two molecules do something similar, and their string is an electric field.

## Two small antennas {#sec:rul-antennas}

An excited molecule that can glow has a cloud of electrons that can swing. This is its transition dipole (@def:jmp-transition-dipole). A swinging charge has a field around it, and the field swings in the same beat. A molecule in the neighbourhood feels it. If it has a jump with the same beat, it is pushed each time at the right moment, and it can take the energy over.

::: figure fig:rul-antennas {fig=p9-07-two-small-antennas width=1}
Two small antennas. The field of the giver is strong close to it and falls quickly. The taker stands in this near field. The waves that would fly away as light are hundreds of nanometres long, far longer than the whole picture is wide. A drawing.
:::

You know such pairs from the kitchen and the house. The coil in an electric toothbrush sits a few millimetres from another coil in its stand. Energy goes over, and no radio wave has to fly through the room. Carry the brush into the next room, and it is not charged. Near an antenna there is a field that never leaves it. It is much stronger than the wave there, and it ends much sooner.

How soon? The energy between two dipoles falls with the third power of the distance (@eq:sti-two-dipoles). But we need a rate, that is a chance for each second. A chance goes with the *square* of what brings it about (@sec:jmp-square). The third power, taken twice, is the sixth.

::: figure fig:rul-third-power-twice {fig=p9-07-third-power-twice width=1}
Why the sixth power. At twice the distance the pull between two dipoles is one eighth. The rate goes with its square, and this is one sixty-fourth.
:::

This is no proof. The full derivation needs the quantum theory of two molecules, and we do not give it. Theodor Förster worked it out, and he published it in 1948 [@forster1948]. The result is short.

:::: law law:rul-forster (Förster's law) {evidence=xp:rul-tuned-overlap lean="none: a law of nature, from the quantum theory of two dipoles"}
An excited molecule can hand its energy to a neighbour without a photon and without a touch, through the field between two transition dipoles. This is **Förster energy transfer**. Its rate constant falls with the sixth power of the distance $r$ between the two:

$$ k_\mathrm{T} = \frac{1}{\tau_0}\left(\frac{R_0}{r}\right)^6 . $$ {#eq:rul-rate}

Here $\tau_0$ is the lifetime of the giver without a taker, and $R_0$ is a distance that belongs to the pair.
::::

Look at the form of the law. It compares. In front stands $1/\tau_0$, the sum of all the old ways out. Behind it stands a pure number that says how many times faster the new way is. At $r = R_0$ this number is one. Then the jump is as fast as all the rest together, and one half of the molecules takes it.

::: definition def:rul-forster-distance (Förster distance)
The **Förster distance** $R_0$ of a pair is the distance at which one half of the energy jumps. For most pairs that people use it lies between 2 and 10 nm [@mathur2023].
:::

Three warnings about this sign. It is not the size of a molecule. It belongs to a *pair*: the same giver has another $R_0$ with another taker. And it has nothing to do with the bond length that was called $R_0$ in P5.

In English the event is often called FRET. The F stands for Förster. Some people read it as "fluorescence", and that is a trap, for the fluorescence is just what does *not* jump.

## From a rate to a share {#sec:rul-share}

Now the race. The jump is one more door, and we know its width.

::: derivation der:rul-share (The share at a distance) {lean="none: one rate put into a share"}
**What we want.** The share $\Phi_\mathrm{T}$ of the excited givers that hand their energy on, when the taker stands at the distance $r$.

**Step 1.** The share is the rate constant of the jump divided by the sum of all (@eq:rul-share-of-rates).

**Step 2.** Put in @eq:rul-rate. Each term has the factor $1/\tau_0$, and it drops out:
$$ \Phi_\mathrm{T} = \frac{(R_0/r)^6}{1 + (R_0/r)^6} . $$

**Step 3.** Multiply above and below by $(r/R_0)^6$:
$$ \Phi_\mathrm{T} = \frac{1}{1 + (r/R_0)^6} . $$ {#eq:rul-share}

**Check.** For $r = 0$ the share is one, for $r = R_0$ it is one half, and for a large $r$ it goes to zero.
:::

Only the ratio $r/R_0$ counts. The lifetime is gone from the formula, for it stood in the rate of the jump and in the rates of the rivals alike.

::: example ex:rul-near-and-far (Near and far)
*The question.* How large is the share at 0.5, 0.8, 1, 1.25 and 2 times the Förster distance?

*Guess first.* At one half the distance the jump should win easily. At twice the distance it should lose.

*Work.* Take the ratio to the sixth power, add one, and turn the number upside down.

| $r/R_0$ | 0.5 | 0.8 | 1 | 1.25 | 2 |
| --- | ---: | ---: | ---: | ---: | ---: |
| $(r/R_0)^6$ | 0.0156 | 0.262 | 1 | 3.81 | 64 |
| share $\Phi_\mathrm{T}$ | 0.985 | 0.79 | 0.50 | 0.21 | 0.015 |

Table: The share that jumps at five distances.

*Look back.* From 0.8 to 1.25 the distance grows by a little more than one half of itself. The share falls from 79 to 21 of a hundred. Farther in and farther out hardly anything happens.
:::

Take out your prediction. At twice the distance it is $1/65$, less than a fiftieth. If you said "a quarter", you were thinking of light that spreads. If you said "a sixteenth", you had a power, but too small a one. If you said $1/64$, you forgot that the giver has other ways out. You were nearly right.

::: figure fig:rul-curve {fig=p9-07-sixth-power-curve width=1 interactive=sixth-power-curve}
The share that jumps against the distance, for a pair with $R_0$ = 5.85 nm. Computed with @eq:rul-share, a model. On the web page you move the taker and choose the Förster distance.
:::

## All or nothing, with a slope between {#sec:rul-all-or-nothing}

::: figure fig:rul-all-or-nothing {fig=p9-07-all-or-nothing width=1}
The curve has three parts. Below 0.7 $R_0$ nearly all of the energy jumps, and above 1.4 $R_0$ nearly nothing. Only in between does the share tell you the distance. A model.
:::

A sixth power is a harsh thing. A share of 0.9 belongs to 0.69 $R_0$, and a share of 0.1 to 1.44 $R_0$. All that lies between "nearly always" and "hardly ever" fits into a factor of two in the distance. Is that good or bad?

For somebody who wants to hand energy on it is good. A plant can put its pigments side by side and be sure that the energy goes over. Two molecules that are 20 nm apart will not disturb each other at all.

For somebody who wants a ruler it is both. A steep slope gives a sharp reading. But such a ruler has a beginning and an end, like one of wood. A share of 0.99 says "near" and no more.

::: example ex:rul-clock (Reading a clock)
*The question.* The protein mTurquoise2 glows with a lifetime of 4.0 ns [@fpbasemturquoise2026]. What does its lifetime become with a taker at the distance $R_0$? And at one half of $R_0$?

*Work.* At $R_0$ the jump has the rate constant $1/\tau_0 = 0.25\ \mathrm{ns^{-1}}$. The sum is 0.50, and the lifetime is 2.0 ns.

At $R_0/2$ the jump is $2^6 = 64$ times as fast as the rest: $16\ \mathrm{ns^{-1}}$. The sum is 16.25, and the lifetime is 0.062 ns, or 62 ps.

*Look back.* The jump itself takes no fixed time. It is a chance for each moment, like the other ways. At $R_0/2$ the giver waits 62 ps on average, and then nearly always the energy is gone.
:::

::: figure fig:rul-check-double {fig=p9-07-check-double-the-distance width=0.95}
For @chk:rul-double. Four people have drawn how the share falls with the distance. All four agree that it is one half at $R_0$.
:::

::: check chk:rul-double
1. Which of the four curves in @fig:rul-check-double is right? Test it at $2R_0$ and at $R_0/2$.
2. One person has drawn $\left(R_0/r\right)^6/2$. Where does this formula fail, and why can you see it without a measurement?
3. In a tube $\Phi_\mathrm{T}$ = 0.50. The distance is made 10 percent smaller. Is the new share about 0.55, 0.65 or 0.95?
:::
