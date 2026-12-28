---
title: Balls, Sticks and Crooked Ones
---

A stick turns in one way only: end over end. Most molecules are no sticks. Take one in your mind, give it a push, and it may roll, tumble or spin like a top. What does its comb look like then?

## Three axes, three numbers {#sec:rgd-three-axes}

Each body has three special axes through its middle of mass, at right angles to each other. Around one of them it is easiest to turn, and around another one it is hardest. So a molecule has three moments of inertia, and with @eq:rgd-constant three constants, $\tilde A$, $\tilde B$ and $\tilde C$, from the largest to the smallest. How many of them are equal is all that counts (@fig:rgd-four-shapes).

- **A straight molecule**, like $\ce{CO2}$: two are equal, and around the long axis there is as good as nothing that could turn.
- **A top**, like $\ce{NH3}$: two are equal and the third is different.
- **A ball**, like $\ce{CH4}$: all three are equal.
- **A crooked one**, like $\ce{H2O}$: all three are different.

::: figure fig:rgd-four-shapes {fig=p5-03-four-shapes width=1 interactive=four-shapes}
Carbon dioxide, ammonia, methane and water with their three axes. Equal axes have the same kind of line. The molecules are drawn from their measured shapes.
:::

(Ammonia is a gas that burns the eyes and the lungs, and methane burns and can explode with air. Again we need only numbers.)

::: definition def:rgd-symmetric-top (Symmetric top) {lean="none: a definition"}
A **symmetric top** is a molecule with two equal moments of inertia and a third one that is different and not zero.
:::

A molecule that is not straight and has an axis of threefold or higher order is always such a top or a ball. You can see it from the shape, without any number.

::: definition def:rgd-asymmetric-top (Asymmetric top) {lean="none: a definition"}
An **asymmetric top** is a molecule with three different moments of inertia.
:::

## A top with two numbers {#sec:rgd-top}

The energy of a turning body is made of three parts, one for each axis: $L_a^2/2I_a + L_b^2/2I_b + L_c^2/2I_c$. For a top this can be sorted in two lines.

::: derivation der:rgd-top-levels (The levels of a symmetric top)
Call the special axis $c$, and let the other two have the moment $I_b$. Then
$$ E = \frac{L_a^2 + L_b^2}{2I_b} + \frac{L_c^2}{2I_c} = \frac{L^2 - L_c^2}{2I_b} + \frac{L_c^2}{2I_c}. $$
The length of the angular momentum is known from Q1, $L^2 = \hbar^2J(J+1)$. Its part along the axis of the *molecule* must be a whole number of packets too, because the wave must close after one turn around this axis. We call the number $K$, so $L_c = K\hbar$. The part cannot be longer than the whole, so $K$ goes from $-J$ to $J$. Divide by $hc$:
$$ \tilde F(J,K) = \tilde B\,J(J+1) + (\tilde C - \tilde B)\,K^2 . $$ {#eq:rgd-top}
:::

So $J$ says how much the molecule turns, and $K$ says how much of it goes around its own axis. With $K$ = 0 the top tumbles end over end. With $K = J$ it nearly spins around its axis. Plus and minus $K$ are the two senses of the spin, and they have the same energy.

For ammonia $\tilde B$ = 9.947 and $\tilde C$ = 6.228 cm⁻¹ [@jplcatalog2026]. Ammonia is a flat top, with the three hydrogen atoms far from the axis. So it is harder to spin than to tumble, $\tilde C$ is smaller than $\tilde B$, and a level with a large $K$ lies lower (@fig:rgd-ammonia-levels). For a long top such as $\ce{CH3Cl}$ it is the other way round.

::: figure fig:rgd-ammonia-levels {fig=p5-03-top-with-two-numbers width=1}
The levels of ammonia up to $J$ = 3, one column for each $K$. The arrows are the lines: they go up inside a column and never from one to another. The lengths of all arrows with the same $J$ are equal. Calculated with @eq:rgd-top for a stiff molecule. The small splitting from the umbrella is left out.
:::

What does the light see? The dipole of ammonia lies *on* the axis. Spin the molecule around this axis, and the dipole does not move. The light has nothing to hold on to, so it cannot change $K$. It can change $J$ by one. Put this into @eq:rgd-top, and the part with $K$ goes away:
$$ \tilde\nu = 2\tilde B\,(J+1). $$
It is the comb of a stick again. The second number $\tilde C$ does not show at all. This is a warning: *a clean comb does not prove that a molecule is straight.*

Look at the real teeth with a sharper instrument, and each of them is split. There are two reasons. A top that spins fast around its axis is stretched in another way than one that tumbles, so the lines with different $K$ move apart a little. And ammonia does something odd: its pyramid can turn inside out, like an umbrella in the wind. This makes two levels of each. The second tooth of ammonia is no line at 39.8 cm⁻¹ but a group with members at 38.98, 40.52 and 40.54 [@jplcatalog2026].

The jump between two such umbrella levels is itself a radio line, near 1.2 cm wavelength. With it the whole field began. In 1934 Claud Cleeton and Neal Williams sent waves of about 1.1 cm through ammonia, and this was the first microwave spectrum of a molecule [@wikipediarotspec2026].

## A ball is silent {#sec:rgd-ball}

Methane is a ball for the turning. Its four hydrogen atoms stand so evenly that the dipoles of the four bonds add up to nothing. When it turns, no charge swings. A radio wave runs past, and nothing happens (@fig:rgd-ball-is-silent). It turns as eagerly as its neighbours, but it does not tell.

::: figure fig:rgd-ball-is-silent {fig=p5-03-ball-is-silent width=1}
Why carbon monoxide speaks and methane is silent. Above, a dipole that turns: seen from the side, its plus end goes up and down. Below, methane (carbon grey, hydrogen white): after a part of a turn the picture of its charges is another one, but no end is more positive than the other.
:::

The same holds for $\ce{CO2}$, $\ce{N2}$ and $\ce{H2}$. That is why the hydrogen in the cold clouds is so hard to hear, and why the telescopes listen to the little carbon monoxide between it.

Do not conclude that these molecules have no spectrum. They shake too, and Chapters 4 to 7 find them there.

## A wood of lines {#sec:rgd-wood}

Water is crooked. Its three constants are 27.88, 14.52 and 9.28 cm⁻¹ [@jplwater2026]. No axis is special, so $K$ has lost its meaning. A level still has its $J$ and falls into $2J + 1$ levels, but there is no short formula for their places. One must write a small table for each $J$ and find its eigenvalues.

The lines have no simple order. From 88 to 278 cm⁻¹ the twelve strongest lines of the catalog are
$$ \qty{88.1}{}\;\; \qty{100.5}{}\;\; \qty{121.9}{}\;\; \qty{127.0}{}\;\; \qty{150.5}{}\;\; \qty{170.4}{}\;\; \qty{202.7}{}\;\; \qty{208.5}{}\;\; \qty{227.8}{}\;\; \qty{247.9}{}\;\; \qty{254.0}{}\;\; \qty{278.3}{} . $$
Look for a comb in them. There is none (@fig:rgd-four-combs). And yet each line is sharp, and computers find all three constants from such a wood. With $\tilde A$, $\tilde B$ and $\tilde C$ one gets more than from any comb: three moments.

::: figure fig:rgd-four-combs {fig=p5-03-combs-of-four-shapes width=1}
What the four shapes look like for a radio wave. Carbon monoxide has an even comb. The teeth of ammonia are split. Methane has none. Water has a wood of lines. The lines are from the catalog [@jplco2026; @jplcatalog2026; @jplwater2026], and the strongest line of each gas has the height 1. The strengths are for 300 K.
:::

## The odd one: oxygen {#sec:rgd-oxygen}

Oxygen has two equal atoms and no dipole. By the rule it must be silent. But radio waves of 60 GHz do not come far in air, and it is the oxygen that takes them. Satellites use this: they listen near 60 GHz to the oxygen high above us and get the temperature there [@wikipediaehf2026].

Did the rule fail? No. The rule speaks about the *electric* side of light. An oxygen molecule has two electrons with parallel spins (P1, and Q1 for the reason), so it is a small magnet. Light has a magnetic side as well, and it can grab this magnet. The magnet can point in different ways against the turn of the molecule, with slightly different energies. The jumps between them make a group of lines from about 54 to 66 GHz and one single line at 118.75 GHz (@fig:rgd-oxygen) [@jplcatalog2026].

::: figure fig:rgd-oxygen {fig=p5-03-oxygen-is-the-exception width=1}
The magnetic lines of oxygen between 50 and 125 GHz. The strongest has the height 1. The positions and strengths are from the catalog [@jplcatalog2026]. A line of an electric dipole would be thousands of times stronger.
:::

Each rule in this volume has the words "as long as" in it. If a line stands where none should be, ask which word of the rule does not hold. How the spins do it is a subject of P15.

::: check chk:rgd-shape-from-comb
@fig:rgd-check-shape shows three spectra, K, L and M. There are four molecules: $\ce{HCN}$, $\ce{CH4}$, $\ce{H2O}$ and $\ce{NH3}$.

1. Which molecule belongs to each spectrum?
2. Which one has no spectrum here, and why?
3. A friend says: "K is an even comb, so the molecule must be straight." What do you answer?
:::

::: figure fig:rgd-check-shape {fig=p5-03-check-shape-from-comb width=1}
For @chk:rgd-shape-from-comb. Three spectra, and the strongest line of each has the height 1. Hydrogen cyanide is one of the worst poisons; here it is only a drawing. The lines are taken from the catalog [@jplcatalog2026; @jplwater2026].
:::
