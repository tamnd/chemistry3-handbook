---
title: Pressure asks for size
---

Temperature asks for heat and order. Pressure asks a plainer question: *How much room do you need?*

Think of a crowded lift. The more people press in, the more it helps to stand close together. A liquid under high pressure treats its molecules in the same way. Whatever takes less room gets easier. Whatever takes more room gets harder.

## What pressure asks {#sec:tsx-what-pressure-asks}

Take one mole of the reactants in their solvent, and note the volume of the whole. Now lift all of them to the pass, in thought, and note the volume again. The difference is what pressure can feel.

::: definition def:tsx-volume-of-activation (Volume of activation) {lean="none: a definition in words"}
The **volume of activation** $\Delta V^\ddagger$ is the partial molar volume of the transition state minus the partial molar volumes of the reactants. It counts the solvent around them too. It is negative if the system is smaller at the pass than at the start.
:::

A partial molar volume is the change of the whole volume when a little of a substance is added (@def:pot-partial-molar). It can be measured for a substance in a bottle. For a pass it cannot. So we need a law that gets $\Delta V^\ddagger$ out of rates.

::: figure fig:tsx-smaller-at-the-pass {fig=o3-06-smaller-at-the-pass width=1}
The liquid under a piston. Two molecules that share a half bond stand nearer to each other than two free ones, and the piston sinks a little. The step is far too small to be seen like this. A model picture.
:::

::: law law:tsx-pressure (The law of pressure) {evidence=xp:tsx-pressed-flask lean="none: a law from thermodynamics and the Eyring equation, derived below"}
$$ \left(\frac{\partial \ln k}{\partial p}\right)_T = -\frac{\Delta V^\ddagger}{RT}. $$ {#eq:tsx-pressure}
A pass that is smaller than the start makes the reaction faster under pressure. A pass that is larger makes it slower.
:::

::: derivation der:tsx-pressure (From the height to the pressure) {lean="none: two lines of calculus with physical assumptions"}
*Start with the height.* The Eyring equation says $\ln k = \ln(k_\mathrm{B}T/h) - \Delta G^\ddagger/RT$ (@law:pas-eyring). The temperature stays fixed, so only $\Delta G^\ddagger$ can answer to the pressure.

*Ask how a Gibbs energy answers.* For each substance $(\partial G/\partial p)_T = V$. This holds for the reactants. The Eyring equation treats the pass like one more substance, so it holds there too. Subtract:
$$ \left(\frac{\partial \Delta G^\ddagger}{\partial p}\right)_T = \Delta V^\ddagger . $$

*Put it together.* The derivative of $\ln k$ is $-\Delta V^\ddagger/RT$, and that is @eq:tsx-pressure.

*For a finite pressure.* If $\Delta V^\ddagger$ does not change with the pressure, then
$$ \ln\frac{k(p)}{k(0)} = -\frac{\Delta V^\ddagger\,p}{RT}. $$ {#eq:tsx-factor}
*Where did we assume something?* Three times. The pass is treated as a substance in balance with the start. $\Delta V^\ddagger$ is taken as constant. And the concentrations are taken as if pressing did not change them. The last one is not exactly true for a liquid, as you will see.
:::

::: example ex:tsx-pressure (How much is a hundred megapascal?)
*What we want.* The factor for $\Delta V^\ddagger = \qty{-10}{cm^3/mol}$ at 100 MPa and 25 °C. This is about a thousand times the pressure of the air.

*The unit first.* One cm³ times one MPa is one joule. So $RT = \qty{2479}{J/mol}$ is also 2479 cm³ MPa/mol.

*Put in.* $\ln(k/k_0) = 10 \times 100/2479 = 0.403$, and the factor is $\mathrm{e}^{0.403} = 1.50$. At 200 MPa it is $1.50^2 = 2.24$ (with the unrounded number). For +10 cm³/mol the factor at 100 MPa is $1/1.50 = 0.67$.

*Turn it round.* Which volume doubles the rate at 100 MPa? $\Delta V^\ddagger = -2479 \times \ln 2/100 = \qty{-17.2}{cm^3/mol}$.

*Look back.* Ten cm³ per mole is a little more than half the room of a mole of water (18 cm³). So a small change of size needs a huge pressure to be noticed. In an open flask you can forget the pressure.
:::

::: figure fig:tsx-press-the-flask {fig=o3-06-factor-against-pressure interactive=press-the-flask width=1}
The factor for four volumes of activation at 25 °C, on an axis of powers. **Slide the pressure and the volume.** Can you find a pair that makes a reaction ten times slower? Computed with @eq:tsx-factor.
:::

## One real case {#sec:tsx-one-real-case}

Back to the picture that opened this chapter.

::: experiment xp:tsx-pressed-flask (A reaction under a piston)
Maleic anhydride joins 9,10-dimethylanthracene in toluene, and two molecules become one. In 2013 V. D. Kiselev published the rate constants at 25 °C for eight pressures [@kiselev2013]. At the pressure of the air $k = \qty{1.92e-2}{L/(mol.s)}$. At 260 MPa $k = \qty{0.199}{L/(mol.s)}$. The logarithm of the eight constants rises with the pressure nearly on a line (@fig:tsx-opening-two-lines).
:::

*The reaction is ten times faster.* The law says "smaller at the pass", and it says how much.

Did you choose "many times faster" on the first page? Then you may also know why. The two molecules move together, and the pass is smaller. With only these two points
$$ \Delta V^\ddagger \approx -2479 \times \frac{\ln(\qty{0.199}{}/\qty{0.0192}{})}{260} = \qty{-22.3}{cm^3/mol}. $$
The paper takes the slope at the start of the curve and gives $-23.9 \pm 1.0$ cm³/mol.

Now the assumption about the concentrations. Under pressure the toluene itself shrinks, and there is more of each reactant in a litre. This makes the reaction faster too, and it has nothing to do with the pass. With that share taken off, the paper gives $-21.7 \pm 1.0$ cm³/mol.

## A volume with two parts {#sec:tsx-two-parts}

What shrinks here by 22 cm³ per mole? "The molecules come nearer" is a good answer, and it is not the whole answer.

- *The partners.* A bond that forms brings two atoms from touching distance to the length of a bond. A bond that breaks does the reverse.
- *The solvent.* Charges that grow pull the solvent in, and it needs less room. Charges that vanish let it go. And between any molecules of a liquid there are holes.

::: figure fig:tsx-volume-has-two-parts {fig=o3-06-volume-has-two-parts width=1}
Two parts in one number. Above, the partners: a bond forms or breaks. Below, the solvent: charges grow or vanish. The signs can work against each other. A model picture.
:::

For his reactions Kiselev computed how much room the molecules themselves lose. It is only 4 to 5 cm³ per mole. Most of the volume comes from the *holes* between the molecules. Two separate molecules need more empty room around them than one.

There is a surprise as well. When the reaction is complete, the volume has fallen by 18.9 cm³ per mole. At the pass it has already fallen by 21.7. So the pass seems to be *smaller than the product*. Nobody would read from this that the bonds at the pass are shorter than in the product. The holes in a liquid are not a ruler.

> **What a volume of activation can say.** The sign says whether pressure helps, and that is sure. "A bond is forming" is one good reason for a minus, and "charges are growing" is another. How far a bond has come cannot be read from the size of the number.

## Who presses so hard? {#sec:tsx-who-presses}

The deepest place in the sea has a little over 100 MPa. More than that is made by a few laboratories, with machines and with people who have learned it. The sample is a few drops, and the vessel around it is thick. If such a vessel breaks, it can hurt the people beside it badly. So this is work only for those who have been trained for it.

::: figure fig:tsx-how-high-pressure-is-made {fig=o3-06-how-high-pressure-is-made width=1}
The idea in one line. A pump presses on oil, the oil presses on a small cell with the liquid, and light shines through to count the molecules that are left. Only a sketch of the idea.
:::

::: figure fig:tsx-check-faster-or-slower {fig=o3-06-check-faster-or-slower width=1}
For the questions. Four steps in a liquid.
:::

::: check chk:tsx-faster-or-slower
1. Which of the four steps in @fig:tsx-check-faster-or-slower get faster under pressure? For one of them two effects work against each other. Which one?
2. $\Delta V^\ddagger = \qty{+10}{cm^3/mol}$. What is the factor at 200 MPa and 25 °C?
3. A friend measures $-12$ cm³/mol and says: "So the new bond is half formed." What do you answer?
:::
