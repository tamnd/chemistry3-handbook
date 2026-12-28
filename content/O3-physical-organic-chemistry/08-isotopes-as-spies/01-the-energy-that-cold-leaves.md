---
title: The Energy That Is Left
---

In O1 you met the effect of heavy hydrogen as a short test: a factor near 7 means that the C−H bond breaks on the pass (@sec:eli-heavy). Here we take the test apart. Where does the seven come from, what has to be true for it, and what does the temperature do?

## One valley, two floors {#sec:kie-two-floors}

The valley of a bond is made by the electrons. They do not feel the neutron, so $\ce{C-H}$ and $\ce{C-D}$ have the *same* valley: the same depth, the same width, the same stiffness. Only what moves in it has another mass.

A heavy ball on a spring swings more slowly. How much more slowly depends on both ends of the spring. For a bond between the masses $m_1$ and $m_2$ the wavenumber goes with one over the root of the reduced mass, $\mu = m_1 m_2/(m_1 + m_2)$.

::: example ex:kie-from-mass
**From nothing but the masses.** *A C−H bond has the wavenumber 2,900 cm⁻¹. Where do you expect C−D, if the spring is the same?*

*Solution.* For C−H, $\mu = 12.00 \times 1.008/13.01 = 0.930$. For C−D, $\mu = 12.00 \times 2.014/14.01 = 1.725$. So
$$\frac{\tilde\nu_\mathrm{D}}{\tilde\nu_\mathrm{H}} = \sqrt{\frac{\qty{0.930}{}}{\qty{1.725}{}}} = \qty{0.734}{}, \qquad \tilde\nu_\mathrm{D} = \qty{0.734}{} \times 2{,}900 = 2{,}129\ \text{cm}^{-1}.$$

*Check.* The mass of the hydrogen atom doubles, and $1/\sqrt2 = 0.707$. The carbon atom also moves a little, so the true factor lies a bit nearer to 1. Talks and books often take the round numbers 2,900 and 2,100 [@knowles2005kie], and we do so from here on.
:::

Now the ladder. The lowest step of the bond lies half a step above the ground of the valley. For C−H half a step is 17.3 kJ/mol, and for C−D it is 12.6 kJ/mol. So the two molecules live on two floors of one house, and the heavy one lives lower (@fig:kie-two-ladders).

::: figure fig:kie-two-ladders {fig=o3-08-two-ladders-in-one-well width=0.85}
One valley with two ladders. Both stand on the same ground. The steps of C−D are closer together, and so its lowest step lies 4.8 kJ/mol deeper.
:::

Do some molecules stand on higher steps? For C−H the next step is 34.7 kJ/mol above the lowest one, and this is 14 times $RT$ at 25 °C. Less than one molecule in a million is there. So the whole story happens on the two lowest floors.

## What happens to the gap {#sec:kie-gap}

The gap by itself does nothing. A molecule with deuterium starts deeper, and if everything stayed as it is, it would also pass deeper. Then both climbs would be equal. The effect comes from a *change* of the gap between the start and the pass.

On the pass the bond is half broken. The stretching of this bond is no longer a vibration. It has become the way over the pass itself: the hydrogen atom moves out, and nothing pulls it back. A motion without a spring has no ladder and no lowest step above the ground. So this part of the energy is gone, for H and for D (@fig:kie-gap-gone).

::: figure fig:kie-gap-gone {fig=o3-08-gap-gone-at-the-pass width=1 interactive=kie-ladder}
The gap is 4.8 kJ/mol in the valley and zero on the pass. So the heavy molecule has the longer climb. In the digital book you change the two wavenumbers, the temperature and the share of the gap that is still there on the pass.
:::

::: law law:kie-zero-point (The largest usual effect) {lean="none: it rests on a physical assumption about the pass"}
If only the lowest step of one stretching vibration counts, and if the gap between H and D is gone on the pass, then
$$\frac{k_\mathrm{H}}{k_\mathrm{D}} = \exp\left[\frac{hcN_\mathrm{A}\,(\tilde\nu_\mathrm{H} - \tilde\nu_\mathrm{D})}{2RT}\right].$$ {#eq:kie-zero-point}
:::

::: derivation der:kie-zero-point
*What do we assume?* The valley and the pass have the same shape for both isotopes, because the electrons make them. All molecules are on the lowest step. On the pass the stretching vibration is gone. Every other vibration has the same gap in the valley and on the pass, so it drops out.

*The two climbs.* Count the height from the ground of the valley, and call the pass $E^\ddagger$. The light molecule starts at $\tfrac12 hcN_\mathrm{A}\tilde\nu_\mathrm{H}$, and the heavy one at $\tfrac12 hcN_\mathrm{A}\tilde\nu_\mathrm{D}$. So
$$E_\mathrm{D} - E_\mathrm{H} = \left(E^\ddagger - \tfrac12 hcN_\mathrm{A}\tilde\nu_\mathrm{D}\right) - \left(E^\ddagger - \tfrac12 hcN_\mathrm{A}\tilde\nu_\mathrm{H}\right) = \tfrac12 hcN_\mathrm{A}(\tilde\nu_\mathrm{H} - \tilde\nu_\mathrm{D}).$$
The height of the pass has gone out of the equation. We do not have to know it.

*The rates.* A difference $\Delta E$ between two climbs gives the factor $e^{\Delta E/RT}$ (@eq:hil-ratio). This is @eq:kie-zero-point.

*Two tests.* If the two wavenumbers are equal, the factor is 1. If the temperature grows without end, the exponent goes to zero and the factor goes to 1: when there is plenty of energy, a small difference in the start counts for nothing.
:::

::: example ex:kie-one-bond
**The seven.** *Compute the largest effect for 2,900 and 2,100 cm⁻¹ at 25 °C, at 0 °C and at 100 °C.*

*Solution.* The gap is $\tfrac12 \times 11.96 \times 800 = 4{,}785$ J/mol, or 4.79 kJ/mol. At 25 °C, $RT = 2.479$ kJ/mol and $4.785/2.479 = 1.930$, so $k_\mathrm{H}/k_\mathrm{D} = e^{1.930} = 6.9$. At 0 °C, $RT = 2.271$ kJ/mol, and the factor is 8.2. At 100 °C, $RT = 3.103$ kJ/mol, and it is 4.7.

*Check.* The rule of thumb says that a factor of ten costs 5.7 kJ/mol at 25 °C. Our gap is a little less, and so is the factor. The measured 6.7 of the E2 reaction is close to it.
:::

Nothing in the law asks what kind of reaction it is. The number comes from the bond and from the temperature. This is why the factor 7 returns again and again, for bases that take a proton, for atoms that carry a hydrogen atom away, and for enzymes.

::: definition def:kie-primary (Primary isotope effect) {lean="none: a definition, with nothing to prove"}
A **primary isotope effect** is the effect of an isotope whose own bond is broken or made in the step that we look at.
:::

## The temperature {#sec:kie-temperature}

The law has $T$ below the line, so the effect falls when it gets warmer.

| Temperature | 0 °C | 25 °C | 50 °C | 100 °C | 200 °C | 300 °C | 500 °C |
| ------ | ---- | ---- | ---- | ---- | ---- | ---- | ---- |
| $k_\mathrm{H}/k_\mathrm{D}$ | 8.2 | 6.9 | 5.9 | 4.7 | 3.4 | 2.7 | 2.1 |

::: figure fig:kie-temperature {fig=o3-08-effect-against-temperature width=0.85}
The largest usual effect against the temperature, from the law with 2,900 and 2,100 cm⁻¹. A number without its temperature says little.
:::

So a factor of 3 at 200 °C and a factor of 7 at 25 °C can mean the same thing (@fig:kie-temperature). When you read an isotope effect, look for the temperature first. If it is not there, you cannot judge the number.

## Not slow because it is heavy {#sec:kie-not-slow}

Back to the usual answer. "The heavy atom moves more slowly, so it takes longer to get over." Put it to the test with three questions (@fig:kie-not-slow).

::: figure fig:kie-not-slow {fig=o3-08-not-slow-because-heavy width=1}
Two explanations and what each one foretells. Only the energy that is left passes all three tests.
:::

*How large?* At one temperature the mean speed of an atom goes with $1/\sqrt m$. Twice the mass gives a factor of 1.41. This is the most that slowness could do, and we see 7.

*What does the temperature do?* The ratio of the two speeds is $\sqrt2$ at each temperature. The measured effect falls when it gets warm.

*Can the heavy one win?* By speed, never. In Section 8.3 it does.

The heavy molecule is not slower on the road. It starts from a lower place. All effects of this chapter come from this one sentence and from the question what happened to the gap on the way.

::: check chk:kie-largest
1. In @fig:kie-check-largest there are three curves. One belongs to 2,900 and 2,100 cm⁻¹, one to an O−H bond with 3,400 and 2,480 cm⁻¹, and one to a bond with 1,200 and 890 cm⁻¹. Which is which?
2. A friend measures 6.0 at 25 °C for a C−H bond. Is the gap gone on the pass, all of it?
3. Tritium has two neutrons more than hydrogen. Is $k_\mathrm{H}/k_\mathrm{T}$ larger or smaller than $k_\mathrm{H}/k_\mathrm{D}$?
4. Why does the height of the pass not stand in @eq:kie-zero-point?
:::

::: figure fig:kie-check-largest {fig=o3-08-check-largest-effect width=0.8}
Three bonds and their largest usual effects, for @chk:kie-largest.
:::
