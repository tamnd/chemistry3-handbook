---
title: Acid and base
---

The smallest helper is a proton. It has no electrons of its own, and it goes to any place where a molecule has a free pair. Where it sits it pulls, and a bond nearby gets weaker (@sec:pro-pull in P2). Its opposite, the hydroxide ion, takes a proton away and leaves a pair behind that pushes. Both can open a new way. Both come back at the end. And in water both are always there.

So each reaction in water has three ways, not one. And if you change the pH you turn two of the pipes at the same time, one up and one down. What does the rate do then? In 1907 C. S. Hudson had the numbers for a good answer [@hudson1907].

## Sugar that turns light less and less {#sec:hel-mutarotation}

Dissolve glucose in water. Nothing seems to happen. But put the solution between two polarising filters, and you find that it turns the light. A fresh solution turns it a lot. After an hour it turns it less, and after some hours it stays at about half. *Something in the clear water is still changing.*

The molecule is a ring, and one of its OH groups can point down or up. In the crystal it points down in all molecules. In water the ring opens for a moment and closes again, and then the group can point either way. So it is a reaction with an end in the middle, $\ce{A <=> B}$, and it nears its end with the constant $k' = k_\mathrm{f} + k_\mathrm{b}$, both directions together. Acid makes it faster. Base makes it much faster. But the light at the end is the same each time, as @law:hel-same-equilibrium says it must be.

Hudson measured seven solutions, one with nothing in it and six with acid, and took six with a weak base from a paper of Osaka. @fig:hel-rate-against-ph has all of them.

::: figure fig:hel-rate-against-ph {fig=p4-11-rate-against-ph width=1}
The rate constant of the change of glucose in water at 25 °C, against the pH. Filled points: thirteen measured solutions, from Hudson and from Osaka. Line: @eq:hel-ph-law with the three constants of Hudson. Table 2 of [@hudson1907], changed to natural logarithms.
:::

A valley. It is flat at the bottom, and it goes up on both sides. And one thing is odd: the bottom is not at pH 7. Before you read on, look at @fig:hel-rate-against-ph and say what this means. Which of the two helpers is the stronger one?

## Three ways in one law {#sec:hel-three-ways}

::: law law:hel-ph-law (Rate and pH) {lean="none: a sum of three ways, tested here with the points of 1907"}
If a reaction in water goes by itself, with $\ce{H+}$ and with $\ce{OH-}$, and the three ways do not disturb each other, then
$$ k' = k_0 + k_\mathrm{H}[\mathrm{H^+}] + k_\mathrm{OH}[\mathrm{OH^-}]. $$ {#eq:hel-ph-law}
The constants $k_\mathrm{H}$ and $k_\mathrm{OH}$ belong to one reaction, one solvent and one temperature.
:::

This is @eq:hel-ways-add with two helpers. For glucose at 25 °C the three constants are
$$ k_0 = \qty{0.0221}{min^{-1}}, \qquad k_\mathrm{H} = \qty{0.594}{L/(mol.min)}, \qquad k_\mathrm{OH} = \qty{2.25e4}{L/(mol.min)}. $$

Compare the last two. *The hydroxide ion is nearly forty thousand times as strong a helper as the proton.* That is why the bottom lies on the acid side. At pH 7 the few hydroxide ions already do more than the protons.

@fig:hel-three-constants takes the curve apart. Its axis for the rate goes in powers of ten, and then each of the three ways is a straight line. The way with acid falls by a factor of ten for each step of pH. The way with base rises by ten. The way with nothing is flat. The curve follows the highest of the three, and rounds the corners.

::: figure fig:hel-three-constants {fig=p4-11-three-constants width=1}
The curve is a sum of three lines. Left arm: $k_\mathrm{H}[\mathrm{H^+}]$. Right arm: $k_\mathrm{OH}[\mathrm{OH^-}]$. Floor: $k_0$. An arm meets the floor where both are equal, at pH 1.4 and at pH 7.8.
:::

So you can read such a picture in ten seconds. *Is there an arm on the left?* Then acid helps. *An arm on the right?* Then base helps. *Is there a flat floor?* Then the reaction has a way without either, with water only. And an arm with the slope one says that *one* proton, or one hydroxide ion, is there in the step that counts.

::: example ex:hel-ph-valley (Three constants from three points)
You have three solutions, and you can do this on paper.

| | $[\mathrm{H^+}]$ or $[\mathrm{OH^-}]$, mol/L | $k'$, 1/min |
| --- | --- | --- |
| 1 | $[\mathrm{H^+}]$ = 0.10 | 0.0815 |
| 2 | $[\mathrm{H^+}]$ = 0.010 | 0.0279 |
| 3 | $[\mathrm{OH^-}] = 5.5 \times 10^{-6}$ | 0.147 |

*The acid way.* In 1 and 2 there is almost no hydroxide, so its way drops out. The difference is $0.0815 - 0.0279 = 0.0536$ for 0.090 mol/L, so $k_\mathrm{H}$ = 0.0536/0.090 = 0.60 L/(mol min).

*The floor.* From point 2: $k_0 = 0.0279 - 0.60 \times 0.010 = \qty{0.0219}{min^{-1}}$.

*The base way.* In 3 there is almost no acid. So $k_\mathrm{OH} = (0.147 - 0.0219)/(5.5 \times 10^{-6}) = \qty{2.3e4}{L/(mol.min)}$.

*A test.* You did not use pure water. There $[\mathrm{OH^-}] = 1.2 \times 10^{-7}$ mol/L, and the law says $0.0219 + 2.3 \times 10^4 \times 1.2 \times 10^{-7} = 0.0247$. The measured value is 0.0244.
:::

Three points give three constants, and that is no proof of anything. The fourth point is the first one that can say no. Hudson had thirteen, and his formula misses them by about 4 percent on average. In @fig:hel-ph-valley you can turn the three constants with your own hand until the curve meets the points. You will notice something useful: each constant has its own piece of the curve, and on the other pieces it does nothing.

::: figure fig:hel-ph-valley {fig=p4-11-ph-valley width=1 interactive=ph-valley}
Three constants and thirteen points. On paper: the best curve, and the same curve with each constant three times as large. In the reader you move the constants, and see how far the points are from the curve.
:::

## Where is the bottom? {#sec:hel-bottom}

The rate is lowest where the falling arm is as high as the rising one, so at $k_\mathrm{H}[\mathrm{H^+}] = k_\mathrm{OH}[\mathrm{OH^-}]$. In water the product $K_\mathrm{w} = [\mathrm{H^+}][\mathrm{OH^-}]$ is fixed. Put $[\mathrm{OH^-}] = K_\mathrm{w}/[\mathrm{H^+}]$ in, and solve:
$$ [\mathrm{H^+}]_\mathrm{slowest} = \sqrt{\frac{k_\mathrm{OH}K_\mathrm{w}}{k_\mathrm{H}}}. $$ {#eq:hel-bottom}

With Hudson's numbers, and the $K_\mathrm{w} = 1.4 \times 10^{-14}$ that he used, this is $2.3 \times 10^{-5}$ mol/L, or pH 4.6. If both helpers were as strong as each other, it would be pH 7. Each factor of a hundred between them moves the bottom by one step.

And now a riddle that worried people at the time. Pure water: 0.0244 per minute. Add a trace of acid, a thousandth of a mole in a litre: 0.0226. *The acid made it slower!* Is this an anti-helper? No. In pure water the hydroxide ions, few as they are, carry 11 percent of the reaction. The trace of acid takes them away. The new way with acid is still too thin to make up for it. You closed one pipe and opened another, and the first was wider.

This is useful for more than sugar. If you want something to *last* in water, you look for the bottom of its valley (@exr:hel-longest-life).

## What the proton does there {#sec:hel-proton-first}

Why should a proton help at all? Look at @fig:hel-proton-first. In an ester the carbon of a $\ce{C=O}$ holds one more oxygen, and this one leads on to another carbon. Water can take it apart, but water is a weak partner, and the carbon atom does not pull at it much. Now a proton sits down on the oxygen of the $\ce{C=O}$. This oxygen pulls harder at its pair, the carbon gets more positive, and water comes in more easily. At the end the proton leaves. It was a guest.

::: figure fig:hel-proton-first {fig=p4-11-proton-first width=1}
The first two steps of the acid way of an ester with water. First the proton comes, fast, and it can go again as fast. Then the water comes in, and this is slow. Each arrow is one pair of electrons. The steps after this are fast and are left out.
:::

From these steps you get the law. Write S for the ester and $\ce{SH+}$ for the ester with the proton. The proton comes and goes fast, so S and $\ce{SH+}$ stay in balance. With $K_\mathrm{a}$ for the loss of the proton,
$$ [\mathrm{SH^+}] = \frac{[\mathrm{H^+}][\mathrm{S}]}{K_\mathrm{a}}, \qquad r = k_2[\mathrm{SH^+}] = \frac{k_2}{K_\mathrm{a}}[\mathrm{H^+}][\mathrm{S}]. $$ {#eq:hel-proton-first}
So $k_\mathrm{H} = k_2/K_\mathrm{a}$. It has two parts, how many molecules hold a proton, and how fast these react. Few hold one, fewer than one in a million, but each of them is much faster.

The way with base is different. $\ce{OH-}$ does not wait at the oxygen. It is itself a better partner than water, and goes straight for the carbon.

## Not each reaction has two arms {#sec:hel-one-arm}

::: figure fig:hel-only-one-arm {fig=p4-11-only-one-arm width=1}
Three reactions, three shapes. Left: only the arm of the acid, as in the splitting of cane sugar. Middle: a floor and one arm. Right: a hill, as many enzymes have it. Drawn with invented constants.
:::

Cane sugar in water splits with acid and does nothing with base (@fig:hel-only-one-arm, left). Arrhenius used it in 1889 with an acid in it, and you met his numbers in Chapter 5 (@fig:war-sugar-of-1889). Its picture has one arm and no floor that anybody can see.

The picture on the right goes *up* in the middle. This is an enzyme. It needs one of its groups with a proton and another one without, and only in the middle are both as they should be. Such a hill is not a sum of ways. It is one way that has two switches.

There is a trap here too. The proton can come from $\ce{H3O+}$, or straight from any acid that is near, for example from the acid of the buffer. If the buffer helps, then two solutions with the same pH and different amounts of buffer have different rates. So before you blame the pH, do a run with half the buffer. If $k'$ stays, the pH is all there is. If $k'$ moves, there is a fourth way (@exr:hel-general-acid).

::: check chk:acid-and-base
1. A reaction in water has $k_0 = \qty{1.0e-6}{s^{-1}}$, $k_\mathrm{H} = \qty{0.010}{L/(mol.s)}$ and $k_\mathrm{OH} = \qty{1.0}{L/(mol.s)}$. What is $k'$ at pH 6, at pH 4 and at pH 2? Take $K_\mathrm{w} = 1.0 \times 10^{-14}$.
2. For the same reaction: where is the bottom of the valley?
3. Somebody finds that a reaction is slower at pH 5 than in pure water and says "acid is an inhibitor". Which other story fits, and which one more run would decide?
4. Read the three curves in @fig:hel-check-ph-curve. For each one: which ways are there?
:::

::: figure fig:hel-check-ph-curve {fig=p4-11-check-ph-curve width=1}
For check question 4. Three invented reactions.
:::
