---
title: Heavy Water
---

There is a cheap way to put deuterium into a reaction: run it in heavy water. You make no marked molecule, you only change the bottle. So this test is in many papers. It is also the one that is read wrongly most often, because it changes more than one thing.

::: definition def:kie-solvent (Solvent isotope effect) {lean="none: a definition, with nothing to prove"}
A **solvent isotope effect** is the rate constant in ordinary water divided by the rate constant in heavy water, $k_{\ce{H2O}}/k_{\ce{D2O}}$.
:::

## What changes places {#sec:kie-exchange}

Heavy water, $\ce{D2O}$, is water with two deuterium atoms. It is not radioactive, and it harms animals and plants when it takes the place of a large part of their water [@wikipediaheavywater2026]. In a balance it is 11 percent heavier than water (@sec:hyd-heavy-water).

Put a sugar or an amine into it. In a moment all hydrogen atoms on oxygen and nitrogen have changed places with deuterium, because such protons go back and forth between the molecules all the time (@sec:exh-swap). The hydrogen atoms on carbon stay (@fig:kie-exchange). So the bottle has marked three kinds of places at once: the water itself, each O−H and N−H bond of your molecule, and the acid or the base that you have put in.

::: figure fig:kie-exchange {fig=o3-08-heavy-water-exchanges width=1}
Glucose in heavy water. The five hydrogen atoms on oxygen have become deuterium. The seven on carbon are still what they were.
:::

A number from heavy water is an answer to the question "does any of all this count?" It does not say what.

## Glucose once more {#sec:kie-glucose-water}

The rings of glucose open and close in water without help, and faster with an acid or a base. In 1967 two chemists collected what the old measurements say for 20 °C [@isbell1967].

| Who opens the ring | $k_{\ce{H2O}}/k_{\ce{D2O}}$ |
| ------------------------ | ------ |
| water by itself | 3.87 |
| the acid, $\ce{H3O+}$ or $\ce{D3O+}$ | 1.39 |
| the base, $\ce{HO-}$ or $\ce{DO-}$ | 1.83 |

A later group found 2.97 ± 0.09 for the first row, at 25 °C, with a tenth of an alcohol in the water [@lewis2006]. You see how much a condition can do. But both numbers say the same thing: a proton moves on the pass. An O−H proton must go from the first oxygen atom, and another one must come to the oxygen atom in the ring. Water can do both.

Is 3 the effect of one proton with a medium effect, or of several protons with small ones?

## Many protons, one number {#sec:kie-many}

If several protons move on one pass, each brings its own factor, and the factors multiply. So 2.97 can be one proton with 2.97. It can be two protons with 1.72 each, because $1.72^2 = 2.97$. It can be three with 1.44 each (@fig:kie-many).

::: figure fig:kie-many {fig=o3-08-many-protons-one-number width=0.9}
Three ways to the same number. The height of each step is a factor. The number at the end cannot tell you how many steps there were.
:::

There is a trick that sometimes helps. Do not take pure heavy water. Mix ordinary and heavy water in several shares, and measure the rate in each mixture. Suppose half of the hydrogen is deuterium. With *one* counting proton, half of the molecules pass with H there and half with D. The rate lies exactly in the middle between the two ends, and the plot of the rate against the share is a straight line. With *two* counting protons only a quarter of the molecules have H in both places. The rate is lower than the middle, and the line hangs through (@fig:kie-parts).

::: figure fig:kie-parts {fig=o3-08-add-heavy-water-by-parts width=0.9}
A model. The rate against the share of heavy water when one, two or three equal protons share an effect of 2.97. The difference is largest near the middle.
:::

For the share $n$ of deuterium and for protons that each have the effect $K_1$, the model says
$$\frac{k_n}{k_0} = \left(1 - n + \frac{n}{K_1}\right)^{m},$$ {#eq:kie-parts}
where $m$ is the number of protons and $K_1^m$ is the whole effect.

Look at the figure with the eye of somebody who has to measure it. In the middle the three lines are at 0.67, 0.62 and 0.61. To tell one proton from two you need the rates within about 3 percent. To tell two from three you would need them within one percent. So a straight line is good evidence for one proton, and a bowed one says "more than one". It rarely says how many. For glucose the later group did this. The line is bowed, and they say "at least two" [@lewis2006].

## When heavy water is faster {#sec:kie-faster}

Many reactions with an acid go two or three times *faster* in heavy water [@wikipediaisotopeeffect2026]. No bond to deuterium breaks more easily there. The cause is one step earlier. A proton first jumps onto the molecule, fast and back and forth, and then the molecule with the extra proton reacts slowly. Deuterium prefers the stiffer one of two bonds, because the two floors lie further apart there. The bonds in $\ce{D3O+}$ are soft ones. So in heavy water, at each moment, *more* molecules carry the extra one. The slow step has more to work with.

So an inverse effect in heavy water is a sign of a fast balance before the slow step. You have seen the same logic in Chapter 7, where a slope of zero came from two halves.

What can you write, then, after an experiment in heavy water? This sentence is safe: "Something that can exchange counts up to the pass." For more, you need a second experiment.

::: check chk:kie-solvent
1. @fig:kie-check-solvent has three plots of the rate against the share of heavy water. What does each one say about the number of protons?
2. A reaction has $k_{\ce{H2O}}/k_{\ce{D2O}} = 1.0$. Does no proton move?
3. How large is the whole effect of two protons with 2.0 and 1.5?
4. Which hydrogen atoms of ethanol, $\ce{CH3CH2OH}$, change places in heavy water?
:::

::: figure fig:kie-check-solvent {fig=o3-08-check-solvent-effect width=1}
Three model plots for @chk:kie-solvent. The points have an error of 2 percent.
:::
