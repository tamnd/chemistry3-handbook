---
title: A jump of temperature
---

A glass dish comes out of the oven, and somebody puts it into the sink under cold water. It bursts. The same dish has gone from cold to hot a hundred times before, and nothing happened. The temperatures were the same. What was different?

## A skin that wants to shrink {#sec:xpn-skin}

The *time* was different. In the oven the whole dish gets warm slowly, and all its parts grow together. In the water the outside is cold within a moment, and the inside is still hot. The cold skin wants to be smaller. The hot body does not let it.

::: figure fig:xpn-skin {fig=m3-10-skin-that-wants-to-shrink width=1}
A hot wall with a skin that was cooled in a moment. The skin is stretched by what it may not shrink. A scratch in the skin opens.
:::

So the skin is under a pull. Glass does not yield, and a pull opens the small cracks that each used glass has in its face (@sec:tou-griffiths-threads). One of them runs, and the dish is gone.

This also tells you why cooling is worse than heating. When cold glass meets hot water, the skin wants to *grow* and the body holds it back. Then the skin is pushed together, and a push closes a crack. The pull sits deeper inside, where no hand has scratched, and it is weaker.

::: definition def:xpn-shock (Thermal shock) {concept=thermal-shock lean="none: a definition of an event and of a first estimate"}
**Thermal shock** is the stress in a solid whose parts have different temperatures, because the temperature changed faster than heat could flow. The **jump that a solid stands** is the largest sudden cooling at which the stress in its skin stays below its strength.
:::

## How large a jump? {#sec:xpn-jump}

Take the worst case. The skin takes the new temperature at once, and the body has not noticed yet. The skin is held back by the strain $\alpha_\mathrm{L}\Delta T$. In a thin rod the stress would be $E\alpha_\mathrm{L}\Delta T$ (@eq:xpn-walls). But a skin is held in two directions at the same time. A solid that is pulled in one direction gets thinner in the other one, and here it may not do this either. So it needs more stress for the same strain, by the factor $1/(1-\nu)$ with Poisson's number $\nu$ (Chapter 4). Set this stress equal to the strength $\sigma_\mathrm{m}$, and solve for the jump:

$$ \Delta T = \frac{\sigma_\mathrm{m}\,(1-\nu)}{E\,\alpha_\mathrm{L}} . $$ {#eq:xpn-shock}

A strong solid stands more. A *stiff* one stands less, because it answers the same strain with more stress. And a solid that hardly grows stands most of all.

::: example ex:xpn-shock (Three glasses of one strength)
*Given.* We take 45 MPa for all three. It is the value that a European standard gives for window glass, as quoted in [@schwind2021]. That the other two have the same strength is our choice, because scratches decide it more than the formula of the glass does.

| Glass | $E$ in GPa | $\nu$ | $\alpha_\mathrm{L}$ in 10⁻⁶/K | Jump |
| --- | ---: | ---: | ---: | ---: |
| soda-lime glass | 72 | 0.22 | 9.0 | 54 K |
| borosilicate glass | 63 | 0.20 | 3.3 | 173 K |
| fused silica | 73 | 0.16 | 0.52 | about 1000 K |

*Compute the first one.* $45 \times 0.78/(72\,000 \times 9.0 \times 10^{-6}) = \qty{54}{K}$.

*Look back.* The strengths are the same, and the moduli are nearly the same. The jumps differ by a factor of eighteen. The expansion does this, and nothing else.
:::

::: figure fig:xpn-jump {fig=m3-10-jump-that-a-glass-lives-through width=1}
The jump that four solids stand, by @eq:xpn-shock. The model has the worst case in it: the skin changes at once.
:::

The fourth solid in @fig:xpn-jump is alumina. It has six times the strength of the glasses, 267 MPa in the laboratory [@munro1997]. And it stands only 107 K. Its modulus is 416 GPa, so each kelvin costs it 2.5 MPa. A strong solid is not a solid that stands a shock.

::: figure fig:xpn-why-silica {fig=m3-10-why-fused-silica-wins width=1}
Strength, modulus and expansion of the four solids, each one compared with soda-lime glass. Only one of the three columns explains the order.
:::

Then why is not each dish made of fused silica? It softens only near 1585 °C [@corning2015], hundreds of degrees above window glass. So it is hard to melt and hard to shape. A dish has to stand a jump of perhaps 150 K, not one of a thousand. Borosilicate glass comes near to this job, and it costs less.

## Thin glass, slow water {#sec:xpn-thin}

The estimate leaves out time, and time is on your side. The face is not cold *at once*. Water needs a moment to take the heat away, and in this moment heat flows up from the inside. If the wall is thin, the inside gets cold nearly together with the face. Then there is hardly any difference, and hardly any stress.

How long does a wall need to even out? About $d^2/D_\mathrm{th}$, with the thickness $d$ and a number
$$ D_\mathrm{th} = \frac{\lambda_\mathrm{th}}{\rho\,c} . $$ {#eq:xpn-diffusivity}
Here $\rho$ is the density and $c$ the heat capacity of one gram. This number has a name, the *thermal diffusivity*, and it compares how well a solid leads heat with how much it holds. The formula has the form of the one for the way of an atom in Chapter 3, with heat in place of the atoms.

For fused silica the values of [@corning2015] give $D_\mathrm{th} = 1.38/(2.20 \times 10^{6} \times 0.770) = \qty{8.1e-7}{m^2/s}$. A wall of 1 mm evens out in about one second. A wall of 5 mm needs half a minute, because the thickness counts *squared*. So a thin tea glass can live through hot tea, and a thick glass of the same kind can burst. Thick glass feels strong in the hand. For a jump of temperature it is the worse one (@mis:xpn-thick-glass).

Metals are out of danger here for two more reasons. They lead heat well, so large differences do not last. And they yield before they break.

## What this means for a kitchen {#sec:xpn-kitchen}

The numbers are first estimates for new glass. A dish with scratches stands less, and nobody can see from outside how much less. So do not test a dish. The rules at home are simple. No cold water on hot glass, and no hot glass on a wet or cold table. No glass dish goes from the freezer straight into the oven, unless its maker says that it may. And no dish of glass or of clay goes on a flame because a word on it sounds good. "Fireproof" does not say which jump it stands. When a dish has burst, let it cool, and let an adult with shoes on pick up the pieces.

::: figure fig:xpn-check-dish {fig=m3-10-check-oven-or-freezer width=1}
Three dishes and three changes. The jumps are those of @eq:xpn-shock, and the steel dish has none because it yields.
:::

::: check chk:xpn-dish
Use @fig:xpn-check-dish. This is a question about numbers, not a rule for your kitchen.

1. For which changes is the estimate of the soda-lime dish too small?
2. For which change is even the borosilicate dish too weak?
3. Which dish has no trouble with any of the three, and why does the formula not hold for it?
4. A new glass has the same strength and modulus as soda-lime glass, but half its expansion. Which jump does it stand?
:::
