---
title: The cloud
---

An electron in an atom has no path. But it can still be found, and each time it is found in one place. In this section we collect these places.

## Ten thousand dots {#sec:orb-ten-thousand-dots}

Take a hydrogen atom in its lowest level and ask it one question: where is your electron? You get one answer, one dot. Do not ask the same atom again, because the question has disturbed it. Take a fresh atom, and ask it the same. Do this with 10,000 atoms that are all alike. Then draw all the dots in one picture, with the nucleus of every atom at the same point.

This is an experiment on paper. Nobody has done it in this simple way, and the dots of @fig:orb-dots-make-a-cloud come from a computer. It threw them by chance, with the chances that the theory gives.

::: figure fig:orb-dots-make-a-cloud {fig=p1-06-dots-make-a-cloud width=1}
The place of the electron in 1, 10, 100 and 10,000 hydrogen atoms, seen from the front. **Simulated.** Each frame is 460 pm wide, and the mark in the middle is the nucleus, far too large.
:::

You know this from the two slits. One dot says next to nothing. Ten dots look like an accident. After 10,000 dots there is a cloud, round, thick in the middle and thin outside, and the next 10,000 atoms would give the same one. The rule is not in the single dot. It is in the crowd.

What happens between two dots? The question sounds harmless, and it has no answer. There was no motion from dot 1 to dot 2, for each dot belongs to another atom. So never join the dots by a line. A line would be a path, and we have thrown the paths out.

## The wave and its square {#sec:orb-the-wave-and-its-square}

What makes the chances? A wave again. In the box of @sec:orb-only-some-waves-fit it was tied at the walls. In the atom there are no walls. The pull of the nucleus holds the wave together, and far out it fades to nothing. Its height at each place is a number with a sign, written $\psi$ and spoken "psi". The rule that gives $\psi$ for every place around the nucleus is called a **wave function**. In 1926 Erwin Schrödinger found the equation for it.

And how do you get from a wave to a dot? Soon after, Max Born gave the answer. He took over an idea that Einstein had used for light. Where the wave of light is strong there are many photons, and "strong" is measured by the square of the height. So let the square of $\psi$ be the chance to find an electron [@born1954, p. 262].

::: definition def:orb-density (Electron density) {lean="none: a definition, with nothing to prove"}
The **electron density** at a place is $\psi^2$. It is the chance to find the electron in a small piece of room there, divided by the size of this piece.
:::

The square is never negative, as a chance must be. A density is a chance *for each bit of room*, as a price can be for each kilogram. To get the chance itself, multiply by the size of the bit. For the lowest level of hydrogen the theory gives
<!-- chb:allow U002 the unit of the wave function has the power -3/2, and the registry of symbols takes whole powers -->
$$ \psi^2 = \frac{1}{\pi a_0^3}\, \mathrm{e}^{-2r/a_0}. $$ {#eq:orb-one-s}

Here $r$ is the distance from the nucleus, and $a_0 = \const[3]{a_0}$, or 53 pm, is the radius of Bohr's first circle (@sec:lin-a-picture-with-a-hole). The power of $\mathrm{e}$ says that each step outward divides the density by the same factor. With each further 53 pm this factor is $\mathrm{e}^2 = 7.4$. Only the distance counts, not the direction, so the cloud is round.

::: example ex:orb-small-cube (Ten picometres each way)
A little cube with edges of 10 pm lies at the distance $a_0$ from the nucleus. How often is the electron in it? The density there is
<!-- chb:allow U002 the unit of the wave function has the power -3/2, and the registry of symbols takes whole powers -->
$$ \psi^2 = \frac{\mathrm{e}^{-2}}{\pi \times \const[4]{a_0}^3} = \qty{2.91e-7}{pm^{-3}}. $$
The cube has $\qty{1000}{pm^3}$. So the chance is $2.9\times10^{-4}$. Of 10,000 dots you will find about three in the cube. With the same cube around the nucleus you would find about 18. This is less than 7.4 times as many, since the density falls already inside the cube.
:::

@fig:orb-density-as-shade cuts a thin slice out of the cloud and draws the density along a line through the nucleus. The dots are the same fact as the curve. Where the curve is high the dots are thick.

::: figure fig:orb-density-as-shade {fig=p1-06-density-as-shade width=0.85}
Above, dots from a slice 16 pm thick. **Simulated.** Below, the density $\psi^2$ along the black line. The highest point is at the nucleus.
:::

## The rule for the dots {#sec:orb-the-rule-for-the-dots}

A wave function for one electron in an atom is called an **orbital**. The word sounds like "orbit", and this is a trap. An orbit is a line that something runs along. An orbital is no line, and nothing runs along it. It is not a box either, in which the electron sits, and not a road with borders. *The orbital is not a place. It is the rule for the dots.*

Keep the three words apart. The orbital is $\psi$, the wave. The density is $\psi^2$, the chance for each bit of room. The cloud is a picture of the density, with dots or with shade.

Does the cloud mean that the electron is smeared out like fog? Every time it is found, it is found whole, with all its mass and all its charge in one dot. Nobody has ever caught a quarter of it. But a neighbour that comes near for a long time feels the pushes and pulls of all the dots together. For such a neighbour the charge is spread like the cloud. You will use this in Chapter 9, when two clouds meet.

One more thing about a cloud in one level: it does not change with time. Ask the atoms today or in a thousand years, and the picture is the same. In @sec:lin-a-picture-with-a-hole the electron on its circle had to send out light and fall, as every charge does that runs round. In the cloud nothing runs round. There is no path that could shrink.

::: check chk:the-cloud
1. Somebody joins the ten dots of the second frame in @fig:orb-dots-make-a-cloud by a line and calls it the path of the electron. What is wrong?
2. At one place $\psi$ is $-0.002$ and at another place it is $+0.002$, in the same unit. Where is the electron found more often?
3. By which factor does the density fall from the nucleus to a distance of 106 pm?
4. Put these words in the right gaps: orbital, density, cloud. "The ... is a wave. Its square is the .... A picture of this square is the ...."
:::
