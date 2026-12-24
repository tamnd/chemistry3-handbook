---
title: Through the wall
---

The curve of the last section did a thing that no ball does. It went into the wall. How far does it get, and what happens when the wall is thinner than the tail?

## The tail {#sec:box-tail}

Inside a wall $V$ is larger than $E$, and in a flat wall both are fixed numbers. So the bend is a positive multiple of the height. Which function has a second derivative that is a positive multiple of itself? You know one from F1: $\mathrm{e}^{-\kappa x}$. Its first derivative is $-\kappa\mathrm{e}^{-\kappa x}$, and its second one is $\kappa^2\mathrm{e}^{-\kappa x}$. Put it into @eq:box-wave-equation, and $\kappa$ is fixed.

::: law law:box-decay (The tail in a wall) {evidence=xp:box-march-night lean="none: an exponential function put into the wave equation"}
Where the potential energy $V$ is flat and higher than the energy $E$, the wave function falls as
$$ \psi(x) = \psi(0)\,\mathrm{e}^{-\kappa x}, \qquad \kappa = \frac{\sqrt{2m_\mathrm{e}(V - E)}}{\hbar}. $$ {#eq:box-decay}
With energies in eV it is $\kappa = 5.12\sqrt{V - E}$ for each nanometre.
:::

The Greek letter $\kappa$ is read "kappa". One over $\kappa$ is a length. After this length the function has fallen to 37 % of its height. These lengths are small:

| $V - E$, eV | 1 | 2 | 4 | 5 | 8 | 10 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $1/\kappa$, pm | 195 | 138 | 97.6 | 87.3 | 69.0 | 61.7 |

::: figure fig:box-tail-in-the-wall {fig=q1-02-tail-in-the-wall width=0.9}
The tail in a wall for three heights of the wall above the energy. The dots mark the places where the function has 37 % of its first height. Computed.
:::

So a tail of an electron is about one atom long (@fig:box-tail-in-the-wall). That is the scale of chemistry, and it is no accident. It is why an atom feels a neighbour at the distance of a bond and hardly at three times that distance.

There is a square root in $\kappa$. A wall that is four times as high above the energy makes the tail only half as long. And the mass is under the root, too. A proton has 1836 times the mass of an electron, so its tail is 43 times shorter. Yet a proton can go through a thin hill in some reactions (@sec:pas-tunnel in P4).

## A wall with a far side {#sec:box-far-side}

Now let the wall end. At its far side the floor is low again, and $E$ is above $V$. The function arrives there with a small height that is not zero. The equation takes it from there: the curve bends toward the axis again, and it is a wave (@fig:box-thicker-wall). So there is a chance to find the electron behind the wall, where a ball with the same energy never comes. This is **tunnelling**.

::: figure fig:box-thicker-wall {fig=q1-02-thicker-wall width=0.97 interactive=thicker-wall}
An electron with 1 eV comes from the left to a wall of 5 eV. Behind the wall the wave is lower and has the same length as before. On the web page you make the wall thicker. Computed.
:::

Look closely at the wave behind the wall. It is lower, and its *wavelength is the same* as in front. The floor is the same, the bend for each height is the same, so the energy of motion is the same. The electron has lost nothing in the wall. Only the chance is smaller.

How much smaller? The chance goes with the square of the height, so it falls as $\mathrm{e}^{-2\kappa d}$ with the thickness $d$. For $V - E = 4$ eV the wall takes away a factor of 7.8 for each 0.1 nm. A full computation of the wave gives these shares of electrons that get through:

| Thickness, nm | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Share behind the wall | 0.30 | 0.042 | 0.0055 | 0.00071 | 0.000091 |

From the second step on the factor is 7.7 to 7.8. In front of it stands a number that depends on the edges of the wall. For a quick estimate the exponential is enough.

## Two wells {#sec:box-two-wells}

Put a second well near the first one, with the same width and the same depth. If they are far apart, the lowest level is there twice: once for the electron on the left, and once for the electron on the right. Now move them together, until each tail reaches into the other well.

Take two wells of 0.5 nm with walls of 5 eV. One such well has its lowest level at 0.814 eV. For two wells the pencil gives two functions (@fig:box-two-wells-share). One has the same sign in both wells, and one changes its sign in the middle.

| Wall between the wells, nm | Same sign, eV | Opposite sign, eV |
| ---: | ---: | ---: |
| 0.5 | 0.812 | 0.816 |
| 0.3 | 0.798 | 0.830 |
| 0.2 | 0.766 | 0.859 |
| 0.1 | 0.666 | 0.931 |

::: figure fig:box-two-wells-share {fig=q1-02-two-wells-share width=0.97}
Two wells of 0.5 nm with a wall of 0.2 nm between them. In the lower state the function goes across without a node, and in the higher state it has a node in the middle. The dashed line is the level of one well. Computed.
:::

Look at the lower one. Between the wells the function does not have to fall to zero, so it can be flatter everywhere. Less bend is less energy. The electron that has two wells has a lower energy than the electron in one, although neither well got deeper. It has more room.

And the other function must go through zero in the middle. It bends more and costs more. The two levels move apart when the wells come together, and at the end, with no wall left, they are the levels 1 and 2 of one well of 1 nm.

Do you see what this is? Two wells that share an electron, one level down and one level up. This is half of the story of the chemical bond, and it needs no new law. The other half is that nuclei push each other and pull the cloud toward them. Chapter 10 puts both together for the smallest molecule that there is.

## A needle over a metal {#sec:box-needle}

In P1 you saw atoms of graphite as bright spots (@fig:ato-graphite). The finger was a needle that did not touch. Between the needle and the surface is a gap, and for an electron this gap is a wall (@fig:box-needle-over-metal).

::: figure fig:box-needle-over-metal {fig=q1-02-needle-over-metal width=0.97}
The needle of a scanning tunnelling microscope over a row of atoms. The tails of the clouds overlap in the gap, and a small voltage makes the electrons go one way.
:::

::: example ex:box-needle (How sharp is the finger?)
To leave a metal an electron needs some 4 to 5 eV. Take 4.5 eV for the height of the wall above its energy. Then, with @eq:box-decay,
$$ \kappa = \sqrt{\qty{26.25}{1/(eV.nm^2)} \times \qty{4.5}{eV}} = \qty{10.87}{nm^{-1}}, \qquad \frac1\kappa = 92\ \mathrm{pm}. $$
The needle goes up by 0.1 nm. The current goes with the square of the function, so it falls to
$$ \mathrm{e}^{-2 \times \qty{10.87}{} \times \qty{0.1}{}} = \qty{0.114}{} $$
of what it was. The step of one atomic layer of a metal is about 0.2 nm high. On it the current changes by a factor of 77.
:::

::: experiment xp:box-march-night (The current over a gap)
Gerd Binnig and Heinrich Rohrer moved a metal needle toward a metal surface in Zürich and measured the current. In the night of 16 March 1981 they got their first clear exponential curve of the current against the distance. They worked at night, because vibrations move the needle. As a rule they give a factor of ten for each 0.1 nm of the gap [@binnig1986].
:::

In @fig:box-current-falls-by-ten this rule is a straight line, and its slope tells the height of the wall: a factor of ten means 5.05 eV. This is the right size for a metal.

::: figure fig:box-current-falls-by-ten {fig=q1-02-current-falls-by-ten width=0.85}
The current against the change of the gap, on a scale where each line is a factor of ten. Computed for three heights of the wall. The dashed line is the rule of Binnig and Rohrer.
:::

This is why one atom at the end of the needle does nearly all the work, and why the microscope sees atoms with a needle that is not at all sharp.

::: check chk:box-wall
1. A wall is made twice as high above the energy. Another one is made twice as thick. Which of the two stops the wave better (@fig:box-check-wall)?
2. An electron with 1 eV comes out behind a wall of 5 eV. How large is its energy of motion there?
3. Two wells are pushed together. Which of the two functions keeps the electron out of the middle?
4. The current of a needle falls to one half. By how much did the gap grow, if the wall is 4.5 eV?
:::

::: figure fig:box-check-wall {fig=q1-02-check-wall width=0.95}
For the first question. A wall, a wall that is twice as high, and a wall that is twice as thick. How low is the wave on the far side?
:::
