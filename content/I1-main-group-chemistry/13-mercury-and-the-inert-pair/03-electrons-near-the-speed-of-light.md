---
title: Electrons near the speed of light
---

In P1 a formula came with a small print: *for heavy nuclei it comes out a little low*. It was the energy of one electron around a nucleus of charge $Z$ (@eq:pul-one-electron). Why low, and why only for the heavy ones? Nobody had made a mistake in the measurement. The formula had left out Einstein.

## How fast is the first electron? {#sec:ine-speed}

Put one electron around a nucleus with $Z$ protons, on the smallest of Bohr's circles (@mod:lin-bohr). It is bound with $13.6\,Z^2$ eV, and its energy of motion has the same size. Hydrogen's electron then moves at 2190 km in one second. That is fast, but light is 137 times faster. The energy goes with the square of the speed, so the speed goes with $Z$ itself:

$$ \frac{v}{c} = Z\alpha, \qquad \alpha = \frac{1}{\qty{137.036}{}}. $$ {#eq:ine-speed}

The number $\alpha$ is called the fine-structure constant. You derive the formula in @exr:ine-derive-speed.

::: figure fig:ine-speed {fig=i1-13-speed-of-the-first-electron width=0.95}
The speed of the first electron as a share of the speed of light, and the shrink that follows from it. Gold, mercury and lead are marked. The upper line is straight, the lower one is not.
:::

For carbon the share is 4 percent. For zinc it is 22, for mercury 58. More than half the speed of light, in a drop that you can see lying still.

What does the speed change? At speeds near $c$ an electron answers to a push as if it were heavier. The factor is $\gamma$:

$$ \gamma = \frac{1}{\sqrt{1 - (v/c)^2}}. $$ {#eq:ine-gamma}

And the radius of a Bohr circle is one over the mass. So a "heavier" electron runs on a smaller circle.

::: model mod:ine-fast-electron (The fast first electron) {lean="none: a model for an estimate"}
The innermost electron of an atom with $Z$ protons moves with $v = Z\alpha c$. Relativity shrinks its orbit by the factor
$$ \frac{r}{r_0} = \frac{1}{\gamma} = \sqrt{1 - (Z\alpha)^2}. $$ {#eq:ine-shrink}

**What we leave out.** The other electrons, the spin, and the fact that an electron does not run on a circle. The model is for the 1s electron. For outer electrons nobody gets a number from it: they need a full calculation.
:::

::: example ex:ine-gamma (Zinc against mercury)
*Mercury, $Z = 80$.* $v/c = 80/137.036 = 0.584$. The square is 0.341, so $\gamma = 1/\sqrt{0.659} = 1.23$ and $r/r_0 = 0.812$. The orbit is 19 percent smaller.

*Zinc, $Z = 30$.* $v/c = 0.219$, $\gamma = 1.025$, and the orbit is 2.4 percent smaller.

From zinc to mercury the speed grows by a factor of 2.7, and the shrink by a factor of nearly 8. That is a little more than a square does. It is also why no one misses Einstein in the chemistry of the first four rows.
:::

## From the inside to the outside {#sec:ine-outside}

Now you should object. Chemistry is made by the *outer* electrons. The 6s electrons of mercury are far away from the nucleus, and they see little of its charge. Why should they care?

Because they do not stay outside. An s electron has a small but real chance to be close to the nucleus (@sec:pul-penetration). Each time it passes there, it is as fast as the electrons that live there. So the whole 6s orbital draws in, and it lies lower in energy. The d and f electrons rarely come near the nucleus. What they notice is that the s and p electrons now shield it better. They feel less pull. So they move *out*, and lie higher.

::: figure fig:ine-orbit-shrinks {fig=i1-13-orbit-shrinks width=1 interactive=raise-the-charge}
What relativity does to an atom. The s orbitals draw in, the d orbitals move out. The size of the 1s circle is from @eq:ine-shrink. The outer changes are drawn larger than they are and show the direction only.
:::

::: pitfall pit:ine-outer-electron (Not for outer electrons)
This page gives you a number for the 1s electron and a direction for the others. If you put the outer electron of gold into @eq:ine-shrink, you get a number too. It means nothing.
:::

## Four things you can see {#sec:ine-four-things}

**Mercury keeps its electrons.** The 6s orbital has drawn in, so its electrons are expensive: 10.44 eV for the first one, against 8.99 for cadmium. This is the turn in the table of @fig:ine-group-12. A second reason works in the same direction. Before mercury come the 14 elements in which the 4f shell fills, and f electrons shield badly.

**Mercury flows.** In 2013 a group computed the melting of mercury from the forces between its atoms, once with relativity and once without. It lowers the melting point by 105 K [@calvo2013]. Add that to the measured 234 K, and mercury would melt near 66 °C. It would be a coin in your hand.

::: figure fig:ine-melts-early {fig=i1-13-mercury-melts-early width=0.85}
The melting point of mercury as it is, and as it would be with the 105 K that relativity takes away. The upper bar is our sum from a calculation, and nobody can measure it [@calvo2013].
:::

**Gold is yellow.** A metal looks white like silver if it throws all visible colours back. To take light, an electron must climb from the d band to the levels near the top of the s band. In gold the d electrons lie higher and the s electrons lower than they would, so this climb is short. It begins near 2 eV, inside the visible light. Gold takes the blue and sends back the rest. In a calculation without relativity the climb begins at 3.5 eV, in the ultraviolet [@romaniello2005]. That gold would look like silver.

::: figure fig:ine-gold {fig=i1-13-gold-yellow-silver-white width=1}
Where gold begins to take light, in a calculation with relativity and in one without. I3 has the full story of the colours of metals. Data: [@romaniello2005].
:::

**Lead keeps its pair.** The same pull that holds the 6s electrons of mercury holds them in $\ce{Pb^2+}$. To give them to an oxygen or a chlorine costs more than in tin. This is the missing part of @def:ine-inert-pair-effect.

## The battery in the car {#sec:ine-battery}

If the number +4 lies high for lead, then $\ce{PbO2}$ is a strong oxidizer. Put it beside metallic lead, in sulfuric acid, and both end at +2:

$$ \ce{Pb + PbO2 + 2 H2SO4 -> 2 PbSO4 + 2 H2O}. $$

This cell has started cars for more than a hundred years. How much of its voltage is relativity?

::: example ex:ine-battery (Most of a car battery)
In 2011 five authors computed the energies of all substances in this reaction twice, with and without relativity [@ahuja2011]. With it the cell has 2.13 V. The measured value is 2.11, so the calculation is a good one. Without it the cell has 0.39 V.

The difference is $2.13 - 0.39 = \qty{1.74}{V}$, and the share is $1.74/2.13 = 0.82$. Relativity makes four fifths of the voltage. Six cells in a row would give $6 \times 0.39 = \qty{2.3}{V}$ in place of 12.8, and the engine would not turn.
:::

::: figure fig:ine-battery {fig=i1-13-battery-with-and-without width=0.9}
One cell of a car battery: measured, computed with relativity, and computed without. Data: [@ahuja2011].
:::

Compare with your guess from the first page. Most of the effect sits in $\ce{PbO2}$, the substance where lead has lost its 6s pair. The authors closed their paper with this sentence: "Finally, we note that cars start due to relativity." [@ahuja2011]

::: misconception mis:ine-relativity (Relativity is for rockets)
*"Relativity matters only for rockets and for particle machines. In chemistry it is far too small."* We found no study that counts how many learners think so. But it is an easy thing to think, since nothing in a test tube moves fast.

The error is to look at the test tube, and @sec:ine-speed looks inside the atom. The atoms in it are slow, and the electrons deep inside are not. A rocket leaves the Earth at about 11 km in one second. The first electron of mercury makes 175,000. @fig:ine-misconception-relativity has both on one line.
:::

::: figure fig:ine-misconception-relativity {fig=i1-13-misconception-relativity width=1}
Left, crossed out: the idea that a rocket is the place for relativity. Right: the speeds as shares of the speed of light. The bar of the rocket is too thin to be seen.
:::

::: figure fig:ine-check-trust {fig=i1-13-check-trust-the-estimate width=0.95}
For the check. Five electrons, and the estimate of @eq:ine-shrink for each of them.
:::

::: check chk:near-the-speed-of-light
1. For which of the five electrons in @fig:ine-check-trust may you use the estimate? Where is it right and of no use? Where does it have the wrong direction?
2. Tin stands above lead. How large is $v/c$ for tin? Would you expect a battery of tin to work well?
3. A friend says: "In mercury the outer electrons move at 58 percent of the speed of light." What is right, and what is not?
4. Gold and silver have the same outer pattern. Which of the two has the higher first ionization energy, and why is that against the rule?
:::

A fast electron makes mercury a liquid with a vapour. That vapour goes into lungs. The next section is about people.
