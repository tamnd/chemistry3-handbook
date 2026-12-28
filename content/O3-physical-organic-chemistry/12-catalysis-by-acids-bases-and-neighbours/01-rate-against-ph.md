---
title: Rate against pH
---

Dissolve a spoon of glucose in water. The solution looks finished, but it is not. The ring of the sugar opens and closes, and one of its groups turns from one side to the other. You know this reaction from the volume on kinetics, and you know that acid helps it and that base helps it far more (@sec:hel-mutarotation).

There we added up three ways through the hills. In this chapter each way gets a name for the one who carries the proton, and there will be more than three.

::: figure fig:nbr-three-views {fig=o3-12-three-views-catalyst width=1}
Sugar in water in three views: what you see, a proton on its way from an acid to the oxygen atom of the sugar, and the law as a sum. In the middle picture A stands for the rest of any acid.
:::

## One sum for all roads {#sec:nbr-sum}

Look at the middle of @fig:nbr-three-views. A proton comes to the sugar. Who brought it? Perhaps $\ce{H3O+}$. But why not another acid, one with its proton still on it? Each acid in the flask could be a carrier. So we add a term for each of them.

::: law law:nbr-sum-of-roads (The sum of roads) {evidence=lab:nbr-glucose-roads lean="none: a sum of roads that do not disturb each other, tested with measured points"}
If a reaction in water can go with water only, with H⁺, with OH⁻ and with each acid HA in the flask, and the roads do not disturb each other, then
$$ k_\mathrm{obs} = k_0 + k_{\mathrm{H}^+}[\mathrm{H}^+] + k_{\mathrm{OH}^-}[\mathrm{OH}^-] + \sum k_\mathrm{HA}[\mathrm{HA}]. $$ {#eq:nbr-sum}
$k_\mathrm{obs}$ is what the clock gives. The constants belong to one reaction at one temperature. A base B can have a term of the same kind, $k_\mathrm{B}[\mathrm{B}]$.
:::

The first constant has the unit 1/s, the others L/(mol s). In O2 the letters were $k_\mathrm{N}$, $k_\mathrm{A}$ and $k_\mathrm{B}$ for our $k_0$, $k_{\mathrm{H}^+}$ and $k_{\mathrm{OH}^-}$ (@sec:acy-three-constants). They are the same three constants. Chemists write them in both ways.

In this section we leave the last term out and take water, H⁺ and OH⁻ only. In the next section it comes back.

::: figure fig:nbr-three-roads {fig=o3-12-three-roads-one-curve width=1}
The logarithm of the rate constant against the pH for a model reaction. Each road by itself is a straight line, and the curve is their sum. Its three constants are invented: $k_0 = 10^{-6}$ per second, $k_{\mathrm{H}^+} = 10^{-2}$ and $k_{\mathrm{OH}^-} = 1$ L/(mol s).
:::

In @fig:nbr-three-roads the curve hugs whichever line is the highest one. So a part with the slope −1 says that one proton is there on the pass that nobody would find in the formula of the sugar. A part with the slope +1 says that one proton is missing there, or that one hydroxide ion has come. The flat part says neither. This is the law of Chapter 1 once more: the rate law counts the atoms on the pass (@law:evi-composition). It does not say where they sit.

## Where does it last longest? {#sec:nbr-lowest}

Between two arms there is a lowest place. You have seen a formula for it (@eq:hel-bottom). Here is why it must be so, and no calculus is needed.

::: derivation der:nbr-lowest-ph (The slowest pH)
1. Call the acid road $a = k_{\mathrm{H}^+}[\mathrm{H}^+]$ and the base road $b = k_{\mathrm{OH}^-}[\mathrm{OH}^-]$.
2. Go one step of pH to the right. Then $a$ becomes ten times smaller and $b$ ten times larger. Their *product* stays: $ab = k_{\mathrm{H}^+}k_{\mathrm{OH}^-}K_\mathrm{w}$.
3. For two positive numbers $(a+b)^2 = (a-b)^2 + 4ab$. The second part is fixed. So the sum is smallest when the first part is zero, and that is at $a = b$.
4. Write $a = b$ with $[\mathrm{OH}^-] = K_\mathrm{w}/[\mathrm{H}^+]$ and take the logarithm:
$$ \mathrm{pH}_\mathrm{slowest} = \tfrac12\left(\mathrm{p}K_\mathrm{w} + \lg\frac{k_{\mathrm{H}^+}}{k_{\mathrm{OH}^-}}\right). $$ {#eq:nbr-slowest}
5. There the rate constant is $k_0 + 2\sqrt{k_{\mathrm{H}^+}k_{\mathrm{OH}^-}K_\mathrm{w}}$.
:::

Line 5 is worth a second look. The water road $k_0$ is not in the formula for the *place*, but it decides how deep the valley is. If it is large, the bottom is a wide plain.

::: example ex:nbr-glucose (The slowest pH of glucose)
Hudson gave three constants for the turning of glucose at 25 °C, per minute and with logarithms to the base ten [@hudson1907]: $k_0 = 0.0096$, $k_{\mathrm{H}^+} = 0.258$ and $k_{\mathrm{OH}^-} = 9750$.

*The place.* With $K_\mathrm{w} = 1.0 \times 10^{-14}$ we get
$$ \mathrm{pH} = \tfrac12\left(\qty{14.00}{} + \lg\frac{\qty{0.258}{}}{9750}\right) = \tfrac12(\qty{14.00}{} - \qty{4.58}{}) = \qty{4.71}{}. $$

*Another place.* Hudson had $K_\mathrm{w} = 1.4 \times 10^{-14}$, and with this number it is 4.64. In P4 you read 4.6 for it.

*Which one is right?* Look at the constant at the bottom: $0.0096 + 2\sqrt{0.258 \times 9750 \times 10^{-14}} = 0.0096 + 0.00001$. The two helpers together do one part in a thousand of the work there. From pH 3.4 to pH 6.0 the rate changes by less than 1 percent. Nobody could see from the clock whether the bottom lies at 4.64 or at 4.71.
:::

::: figure fig:nbr-glucose-valley {fig=o3-12-slowest-ph-of-glucose width=1}
The measured rate constants of glucose near 25 °C and the sum of three roads. Data: Table 2 of [@hudson1907], with logarithms to the base ten. The band shows where the rate is within 1 percent of its lowest value.
:::

So the formula gives the place with two decimals, and the band in @fig:nbr-glucose-valley says that these decimals do not mean much. If you want something to last, you do not need the exact pH. You need any pH on the plain.

## Build a curve {#sec:nbr-builder}

::: figure fig:nbr-builder {fig=o3-12-ph-curve-builder width=1 interactive=ph-curve-builder}
Three constants and their curve. On paper: the curve of @fig:nbr-three-roads, and the same curve with each constant a hundred times as large. In the reader you set the three constants yourself. The numbers are a model.
:::

Take the moving form of @fig:nbr-builder and set yourself three tasks. Make a V without a floor. Make an L that knows only acid. Then make a valley with its bottom at pH 7. Which *two* constants must be equal for it? The third one does not matter.

::: figure fig:nbr-shapes {fig=o3-12-shapes-of-ph-curves width=1}
Four shapes, all from invented constants. The first three are sums of roads. The fourth is no sum: one group in the molecule loses its proton at pH 4, and only the form without the proton reacts.
:::

The fourth shape of @fig:nbr-shapes is new. On the left the curve rises with the slope 1, as if OH⁻ helped. Then it bends *down* to a flat part. A sum of roads can never do this. In a sum the highest line wins, so a new road can only bend the curve up. When a curve bends down, something has been used up. Here it is the proton of an acid group in the molecule itself. Above its p$K_\mathrm{a}$ nearly all molecules have lost it already, and there is nothing more to gain.

Keep this fourth shape in mind. It comes back in Section 4 with aspirin.

## Before you go on {#sec:nbr-check-one}

::: figure fig:nbr-check-curve {fig=o3-12-check-read-the-curve width=1}
Three model reactions, lg $k$ against pH.
:::

::: check chk:nbr-curve
1. Which roads has each of the three reactions of @fig:nbr-check-curve? Which one has a floor?
2. Where is the slowest pH of reaction B? What does it say about $k_{\mathrm{H}^+}$ and $k_{\mathrm{OH}^-}$?
3. Reaction C bends down near pH 6. What do you ask first about the molecule?
4. All points of a curve were measured in buffers with 0.1 mol/L of acid and base together. What could be hidden in the "floor"?
:::

The last question looks like a small one. The next section is about nothing else.
