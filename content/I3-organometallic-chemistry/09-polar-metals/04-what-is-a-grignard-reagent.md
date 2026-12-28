---
title: What Is a Grignard Reagent?
---

Take out your sheet with the predictions. Now we open the third bottle, the one that worked for O2 through so many chapters. What is in it?

## The crystal {#sec:slk-crystal}

The first idea is to let something crystallize and to send X-rays through it. People did that. In the crystals that came from ether, phenylmagnesium bromide is what the label says, with two guests: one phenyl group, one bromine atom and the oxygen atoms of two ether molecules sit round the magnesium at the corners of a tetrahedron [@winokur1969].

::: figure fig:slk-crystal {fig=i3-09-magnesium-in-a-crystal width=1}
Magnesium with one carbon group, one bromine atom and two ether molecules, of which only the oxygen atoms are drawn. An ideal tetrahedron, not the measured places. On the right, two units with two bromine atoms as bridges.
:::

You know this shape from the last section. Magnesium brings two electrons, and two pairs are in its bonds. Two places are empty, and two oxygen atoms fill them. Other crystals from the same kind of solution hold two magnesium atoms with two bromine atoms between them [@cascella2025]. The bromine atom has pairs to spare, and one of them can fill the empty place of the neighbour.

So the label is right? For this crystal, yes. But a crystal shows what comes out of the solution first, and this is the particle that packs best. Dietmar Seyferth, who wrote about the history of these reagents, warned that the crystal does not necessarily tell "what species are swimming around in the solution". The review that we read quotes him [@cascella2025]. If you want to know who lives in a lake, you should not look only at the one that jumped into the boat.

## The solution {#sec:slk-solution}

::: figure fig:slk-solution {fig=i3-09-label-against-solution width=1}
On the left, what the label seems to say. On the right, a drawing of a solution with twelve magnesium atoms: single $\ce{RMgX}$, some $\ce{R2Mg}$, some $\ce{MgX2}$, and pairs held together by halogen. The solvent is left out. The numbers in the picture are chosen for the drawing.
:::

In 1929 Wilhelm Schlenk and his son, who had the same name, wrote down what happens between the particles [@wikipediaschlenkequilibrium2026]. Two $\ce{RMgX}$ meet, and one gives its carbon group for the halogen of the other.

::: definition def:slk-schlenk-equilibrium (Schlenk equilibrium) {lean="none: a definition, with nothing to prove"}
In a solution of a Grignard reagent the carbon groups and the halogens change places between the magnesium atoms, in both directions, until the mixture is at rest. This is the **Schlenk equilibrium**:
$$\ce{2RMgX <=> R2Mg + MgX2}.$$
Its constant is $K = \dfrac{[\ce{R2Mg}][\ce{MgX2}]}{[\ce{RMgX}]^2}$.
:::

::: figure fig:slk-two-equilibria {fig=i3-09-two-equilibria width=1}
Two things go on at the same time. Above, groups change places, and the number of particles stays the same. Below, two particles join over halogen bridges, and two become one.
:::

One warning before you use a number from a paper. Some authors write the reaction from right to left. Their constant is then 1 divided by ours. The review that gives us our numbers does so [@cascella2025]. A large constant there is a small one here. Always look at the equation first and at the number after it.

## From the constant to the share {#sec:slk-share}

How much of the magnesium is in $\ce{RMgX}$? Let $s$ be its share. We have as many carbon groups as halogens. So $\ce{R2Mg}$ and $\ce{MgX2}$ must be equal in amount, and each has the share $(1-s)/2$. Put this into $K$:
$$K = \frac{\left(\frac{1-s}{2}\right)^2}{s^2}, \qquad \sqrt{K} = \frac{1-s}{2s}.$$
Solve for $s$:
$$s = \frac{1}{1 + 2\sqrt{K}}.$$ {#eq:slk-share}

There is no concentration in it. On both sides stand two particles, so the volume cancels. If you thin the solution, the share of $\ce{RMgX}$ among the singles stays as it is.

::: example ex:slk-from-constant-to-share (Three constants)
*The question.* What share of the magnesium is $\ce{RMgX}$ when $K$ is 0.01, 0.0025 and 4?

*The roots* are 0.1, 0.05 and 2.

*The shares.* $1/1.2 = 0.833$, $1/1.1 = 0.909$, $1/5 = 0.20$. So 83, 91 and 20 percent.

*Look back.* The constant went down to a quarter, from 0.01 to 0.0025, and the share changed by only 8 percentage points. The root makes the share slow. And nobody ever gets 100 percent.
:::

::: figure fig:slk-share {fig=i3-09-share-against-constant width=1 interactive=share-of-rmgx}
The share of $\ce{RMgX}$ against the constant, from @eq:slk-share. The dots are at the constants of @ex:slk-from-constant-to-share and at one quarter. In the moving figure you slide the constant.
:::

What would you expect if magnesium did not care at all who sits on it?

::: example ex:slk-random-mixture (Dealt by chance)
*The question.* Half of all groups are R and half are X. Each magnesium takes two groups blindly. What is $K$?

*The first group* is R in half of the cases, and so is the second. Both are R in one case out of four, both X in one out of four. One of each remains for two cases out of four: R first or X first.

*The constant.* $K = 0.25 \times 0.25 / 0.5^2 = 0.25$, and half of the magnesium is $\ce{RMgX}$.

*Look back.* So $\ce{RMgX}$ has a head start that has nothing to do with bonds. There are two ways to deal it, and one way for each of the others. The paper lab of this chapter does it with cards.
:::

::: figure fig:slk-chance {fig=i3-09-chance-gives-one-quarter width=1}
Forty groups, half of them R, dealt to twenty magnesium atoms by a computer. A simulated picture with a fixed start. Below it, the mean of many deals.
:::

Now compare with what people measured, turned to our direction [@cascella2025].

| Reagent | Solvent | $K$ | Share of $\ce{RMgX}$ |
| --- | --- | ---: | ---: |
| $\ce{CH3MgBr}$ | diethyl ether | 0.0022 to 0.0031 | 90 to 91 % |
| $\ce{C2H5MgBr}$ | diethyl ether | 0.0021 | 92 % |
| $\ce{C6H5MgBr}$ | diethyl ether | 0.017 | 79 % |
| $\ce{CH3MgBr}$ | THF | 0.25 to 0.29 | 48 to 50 % |
| $\ce{C2H5MgBr}$ | THF | 0.20 to 0.60 | 39 to 53 % |
| $\ce{C6H5MgBr}$ | THF | 0.13 to 0.27 | 49 to 58 % |

Table: Constants of the Schlenk equilibrium for bromides. Where two values stand, different methods or different groups of people gave them. We computed the shares with @eq:slk-share.

In ether nine out of ten follow the label. In THF it is about half, and that is what chance would give. Look also at the spread: for the same bromide in the same solvent two measurements with heat differ by a factor of three. These constants are known roughly, and a share with three digits would be a lie.

Why does the solvent matter so much? THF is the better giver of pairs, and more of its small molecules fit round one magnesium atom. The more halogens a magnesium atom has, the poorer it is, and the more it gains from such guests. So THF helps $\ce{MgX2}$ most, and it draws the equilibrium to the right. This is the usual reason. It fits the table, but the table does not prove it.

## Who counted the pairs? {#sec:slk-pairs}

Your second prediction was about the mean particle. How can one count particles? Salt on an icy road does it for you: a liquid boils higher and freezes lower for each particle that is dissolved in it, whatever the particle is (P3, @def:osm-molality). Weigh in the substance, read the thermometer, and you have the number of particles. The mass divided by the number is the mean mass.

::: figure fig:slk-counted {fig=i3-09-particles-counted width=1}
How many formulas $\ce{RMgX}$ stand together in one particle, on average, against the concentration [@winokur1969]. The value 1 means that all are single, the value 2 that all are in pairs. The points are from measurements in ether, most of them at its boiling point, and in THF near 30 °C, collected in a thesis of 1969.
:::

@fig:slk-counted has three messages. With a *chloride* in ether the mean is close to 2: pairs, even in a thin solution. With a *bromide* in ether it begins at 1 and climbs with the concentration, because two particles find each other more often where there are many. This is your second prediction: thin the solution, and pairs fall apart. And in *THF* it is close to 1. The oxygen atoms of the solvent sit where the bridges would go.

The bridges are made of halogen and not of carbon [@winokur1969]. A bromine atom has pairs left over, and a carbon group has spent its only one.

What does the mean *not* tell you? Which of the three kinds you have. Pure $\ce{RMgX}$ has the mean 1. A mixture of $\ce{R2Mg}$ and $\ce{MgX2}$, half and half, has it too. The thermometer counts heads. It does not ask for names.

## One signal for three {#sec:slk-one-signal}

So ask for names. The hydrogen atoms on the carbon next to magnesium give a signal in the NMR spectrum, and in $\ce{RMgX}$ they should give another one than in $\ce{R2Mg}$. Two particles, two signals. At room temperature one often finds *one*.

::: figure fig:slk-one-signal {fig=i3-09-one-signal-for-three width=1}
A sketch of the signal of R at two temperatures. In the cold the groups stay long enough on one magnesium atom, and each particle has its signal. In the warm they change places too fast, and the instrument sees the mean. The curves are computed for two equal kinds, not measured.
:::

"One signal, so one substance." You know from A2 why this does not follow. When two places change faster than the instrument can tell them apart, their signals run together into one at the mean place (@sec:exh-slow-middle-fast). One signal means *one kind, or several that change fast*. A thesis from Caltech shows it with cadmium, a relative of zinc: a mixture of methylcadmium bromide with its partners had one signal at room temperature, and distinct signals at −100 °C [@winokur1969].

There was a time when people went wrong here in the other direction. In 1957 a group mixed diethylmagnesium with magnesium bromide whose magnesium was radioactive, and looked for the label on the other side. They found no exchange. A second sort of magnesium, from another source, *did* change places, and they blamed impurities in it [@winokur1969]. So they wrote the reagent as one particle, $\ce{R2Mg.MgX2}$, in which the two magnesium atoms do not change roles. Then others counted particles, and that did not fit. The leader of the first group did his own experiment once more. This time the label spread evenly over both. Only one impure sort of metal still gave no exchange [@winokur1969]. So there was an impurity, it seems, but in the sort that said no. It took an experiment of another kind to make people look for it there. The thesis tells it without a word of blame, and so do we.

## Why O2 could be so calm {#sec:slk-calm}

If there are four or five kinds of particles, why did one formula give the right product each time?

::: figure fig:slk-same-product {fig=i3-09-same-product-all-the-same width=1}
Whichever particle gives its carbon group, the carbon atom of the carbonyl group receives the same thing: R with its pair. And what is used up comes back from the others.
:::

First, all particles with a bond from carbon to magnesium offer the same thing: a rich carbon atom. Whoever gives it, the product has the same new bond. Second, the kinds change into each other fast. If one of them reacts and becomes rare, the law of mass action refills it from the others (@law:far-mass-action). In the end each R has been handed over, wherever it sat in the beginning.

This is what an address does. The letter reaches the house, whoever opens the door. Do not throw the formula $\ce{RMgX}$ away. Use it for the *sum*: how many carbon groups, how much magnesium, which product. Put it aside when you ask *who* reacts, *how fast*, or what a spectrum shows. Calculations for the attack on a carbonyl group find several particles that react about equally well, some with one magnesium atom and some with two [@cascella2025]. So "which one is the true reagent?" has no single answer.

::: check chk:slk-which-solvent
@fig:slk-check-solvent has three solutions A, B and C.

1. In which one does the label tell the truth for most of the magnesium?
2. One of them is close to chance. Which?
3. In which one are there most pairs, and can you tell this from the constant?
4. You thin solution B to a tenth. What happens to its share of $\ce{RMgX}$, if you count the singles only?
:::

::: figure fig:slk-check-solvent {fig=i3-09-check-which-solvent width=1}
Three solutions for the check questions, with a constant and a mean size for each. The numbers are made up for the question.
:::
