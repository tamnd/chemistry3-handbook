---
title: The left hand
---

The α carbon has four neighbours. In nineteen of the twenty amino acids they are all different. You know from Volume O1 what this means: there are two of each, and they are mirror images (@def:mir-enantiomers). Which of the two do living things use?

## Two forms, one in use {#sec:ami-two-forms}

@fig:ami-two-hands shows alanine twice. Turn one of them as you like: you cannot lay it on the other. The two forms are called L-alanine and D-alanine. The letters are small capitals in many books, and they come from an old comparison with a sugar-like molecule. They do *not* say in which direction a solution turns light.

::: figure fig:ami-two-hands {fig=b1-03-two-hands-alanine width=1 interactive=two-hands-alanine}
L-alanine and D-alanine, side by side, with a mirror between them. In the reader you turn both. In print, @fig:ami-corn has the rule that tells them apart.
:::

The answer of nature is short. *All amino acids that the ribosome puts into proteins are L*, in a bacterium and in you. Glycine is the exception, because its side chain is a second H. It has no stereocentre and no hand.

D-amino acids are not forbidden. The walls of many bacteria contain D-alanine and D-glutamate, and the brain has some free D-serine [@wikipediadamino2026]. But they are made by special enzymes and do not go through the ribosome.

## Read the hand from a drawing {#sec:ami-read-the-hand}

You need a rule that works on paper. Take the drawing in your mind and turn the molecule until the H points *towards your eye*. The other three neighbours now lie around the α carbon like the numbers of a clock. Read them in the direction of the clock, and begin with the group with the two oxygens: CO, then R for the side chain, then N. If you can read *CORN* clockwise, it is L (@fig:ami-corn).

::: figure fig:ami-corn {fig=b1-03-corn-rule width=1}
The CORN rule. The H points towards you and hides the α carbon. Read CO, R, N. Clockwise is L, and the other way is D.
:::

Does the rule hold for a real protein? The measured structure of lysozyme, file 1HEW in the Protein Data Bank, has the place of each atom [@cheetham1992]. For this chapter a program took all 117 of its amino acids that have a hand, looked at each one from the side of its H, and read the three neighbours. It found "CORN" clockwise 117 times out of 117.

What if the H in a drawing points away from you? Then do not turn anything in your head. Read CORN as it stands and take the *opposite* answer. A clock on a glass door runs backwards for the person on the other side.

::: example ex:ami-read-one (Which hand is this?)
A drawing of serine has the α carbon in the middle. $\ce{COO-}$ points up, $\ce{NH3+}$ is on the left, the side chain $\ce{CH2OH}$ is on the right. The H is on a wedge that points towards you. Which hand is it?

*Solution.* The H is towards you, so read directly. CO is up, R is on the right, N is on the left. From the top to the right to the left is clockwise. It is *L-serine*.

*Check.* Exchange two neighbours in the drawing, for example $\ce{NH3+}$ and $\ce{CH2OH}$. Now you read counterclockwise and get D. One exchange always turns the hand over, as in @sec:mir-image.
:::

You know another way to name a hand, with *R* and *S*. It ranks the four neighbours by their atomic numbers. For the α carbon of alanine the order is N, then the C with two oxygens, then $\ce{CH3}$, then H, and L comes out as *S*. The same is true for eighteen of the nineteen.

The one exception is a good lesson. In *cysteine* the side chain is $\ce{CH2SH}$. Sulfur has a higher atomic number than oxygen, so the side chain climbs over the $\ce{COO-}$ in the ranking. L-cysteine is *R* (@fig:ami-cysteine). Nothing in the molecule has turned. A rule for names has changed its mind. This is why people who work with proteins stay with L and D.

::: figure fig:ami-cysteine {fig=b1-03-cysteine-exception width=1}
L-serine and L-cysteine have the same shape. The numbers are the ranks of the *R* and *S* rule. The two middle ranks change their places, and so does the letter.
:::

## Why only one? {#sec:ami-why-one}

A chain can be made of L or of D. The energy is the same for a molecule and for its mirror image. So why not both, as they come?

Count what would happen. Lysozyme has 129 amino acids, and 12 of them are glycine. That leaves 117 centres with a choice. If each of them could be L or D by chance, the same list of side chains would give
$$ 2^{117} = \qty{1.7}{} \times 10^{35} $$
different molecules. (Isoleucine and threonine have a second centre in the side chain, which makes it even more.) One gram of lysozyme has only about $4 \times 10^{19}$ molecules. No two of them would be the same, and no two would fold in the same way.

*With one hand, one list gives one molecule.* That is the reason to use only one. It is not a reason to use the left one. Why life took L and not D is an open question, and the notes of this chapter come back to it.

::: check chk:the-left-hand
1. Which two of the four drawings in @fig:ami-check-hands show the same hand? Name the hand of each drawing.
2. Why is there no D-glycine?
3. A bottle says "L-alanine". What can you say about the direction in which its solution turns light?
4. A chain has ten amino acids, two of them glycine. How many different molecules are possible if L and D come by chance? (No isoleucine or threonine is in it.)
:::

::: figure fig:ami-check-hands {fig=b1-03-check-two-hands-of-four width=1}
For check question 1. Four drawings of alanine. A wedge comes towards you, and a dashed bond goes away from you.
:::
