---
title: How large is it?
---

A cloud has no edge. Still, somebody will ask you how large a hydrogen atom is, and the answer must be a number. There are several good ones, and they differ by a factor of three. Each of them answers another question.

## Two curves for one cloud {#sec:hat-two-curves}

You saw in P1 that the densest place and the most common distance are not the same (@sec:orb-dots-in-a-shell). Now we can say it with the functions. The *density* $\psi^2$ is a chance for each small piece of room of a fixed size. For 1s it is highest at the nucleus and falls as $\mathrm{e}^{-2r/a_0}$. The other curve asks only for the distance.

::: definition def:hat-radial-distribution (Radial distribution) {lean="none: a definition"}
The **radial distribution** of a state is the function
$$ P(r) = r^2R(r)^2 = u(r)^2 . $$ {#eq:hat-radial-distribution}
The area under $P(r)$ between two distances is the chance to find the electron between them, in any direction.
:::

The factor $r^2$ is the room of a thin shell (@fig:hat-room-in-each-shell). In the middle there is hardly any room, however dense the cloud is. So $P(r)$ is zero at the nucleus for each state. It grows with the room, it falls with the density, and in between it has a hill.

::: figure fig:hat-room-in-each-shell {fig=q1-05-room-in-each-shell width=1}
Five shells of the same thickness. Below each: its room, in units of the innermost ball, the mean density of 1s in it (100 at the nucleus), and the share of the electron. The room grows, the density falls, and the share has a hill.
:::

For 1s, $P(r) = 4r^2\mathrm{e}^{-2r/a_0}/a_0^3$. Its slope is zero where $2r - 2r^2/a_0 = 0$, and so at $r = a_0$. Bohr's orbit with 53 pm has come back as the top of a hill (@fig:hat-density-and-radial).

::: figure fig:hat-density-and-radial {fig=q1-05-density-and-radial width=1}
Two curves for the state 1s. Left, the density: highest at the nucleus. Right, the radial distribution: highest at 53 pm, and zero at the nucleus. The unit on the left is one over a volume, on the right one over a length.
:::

Whenever you meet a curve with a hill and the word "orbital" beside it, look at the axis first. One over a volume: it is the density. One over a length: it is the radial distribution. More errors are made here than at any other place of this chapter.

## Shares of the cloud {#sec:hat-shares}

::: example ex:hat-inside-one-bohr (Inside or outside of 53 pm?)
Now back to your guess. We need the area under $4x^2\mathrm{e}^{-2x}$ from 0 to 1, with $x = r/a_0$. P1 gave the area without a reason (@eq:orb-inside). Here is the check. Take the function $-\mathrm{e}^{-2x}(1 + 2x + 2x^2)$. Its slope is
$$ 2\,\mathrm{e}^{-2x}(1 + 2x + 2x^2) - \mathrm{e}^{-2x}(2 + 4x) = 4x^2\,\mathrm{e}^{-2x}, $$
and that is what we want. So the area is the difference of its values at the two ends:
$$ 1 - \mathrm{e}^{-2}(1 + 2 + 2) = 1 - 5\,\mathrm{e}^{-2} = \qty{0.323}{} . $$
The electron is inside the ball of Bohr in 32 of 100 cases, and *outside* in 68.
:::

How far must you go for 90 of 100? The same formula gives 141 pm. In @fig:hat-ball-that-holds-ninety you can grow a ball around the nucleus and read the share.

::: figure fig:hat-ball-that-holds-ninety {fig=q1-05-ball-that-holds-ninety width=0.95 interactive=ball-that-holds-ninety}
The share of the electron inside a ball, for the states 1s, 2s and 2p. On the web page you choose the state and the radius.
:::

::: example ex:hat-near-the-nucleus (Who comes close to the nucleus?)
Take a ball of 100 pm, which is 1.89 bohr. The areas under $u^2$ up to this distance are:

| State | 1s | 2s | 2p | 3s | 3p | 3d |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Share inside 100 pm | 72.8 % | 5.3 % | 4.3 % | 1.4 % | 1.4 % | 0.03 % |

And within 53 pm: 32.3 % for 1s, 3.4 % for 2s and 0.37 % for 2p. So close to the nucleus an electron in 2s is nine times as frequent as one in 2p. The extra wall keeps the p function out. In an atom with more electrons it is this small share that sees the full charge of the nucleus.
:::

## The average distance {#sec:hat-average-distance}

For an average you multiply each distance by its chance and add. So $\langle r\rangle$ is the area under $r\,P(r)$. All areas of this kind have the same form, and one rule does them all.

::: derivation der:hat-areas (The area under a power times a falling exponential) {lean="none: a rule of calculus"}
Call $I_k$ the area under $x^k\mathrm{e}^{-cx}$ from 0 without end. The function $x^k\mathrm{e}^{-cx}$ has the slope $k\,x^{k-1}\mathrm{e}^{-cx} - c\,x^k\mathrm{e}^{-cx}$. For $k$ from 1 on, the function begins at zero and ends at zero, so the area under its slope is zero. Therefore $c\,I_k = k\,I_{k-1}$. The first area is $I_0 = 1/c$ (@eq:are-endless), and step by step
$$ \int_0^\infty x^k\,\mathrm{e}^{-cx}\,\mathrm{d}x = \frac{k!}{c^{k+1}}. $$ {#eq:hat-areas}
:::

::: example ex:hat-average-distances (Six average distances)
For 1s, in units of $a_0$: $P = 4x^2\mathrm{e}^{-2x}$, so $\langle x\rangle = 4 \times 3!/2^4 = 1.5$. That is 79.4 pm, farther out than the hill at 52.9 pm, because the long tail pulls the average outward.

For 2p: $P = \frac{1}{24}x^4\mathrm{e}^{-x}$, so $\langle x\rangle = \frac{1}{24} \times 5! = 5$, or 265 pm. The other states go in the same way:

| State | 1s | 2s | 2p | 3s | 3p | 3d |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $\langle r\rangle$, in $a_0$ | 1.5 | 6 | 5 | 13.5 | 12.5 | 10.5 |
| $\langle r\rangle$, pm | 79 | 318 | 265 | 714 | 661 | 556 |

They all follow $\langle r\rangle = \frac{a_0}{2Z}\left[3n^2 - \ell(\ell + 1)\right]$. We have tested this for the six states and tell it for the others.
:::

::: figure fig:hat-six-radial-distributions {fig=q1-05-six-radial-distributions width=1}
The radial distributions of six states, with the outer hill (a line up from the axis) and the average distance (a triangle). In each level the s state has its average farthest out, and it is also the one with small hills close to the nucleus.
:::

Look at the row once more. In one level the s state is *farther out* in average than the d state, and it comes *closer* to the nucleus, too. Both are true. An s electron goes on long trips and also comes home.

::: example ex:hat-behind-the-limit (Where a ball could not be)
A ball with the energy −13.6 eV has to turn back where the pull by itself is −13.6 eV. This is at $1.440/13.606 = 0.1058$ nm, which is two Bohr radii. How often is the electron of 1s farther out? With $x = 2$ in the formula of @ex:hat-inside-one-bohr the share outside is $\mathrm{e}^{-4}(1 + 4 + 8) = 0.238$.

In 24 of 100 cases the electron is where a ball could not go. It is the tail in a wall of Chapter 2, and no small one. In 2s it is 19 %, and in 3d 5 %. (The limit lies at $2n^2$ Bohr radii, so it moves out with each level.)
:::

## The units of this trade {#sec:hat-units}

Two numbers have come back again and again: the length $a_0$ and the energy 13.6 eV. All of quantum chemistry is written in such numbers, and from the next chapter on this book does it, too.

::: definition def:hat-atomic-units (Atomic units) {lean="none: a choice of units"}
In **atomic units** the mass of the electron, its charge, $\hbar$ and $4\pi\varepsilon_0$ have the value 1. The unit of length is the *bohr*, $a_0$ = 52.918 pm. The unit of energy is the *hartree*, $E_\mathrm{h} = \hbar^2/m_\mathrm{e}a_0^2$ = 27.2114 eV = 2625.5 kJ/mol.
:::

In these units @eq:hat-wave-equation has no constants left. Half the bend, the pull $Z/r$, and that is all:
$$ -\tfrac12\left(\frac{\partial^2\psi}{\partial x^2} + \frac{\partial^2\psi}{\partial y^2} + \frac{\partial^2\psi}{\partial z^2}\right) - \frac Zr\psi = E\psi, \qquad E_n = -\frac{Z^2}{2n^2}\,E_\mathrm{h}. $$ {#eq:hat-atomic}

::: figure fig:hat-two-rulers {fig=q1-05-two-rulers width=1}
Two pairs of rulers, one for lengths and one for energies. Go up or down to change the unit.
:::

::: example ex:hat-change-units (Both ways)
A program for molecules prints a bond length of 1.401 bohr. In picometres it is $1.401 \times 52.918 = 74.1$ pm: the bond of $\ce{H2}$. It prints an energy difference of 0.1745 hartree. That is $0.1745 \times 27.2114 = 4.75$ eV, or $0.1745 \times 2625.5 = 458$ kJ/mol: about the price of this bond, before the vibration is taken off.

The other way: a bond of 154 pm has $154/52.918 = 2.91$ bohr. A chemist's error of 4 kJ/mol is 0.0015 hartree. That is a small number, and programs have to be right in the *fourth* place behind the point to be of use.
:::

::: pitfall pit:hat-half-a-hartree (Half a hartree)
The energy of hydrogen is −0.5 hartree and not −1. The unit was chosen so that the *pull* at one bohr is −1. The energy of motion in 1s is +0.5, the average energy of the pull is −1, and the sum is −0.5. An older unit, the rydberg, is half as large, 13.6 eV. When a number is wrong by a factor of two, look here first.
:::

The numbers of the pitfall are an example of a rule. In each state of hydrogen the average of $1/r$ is $1/n^2$ in atomic units. So the average pull is $-1/n^2$, twice the total energy, and the energy of motion is $+1/2n^2$. The electron pays one half of what the pull gives. @exr:hat-half-rule asks you to show it, and Chapter 1 told why.

::: check chk:hat-size
1. Look at @fig:hat-check-share. Which of the two shaded areas is larger? What do you call the two areas?
2. In which state is the electron farther out in average, 3d or 3s? Which one is more often within 100 pm?
3. The density of 1s at the nucleus is $1/\pi a_0^3$. Then why is $P(0) = 0$?
4. How much is one hartree in kJ/mol, and how many of them does it take to pull the electron off $\ce{He+}$?
:::

::: figure fig:hat-check-share {fig=q1-05-check-share width=0.8}
For the first question. The radial distribution of 1s, cut at 53 pm.
:::
