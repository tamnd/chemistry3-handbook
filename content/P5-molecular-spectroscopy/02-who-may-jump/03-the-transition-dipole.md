---
title: The Transition Dipole
---

How far does the cloud slosh? This is the question of this section, and its answer is one number for each pair of states. From it comes how strong a line is and how long an excited molecule lives.

## Three functions and one area {#sec:jmp-three-functions}

Take the density of the mixture and ask for the mean place. The two parts that stand still give the middle. The part that swings gives
$$ \langle x\rangle = \frac L2 + x_{21}\cos\frac{2\pi(E_2-E_1)t}{h}, \qquad x_{21} = \int \psi_2\,x\,\psi_1\,\mathrm{d}x. $$ {#eq:jmp-mean-place}
The integral has three factors: the state from which the electron comes, the place, and the state to which it goes. At each place you multiply three numbers, and you add up over all places. The result is a length. It says how far the mean place goes to each side of the middle (@fig:jmp-three).

::: figure fig:jmp-three {fig=p5-02-three-functions-one-product width=1}
From top to bottom: state 1, the place counted from the middle, state 2, and the product of the three. The area of the product, with its sign, is the number that counts.
:::

Times the charge it is a dipole. For a molecule with many charges one adds over all of them.

::: definition def:jmp-transition-dipole (Transition dipole)
The **transition dipole** of two states $i$ and $f$ is
$$ \boldsymbol\mu_{fi} = \int \psi_f^{*}\,\hat{\boldsymbol\mu}\,\psi_i\,\mathrm{d}\tau, $$ {#eq:jmp-transition-dipole}
where $\hat{\boldsymbol\mu}$ is the sum of each charge times its place. It has a size, in debye, and a direction.
:::

Do not mix it up with the dipole of a state. With the same state on both sides, $\boldsymbol\mu_{ii}$ is the ordinary dipole, which stands still. The transition dipole belongs to *two* states, and it is the dipole of the swing between them. A state may have no dipole at all, and the way out of it may still have a large one.

Does the choice of the zero matter? Count the place from the wall or from the middle: $x$ changes by a fixed number $c$. The integral changes by $c\int\psi_2\psi_1\,\mathrm{d}x$, and this area is zero, because two different states are at right angles (@eq:ope-orthogonal). So the answer stays.

## The numbers of the box {#sec:jmp-box-numbers}

::: example ex:jmp-box-one-to-two (Three jumps in a box)
For the box all these areas can be worked out. With $\psi_j = \sqrt{2/L}\,\sin(j\pi x/L)$ the result is
$$ x_{kj} = -\frac{8jk\,L}{\pi^2(j^2-k^2)^2} \quad\text{if } j + k \text{ is odd, and } 0 \text{ if it is even.} $$ {#eq:jmp-box-area}

*From 1 to 2.* $8 \cdot 1 \cdot 2/(\pi^2 \cdot 3^2) = 16/(9\pi^2) = 0.180$. The cloud goes 0.180 of the length of the box to each side.

*From 1 to 3.* The sum $1 + 3$ is even, so the area is zero.

*From 1 to 4.* $8 \cdot 1 \cdot 4/(\pi^2 \cdot 15^2) = 0.0144$. This is not zero, but it is 12.5 times smaller than for 1 to 2. We shall see that the square counts. So with light of the same strength this line is $12.5^2 = 156$ times weaker.

*Look back.* The answer to the question at the start of the chapter is "no" and "yes, but weakly". The minus sign has no meaning here, because a function may be turned over as a whole.
:::

@fig:jmp-areas shows why. In the product for 1 to 2 the areas on both sides of the middle have the *same* sign, and they add up. In the product for 1 to 3 they have opposite signs and the same size.

::: figure fig:jmp-areas {fig=p5-02-area-of-the-product width=1}
The product of lower state, place and upper state, for 1 to 2 and for 1 to 3. The place is counted from the middle. Shaded: areas with plus and with minus.
:::

::: example ex:jmp-dye-in-debye (A dye as a box)
The electrons in the chain of a dye behave roughly like electrons in a box (@sec:box-chain). Let the box be 1 nm long, with states 1, 2 and 3 filled. The first jump goes from 3 to 4. @eq:jmp-box-area gives
$$ \frac{8 \cdot 3 \cdot 4}{\pi^2 \cdot 7^2} \times \qty{1}{nm} = \qty{0.1985}{nm}. $$
One elementary charge that is moved by 1 nm makes a dipole of 48.03 D. So the transition dipole is $0.1985 \cdot 48.03 = 9.53$ D.

*Look back.* This is five times the dipole of water. It belongs to no state. It is the size of the swing.
:::

## The arrow has a direction {#sec:jmp-direction}

The box has only one direction. A molecule has three, and the transition dipole is an arrow in it. In a long dye the arrow lies along the chain. Light whose field points along the arrow has the full grip. Light whose field stands across finds nothing. In between only the shadow of the arrow counts, $\mu\cos\theta$ (@fig:jmp-arrow).

::: figure fig:jmp-arrow {fig=p5-02-arrow-of-the-dipole width=1}
The same flat molecule three times, with the arrow of its transition dipole and the direction of the field. The number is the share of the full strength, $\cos^2\theta$.
:::

In a gas or a liquid the molecules lie in all directions. The mean of $\cos^2\theta$ over all directions is $\tfrac13$, because the squares of the three shadows along $x$, $y$ and $z$ add up to the full square, and no direction is special. This third stands in all formulas for gases. In a stretched film with dye in it, or in a leaf, the arrows may lie in order. Then the colour depends on how you turn the light.

## The rate goes with the square {#sec:jmp-square}

::: law law:jmp-rate-goes-with-the-square (Rate and square) {evidence=xp:jmp-oh-in-a-trap lean="none: a law of nature, from the theory of light and matter in P16"}
The rate of a jump by light between two states is proportional to $\lvert\boldsymbol\mu_{fi}\rvert^2$. This holds for the way up, for the way down that light calls, and for the way down by itself. It holds for weak light: few molecules may jump during the time in which a molecule swings in step with the light, until a neighbour hits it, for example.
:::

Why the square? The dipole counts twice. A larger dipole mixes the upper state in with a larger amplitude, and the chance is the square of an amplitude (@law:ope-shares). For the light that goes out you know the reason from waves: twice the swing makes twice the field, and four times the energy.

::: derivation der:jmp-life (How long an excited state lives) {lean="none: a formula of the theory of light, with one factor taken from P16"}
Begin with an aerial. A dipole that swings with the frequency $\nu$ and goes up to $p$ on each side sends out the power
$$ P = \frac{(2\pi\nu)^4\,p^2}{12\pi\varepsilon_0c^3}. $$ {#eq:jmp-aerial}
This is a law of electricity, from the time before the quanta. (Physics 3.0 derives it.) A photon has the energy $h\nu$. So $P/h\nu$ tells how many photons leave in a second.

Which $p$ belongs to a molecule? The swing of an equal mixture goes up to $\mu_{ul}$. But a molecule in the upper state is not an equal mixture, and the old law cannot answer. The full theory says: put in $p = 2\mu_{ul}$. We take this factor from P16. The rest is multiplication:
$$ A_{ul} = \frac{16\pi^3\nu^3}{3\varepsilon_0hc^3}\,\lvert\mu_{ul}\rvert^2. $$ {#eq:jmp-life}
$A_{ul}$ is the chance in each second that the upper state $u$ falls to the lower state $l$. If there is no other way down, the mean life is $\tau = 1/A_{ul}$.
:::

For work with numbers put the wavenumber in cm⁻¹ and the dipole in debye. Then
$$ A_{ul} = \qty{3.136e-7}{}\;\mathrm{s^{-1}} \times \left(\frac{\mu_{ul}}{\mathrm D}\right)^2 \left(\frac{\tilde\nu}{\mathrm{cm^{-1}}}\right)^3. $$ {#eq:jmp-handy}

::: example ex:jmp-life-of-a-shake (The life of a shake)
Hydrogen chloride falls from its first shaking level to the lowest one with 2886 cm⁻¹ and 0.072 D. Then
$$ A = \qty{3.136e-7}{} \cdot \qty{0.072}{}^2 \cdot 2886^3 = \qty{39}{s^{-1}}, $$
and the life is 26 ms. *Look back.* Is this long? The bond shakes once in 11.6 fs. So the molecule shakes about two million million times before its light goes out. In a real gas it hits another molecule long before, and gives its energy away without light.
:::

::: example ex:jmp-life-of-lyman (The life of an electron up high)
A hydrogen atom falls from 2p to 1s with light of 121.567 nm, which is 82,259 cm⁻¹. The integral with the two functions gives 0.745 of a Bohr radius, or 1.893 D. So
$$ A = \qty{3.136e-7}{} \cdot \qty{1.893}{}^2 \cdot \qty{82259}{}^3 = \qty{6.26e8}{s^{-1}}, $$
and the life is 1.60 ns.
:::

The tables of the National Institute of Standards and Technology give $6.265 \times 10^8$ s⁻¹ for this jump [@kramida2024]. Our sum agrees with it to one part in a thousand. But this number of the tables is itself a calculation. Is there a life that was watched?

::: experiment xp:jmp-oh-in-a-trap (A molecule that waits in the dark)
In 2005 a group in Berlin and Nijmegen slowed down OH, a molecule of one oxygen and one hydrogen atom, until it stood nearly still. They held it in a trap made of electric fields, in a vacuum, in its first shaking state. Nothing touched the molecules there. The group counted how many were left after different times. The life of the shake came out as 59.0 ms, with an uncertainty of 2.0 ms. From the transition dipole, worked out from the clouds of the electrons, they had calculated 57.7 ms, with an uncertainty of 1.0 ms [@vandemeerakker2005].
:::

Here the right side of @eq:jmp-life and its left side come from two different places. They meet.

## The colour has the third power {#sec:jmp-cube}

Between the shake and the electron there is a factor of 16 million in the life. The dipoles explain only a factor of 700 of it. The rest is the colour. In @eq:jmp-life the frequency stands with the third power.

::: example ex:jmp-nu-cubed (The same dipole in two regions)
Give a molecule 1 D for a turning jump at 3.8 cm⁻¹ and 1 D for a jump of an electron at 25,000 cm⁻¹. The rates differ by
$$ \left(\frac{\qty{25000}{}}{\qty{3.8}{}}\right)^3 = \qty{2.8e11}{}. $$
The turning molecule would wait 16 hours, and the electron 0.2 µs.
:::

This is why the word "light" has such different faces. Molecules lifted by ultraviolet light glow within nanoseconds. Molecules that turn faster than their neighbours almost never glow by themselves. They get rid of their energy when they hit something. @fig:jmp-life-map shows lives over the whole range, and @fig:jmp-four-regions puts four of them into a table.

::: figure fig:jmp-life-map {fig=p5-02-from-dipole-to-life width=1}
The life against the wavenumber, for transition dipoles of 0.1, 1 and 10 D. Computed with the formula of this section. Both scales go in powers of ten.
:::

::: figure fig:jmp-four-regions {fig=p5-02-same-dipole-other-colour width=1}
One dipole of 1 D in four regions of light. The energies are given as wavenumbers.
:::

::: check chk:jmp-which-is-longer
@fig:jmp-check-longer shows two molecules, each with an upper and a lower state, and the size of the transition dipole.

1. Which upper state lives longer in molecule A and B?
2. By which factor?
3. What would you change to make the two lives equal?
:::

::: figure fig:jmp-check-longer {fig=p5-02-check-which-is-longer width=0.9}
For the question. The heights of the levels are drawn to scale, and the numbers are invented.
:::

## From the area to the dipole {#sec:jmp-area}

For the way up one measures how much light is gone. Chapter 1 gave each molecule a target for the light, in cm². Add up the target over the whole line, along the axis in cm⁻¹, and you have the *area of the line*, in cm² times cm⁻¹, which is cm. It is a property of the molecule, and not of the tube. For a gas with nearly all molecules in the lower state,
$$ \text{area} = \frac{2\pi^2\tilde\nu}{3\varepsilon_0hc}\,\lvert\mu_{ul}\rvert^2 = \qty{4.162e-19}{}\;\mathrm{cm} \times \frac{\tilde\nu}{\mathrm{cm^{-1}}}\left(\frac{\mu_{ul}}{\mathrm D}\right)^2. $$ {#eq:jmp-area}

Here is the third again, for the directions, and here is the square. The formula is a bridge with two directions. Theory comes from the right with a dipole and says how dark a line will be. A measurement comes from the left. The shaking band of carbon monoxide has the area 1.032 × 10⁻¹⁷ cm at 2143 cm⁻¹ [@exomolco]. So its transition dipole is
$$ \mu = \sqrt{\frac{\qty{1.032e-17}{}}{\qty{4.162e-19}{} \cdot 2143}}\;\mathrm D = \qty{0.108}{}\;\mathrm D. $$
For hydrogen chloride the same sum gives 0.072 D from 6.27 × 10⁻¹⁸ cm at 2886 cm⁻¹ [@exomolhcl]. So the first table of this chapter was a table of two transition dipoles, in disguise.
