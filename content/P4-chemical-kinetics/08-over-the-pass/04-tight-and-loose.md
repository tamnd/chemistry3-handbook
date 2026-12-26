---
title: Tight and loose
---

Two passes have the same height. One is a gap between two rocks, so narrow that one person at a time can go through, sideways. The other is a wide meadow. The same thousand people walk in both valleys. After an hour the meadow has let many more of them over.

For a molecule, "wide" means *many states*. At a loose pass the atoms may swing, bend and turn in many ways and are still on the pass. At a tight pass each atom must be in its place, and nearly all other arrangements miss it. This is what entropy counts (@fig:pas-tight-and-loose).

::: definition def:pas-entropy-of-activation (Entropy of activation) {lean="none: a definition"}
The **entropy of activation** $\Delta S^\ddagger$ is the part $-\mathrm{d}\Delta G^\ddagger/\mathrm{d}T$ of the height that belongs to the room at the pass, compared with the room in the valley. It is above zero for a loose pass and below zero for a tight one. For more than one partner it belongs to a standard concentration.
:::

::: figure fig:pas-tight-and-loose {fig=p4-08-tight-and-loose width=1}
Two passes of the same height. Left, a gap: tight. Right, a meadow: loose. The width of the arrow is the number of people in an hour. A drawing.
:::

## The sign of the entropy {#sec:pas-sign}

Three kinds of steps show you what to look for.

**A bond breaks.** Ethane falls into two halves, $\ce{C2H6 -> 2CH3}$. At the pass the bond is so long that the halves hardly feel each other. Each of them begins to turn like a free thing. In the valley they could not do this. So the pass is loose, and the entropy is above zero (@fig:pas-bond-that-breaks).

::: figure fig:pas-bond-that-breaks {fig=p4-08-bond-that-breaks width=0.9}
Ethane, and the two halves at the pass. The arrows show the turning motions that become free. A drawing.
:::

**A ring closes.** A chain has bonds that turn, and its ends are here and there. To close a ring, the two ends must meet. Every bond of the chain must stop at one position, and the turning is lost. The pass is tight, and the entropy is below zero (@fig:pas-ring-that-closes).

::: figure fig:pas-ring-that-closes {fig=p4-08-ring-that-closes width=1}
The ether $\ce{CH2=CH-O-CH2-CH=CH2}$ on its way to an aldehyde. Left, the chain with its three bonds that turn. Right, the pass: six atoms in a ring, and nothing turns. The dashed lines are the bonds that form and break.
:::

**Two partners join.** Before, each of them flew where it liked and turned as it liked. At the pass they go together, as one thing. A whole set of free motions is lost. The entropy is far below zero, at the usual standard of 1 mol/L or 1 bar.

Do real numbers agree? A critical collection from 1970 has factors $A$ for hundreds of gas reactions of one molecule [@benson1970]. We took six of its preferred values and turned them into entropies with @eq:pas-link.

| What reacts | What happens at the pass | $T$, K | $\log_{10}A$ | $\Delta S^\ddagger$, J/(K mol) |
| --- | --- | --- | --- | --- |
| ethane | falls into two $\ce{CH3}$ | 850 | 16.75 | +59 |
| 2,2,3,3-tetramethylbutane | falls into two halves | 1050 | 16.07 | +44 |
| cyclobutane | a ring opens | 725 | 15.6 | +38 |
| cyclopropane | a ring opens | 750 | 15.2 | +30 |
| $\ce{CH2=CH-O-CH2-CH=CH2}$ | a ring of six closes | 455 | 11.70 | −33 |
| 1,5-hexadiene (with four D) | a ring of six closes | 530 | 11.1 | −46 |

The signs are as we said. The step of two partners is missing, because the collection has none. Take one from the volume on organic chemistry. In 1935 iodide in a solution changed places with the iodine of an organic molecule, with $E_\mathrm{a} = \qty{75.4}{kJ/mol}$ and $k = \qty{7.7e-4}{L/(mol.s)}$ at 25 °C [@hughes1935] (@sec:hil-two-heights in O1). So $\Delta H^\ddagger = \qty{72.9}{kJ/mol}$ and $\Delta G^\ddagger = \qty{90.8}{kJ/mol}$. The entropy is $(72.9 - 90.8)/298 = -0.060$ kJ/(K mol), or −60 J/(K mol) at 1 mol/L.

::: remark rem:pas-solvent-counts (The liquid counts too)
In a liquid the solvent belongs to the pass. When two ions of opposite sign come together, the water molecules that stood in order around them become free, and the entropy can rise although two partners join. When a neutral molecule begins to split into ions, water comes into order, and the entropy can fall although a bond breaks. So in water the sign says something about the *whole* crowd at the pass, and not only about the molecule that you drew.
:::

## The same height, eleven times as fast {#sec:pas-same-height}

Now go back to the guess from the start of the chapter. Two reactions "go over a hill of 90 kJ/mol", and one is ten times as fast. Is it possible?

The right answer is a question: *which height do you mean?* If 90 kJ/mol is $\Delta G^\ddagger$ for both, at the same temperature, it is impossible (with $\kappa = 1$). $\Delta G^\ddagger$ is the constant in other clothes, and equal heights are equal constants. If 90 kJ/mol is $\Delta H^\ddagger$, or the activation energy, or the top of a computed energy curve, it is possible. One pass is wider than the other.

::: example ex:pas-same-height (What does width bring?)
Both steps have $\Delta H^\ddagger = \qty{90}{kJ/mol}$. The first has $\Delta S^\ddagger = \qty{-10}{J/(K.mol)}$ and the second $\qty{+10}{J/(K.mol)}$. The ratio of their constants is
$$ \frac{k_2}{k_1} = \mathrm{e}^{20/\qty{8.3145}{}} = 11. $$
There is no temperature in this number. Warm or cold, the second step is 11 times as fast. In the picture of Arrhenius the two are parallel lines. For a factor of ten you need $R\ln 10 = 19$ J/(K mol), and at 25 °C this is worth the same 5.7 kJ/mol as always: $298 \times 0.0191 = 5.7$.
:::

::: figure fig:pas-narrow-the-pass {fig=p4-08-narrow-the-pass width=1 interactive=narrow-the-pass}
The height stays, and the width changes. On the web page you set the width and read the walkers per hour and the entropy that belongs to it.
:::

If two steps have different heights *and* different widths, the temperature decides who wins. In the cold the lower pass wins. In the heat the wider one does, because $T\Delta S^\ddagger$ grows with $T$. So the lower hill is not always the faster one. One of the errors in @sec:two-ideas-about-the-top is built on this.

## A long lever {#sec:pas-long-lever}

The entropy comes from the place where the line of Eyring meets $1/T = 0$. This is the same far place at which Chapter 5 read the factor $A$ (@sec:war-long-lever). The lever is the same, too: the axis is eight times as far away as the points of 1921 are wide.

So $\Delta S^\ddagger$ inherits the weakness of $\ln A$. By @eq:pas-link the two are one number, except for the factor $R$ and a constant. A factor $A$ that is uncertain by one and a half looks harmless. The same uncertainty in the entropy is ± 3 J/(K mol), and now it can decide about a *sign* (@fig:pas-entropy-from-far-away).

::: figure fig:pas-entropy-from-far-away {fig=p4-08-entropy-from-far-away width=1}
The five points of 1921 at the right, and the axis $1/T = 0$ at the left. The band holds the lines that the points allow, at one standard error, drawn ten times too wide. The entropy is read at the left end.
:::

So look at an entropy of activation with care. A rule to remember: an error of 1 kJ/mol in the enthalpy makes an error of about 3 J/(K mol) in the entropy at room temperature, because $1000/318 = 3.1$. A good table over 40 degrees gives you ± 1 kJ/mol, like the one of 1921. A table of three points with 5 percent of noise can give ± 9, and an entropy that may have the wrong sign. If a paper draws a conclusion from −8 J/(K mol), look first for the error.

## A tie that the noise makes {#sec:pas-tie}

Chapter 5 showed that slope and factor are tied (@fig:war-tied): a line that turns out too steep meets the far axis too high, and it still goes through the middle of the points. For the pass this has a consequence that is easy to miss.

A too large $\Delta H^\ddagger$ always comes with a too large $\Delta S^\ddagger$. To see how strong the tie is, we made 300 invented copies of the table of 1921, each with a new noise of 4 percent, and drew all 300 lines. @fig:pas-tied shows the pairs. They lie on a narrow line of their own, although nothing in the chemistry has changed.

::: figure fig:pas-tied {fig=p4-08-enthalpy-and-entropy-tied width=0.9}
Three hundred invented copies of one table. Each ring is the enthalpy and the entropy of one copy. The line has the slope 317.5 K, the mean temperature of the measurements. All the rings belong to one and the same reaction. Invented noise.
:::

The slope of this line is a temperature. You can guess which one: the temperature in the middle of the points, taken with the mean of $1/T$. There all lines cross, so there $\Delta G^\ddagger = \Delta H^\ddagger - T\Delta S^\ddagger$ hardly changes from copy to copy.

This matters when you read papers. Often somebody studies a family of similar reactions and plots their $\Delta H^\ddagger$ against their $\Delta S^\ddagger$. The points lie on a line, and the paper speaks of a law of nature. It may be one. But in 1976 three authors showed that errors do the same. They say in their abstract that such lines can be explained "in most cases" as an artefact of statistics or of handling the data. A correlation coefficient above 0.95 does "not imply chemical causation", they add [@krug1976]. They also give a test. Plot $\Delta H^\ddagger$ against $\Delta G^\ddagger$ at the mean temperature of the measurements. These two are not tied by the noise. If a pattern is left there, it is chemistry.

::: check chk:tight-and-loose
1. @fig:pas-check-sign shows four steps. Give the sign of $\Delta S^\ddagger$ for each of them, before you look at any number.
2. A step has $A = \qty{2e10}{1/s}$ near 25 °C. Is its pass tight or loose, and how large is $\Delta S^\ddagger$?
3. Pass X has $\Delta H^\ddagger = \qty{80}{kJ/mol}$ and $\Delta S^\ddagger = \qty{-40}{J/(K.mol)}$. Pass Y has 100 kJ/mol and +20 J/(K mol). At which temperature are they equally fast?
4. Somebody reports $\Delta S^\ddagger = -4 \pm 12$ J/(K mol) and says that the pass is tight. What do you say?
:::

::: figure fig:pas-check-sign {fig=p4-08-check-sign width=1}
For the check question 1. Four steps in a gas: a chain closes to a ring, a bond breaks, two molecules join, and a stiff ring opens.
:::

So far the counts were hidden in one letter, the entropy. For a small molecule you can write out every one of them. Three hydrogen atoms are small enough.
