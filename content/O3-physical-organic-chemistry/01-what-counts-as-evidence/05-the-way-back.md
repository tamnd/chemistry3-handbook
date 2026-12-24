---
title: The way back
---

You walk over a mountain by the lowest pass. In the evening you want to go home. Which pass do you take? The lowest one, and that is the same one. It does not matter from which side you look at the mountains.

Molecules have no map, but they come to the same end.

## The same pass both ways {#sec:evi-same-pass}

At equilibrium each step runs forward as often as it runs back. You know this as detailed balance (@def:ste-detailed-balance), and it holds for *each* single step, not only for the sum. So take a reaction with two passes, and let 100 molecules in a second go over the first one and 1 over the second. Then 100 come back over the first one, and 1 over the second.

::: law law:evi-way-back (Microscopic reversibility) {evidence=lab:ste-the-iodide-of-1899 lean="none: it follows in one line from detailed balance, for one mixture at one temperature"}
At equilibrium a reaction runs back over the same passes as forward, step by step in the opposite order, and each pass carries as many molecules in one direction as in the other. This is **microscopic reversibility**. The main way forward is the main way back.
:::

::: figure fig:evi-same-pass-both-ways {fig=o3-01-same-pass-both-ways width=1}
Two passes between the same two valleys. From the left the solid pass is the lower one, and from the right too. If it is 20 kJ/mol lower, about 3200 molecules take it for each one that takes the dashed pass, in both directions.
:::

The idea is old. Rudolf Wegscheider showed in 1901 that the constants of a ring of reactions depend on each other, and Gilbert Lewis gave the principle its general form in 1925 [@wikipediamicroscopic2026; @lewis1925].

## A loop that cannot be {#sec:evi-loop}

What does the law forbid? It forbids a mechanism that goes there by one road and home by another.

::: figure fig:evi-forbidden-loop {fig=o3-01-forbidden-loop width=1}
There over one pass, back over another one. At equilibrium the molecules would walk round and round for ever. Nothing would drive them, so the loop is crossed out.
:::

Here is a case that looks harmless. With a strong acid as a helper, an ester and water turn into an acid and an alcohol, and the same helper lets the acid and the alcohol make the ester again (@sec:acy-with-acid). Somebody writes two mechanisms:

- *There:* water comes to the carbon atom of the C=O, and the alcohol leaves.
- *Back:* the oxygen atom of the acid comes to the $\ce{CH2}$ of the alcohol from behind, and water leaves from there.

Both rows of arrows are in good order, and both give the right products. But put them into one flask at equilibrium. On the way there the bond between the C=O and the oxygen atom is cut. On the way back another bond is made, that between oxygen and $\ce{CH2}$. That is the loop of @fig:evi-forbidden-loop. One of the two rows can go, or both. The pair cannot stay.

::: example ex:evi-back-with-a-mark (One experiment, two answers)
*The question.* In water with heavy oxygen and a little strong acid, the ester gives an acid with the mark, and the alcohol has none. What do you foretell for the way back, when common acid and an alcohol with heavy oxygen make an ester?

*Read the way there.* The alcohol left with its own oxygen atom. So the bond between this oxygen atom and the C=O was cut.

*Turn the film round.* On the way back the same bond is made. The alcohol comes to the C=O with its own oxygen atom.

*Answer.* The heavy oxygen of the alcohol is in the ester, and the water that forms is common water. No heavy oxygen in the ester would be a sensation: either one of the two experiments is wrong, or they did not run under the same conditions.
:::

In 1938 Irving Roberts and Harold Urey made this kind of experiment with benzoic acid, methanol and heavy oxygen. We have seen the title of their paper only [@roberts1938], so we do not tell you their numbers.

## Where the law stops {#sec:evi-where-it-stops}

Three limits belong to it, and each of them is easy to forget.

- *One mixture, one temperature.* An ester is cut in base and made in acid. These are two flasks, and the law does not tie them together.
- *Many roads are allowed.* A reaction may use ten passes at once. The law only says that each of them carries the same number both ways.
- *Light is another matter.* If a lamp lifts the molecules, the mixture is not at equilibrium, and a loop is possible, because the lamp pays for it.

## The ladder of evidence {#sec:evi-ladder}

You have four witnesses now: the clock, the mark, the crossover test and the way back. More will come. @fig:evi-ladder-of-evidence has them in the order of what they can rule out, and the table says it in words. Chapter 14 will need every row.

::: figure fig:evi-ladder-of-evidence {fig=o3-01-ladder-of-evidence width=1}
The witnesses of this volume. A higher step asks a finer question. No step is the last one, and a high step is worth nothing if a low one is broken.
:::

| Observation | It can rule out | It cannot say | Chapter |
| --- | --- | --- | --- |
| order of reaction | each mechanism whose slow step and what stands before it have another composition | in which order things happen before the slow step | 1, 5 |
| a marked atom in the product | the bond that did not break | how fast | 1 |
| mixed pairs in a crossover test | a step that keeps both parts together | why they part | 1 |
| entropy and volume of activation | a loose pass if both are clearly negative, a tight one if both are clearly positive | a single structure; the solvent has its share | 6 |
| slope for a row of substituents | the wrong sign of charge | how much charge, without a scale | 7 |
| isotope effect of 6 or 7 | a slow step that leaves this bond whole | that the effect of 1 means "no break" | 8 |
| ratio of two products | two passes of equal height, if the ratio is far from 1 | which shape is common, if the shapes change fast | 9 |

The second row needs a word. A marked atom rules out that *another* bond than the one you found has broken.

## A tree for one reaction {#sec:evi-tree}

Put it all together for the ester on the desk. In @fig:evi-decision-tree you answer three questions, one after another, and watch what is left. Try the other order as well. The same models die, and some orders need fewer days.

The tree has a rule: each model claims that nothing else goes on beside it. Without this rule a mark that is lost would not rule out a single step, because the exchange could be a dead end beside it (@sec:evi-mark-silent). And look at the answer "no" at the third question. It leaves A1 and A2, so it rules out nothing that the first two questions had left. A middle that always goes forward gives no mark back.

::: figure fig:evi-decision-tree {fig=o3-01-decision-tree width=1 interactive=decision-tree}
Three questions to an ester and hydroxide, and four models. A question is a day in the laboratory. The word on each line is an answer, and the letters are the models that it leaves. Each model claims that nothing else goes on beside it.
:::

::: figure fig:evi-check-back-the-same-way {fig=o3-01-check-back-the-same-way width=1}
For the questions. Three pairs of mechanisms, there (above) and back (below), each for one mixture at equilibrium.
:::

::: check chk:evi-back
1. Which pairs of @fig:evi-check-back-the-same-way are allowed?
2. A pass from the left is 60 kJ/mol high, and a second one 75. The products lie 10 kJ/mol below the reactants. How high are the two passes from the right, and which one is the main way back?
3. An ester is cut by hydroxide over one pass and made with an acid as the helper over another one. Does this break the law?
4. Which question of @fig:evi-decision-tree would you ask first if you had only one day?
:::
