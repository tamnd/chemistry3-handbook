---
title: Both in one orbital
---

We begin with the younger picture, for you know half of it already. Chapter 10 put one electron into the sum of two atoms. Now the second electron comes.

## A second electron in the low level {#sec:pic-two-in-the-low-level}

The low level has room for two electrons when their spins are opposite (Chapter 6). So the second one goes where the first one is.

::: definition def:pic-mo-function (The first picture: one orbital for two) {lean="none: a definition, with nothing to prove"}
Both electrons have the same *molecular orbital* $\psi_+$, the sum of the functions of the two atoms:
$$ \Psi_\mathrm{MO} = \psi_+(1)\,\psi_+(2)\times\tfrac{1}{\sqrt2}(\uparrow\downarrow - \downarrow\uparrow), \qquad \psi_+ = \frac{\mathrm{A} + \mathrm{B}}{\sqrt{2 + 2S}} . $$ {#eq:pic-mo-function}
:::

Two shorthands save ink in this chapter. A(1) stands for $\phi_\mathrm{A}(1)$, the function of atom A at the place of electron 1. And the spins are a singlet from here to @sec:pic-triplet, so we leave their part out.

::: example ex:pic-the-second-electron (What the second electron costs)
*The question.* At 1.6 bohr, is it worth it to put a second electron into the level?

*What we know.* The functions are those of unchanged hydrogen atoms. One electron in $\psi_+$ has −1.1385 hartree there, its motion and the pull of both protons. The push of the protons is $1/1.6 = 0.6250$. The push of the two clouds on each other is an area as well, over the places of both electrons. A program finds 0.5530 for it.

*The calculation.*
$$ E = 2 \times (\qty{-1.1385}{}) + \qty{0.6250}{} + \qty{0.5530}{} = -\qty{1.0990}{} . $$

*The answer.* Two free atoms have −1. So the molecule lies 0.099 hartree below them, and that is 2.70 eV.

*Does it make sense?* The ion had a depth of 1.76 eV with the same kind of function, and its best distance was 131.9 pm. The molecule is deeper, and its best distance is 84.8 pm. The second electron brings a push of 15 eV with it and pays for it. The push of the protons was there before. It is paid only once.
:::

So far there is no difficulty. The difficulty starts when we ask where the two electrons are *at the same time*.

## Multiply it out {#sec:pic-multiply-out}

::: example ex:pic-multiply-out (Four terms)
*The question.* What does the product $\psi_+(1)\,\psi_+(2)$ say about both electrons?

*The calculation.* Leave out the denominator and multiply, as you multiply $(a + b)(c + d)$:
$$ [\mathrm{A}(1) + \mathrm{B}(1)]\,[\mathrm{A}(2) + \mathrm{B}(2)] = \underbrace{\mathrm{A}(1)\mathrm{B}(2) + \mathrm{B}(1)\mathrm{A}(2)}_{\text{one at each atom}} + \underbrace{\mathrm{A}(1)\mathrm{A}(2) + \mathrm{B}(1)\mathrm{B}(2)}_{\text{both at one atom}} . $$ {#eq:pic-four-terms}

*Read it.* In the first two terms each atom has one electron. They are the *covalent* terms. In the last two one atom has both electrons and the other one has none: $\ce{H-}$ beside $\ce{H+}$. They are the *ionic* terms.

*The surprise.* All four have the same number in front. This picture finds the two electrons at one atom as readily as at two.
:::

::: figure fig:pic-four-terms {fig=q1-11-four-terms width=1}
The product of two sums has four terms. The dots 1 and 2 are the two electrons. The upper two terms are covalent, the lower two are ionic. Each has the number 1 in front.
:::

@fig:pic-four-terms has the four as pictures. Do not read them as four things that happen one after the other. They are four parts of one function, and they are there together.

## The plane of two electrons {#sec:pic-on-the-plane}

Chapter 6 gave us a sheet on which one point stands for two electrons: the place of electron 1 to the right, the place of electron 2 upwards. We put both protons on each axis. @fig:pic-both-on-the-plane shows the result, for electrons on the line through the protons.

::: figure fig:pic-both-on-the-plane {fig=q1-11-both-on-the-plane width=0.95}
The function of the first picture on the plane of two electrons, at 4 bohr. Each corner is one term. Both electrons at A: lower left. Both at B: upper right. One at each: the other two corners. All four hills are equal.
:::

Four hills stand at the four corners. Two of them lie on the diagonal, where both electrons are at one place. Two electrons push each other. Would you put them there as often as anywhere else?

You can make a small model of the sheet. Draw a square and cut it into four fields: AA, BB, AB and BA. Take four paper counters. Each stands for a quarter of the chance. For the first picture you lay one counter on each field. Leave the sheet on the table. In the next sections the counters move, and you will see at a glance what each step does.

## Half and half {#sec:pic-half-and-half}

::: derivation der:pic-half-ionic (Half covalent, half ionic, at any distance)
*Step 1. Two groups.* Call the covalent pair $C = \mathrm{A}(1)\mathrm{B}(2) + \mathrm{B}(1)\mathrm{A}(2)$ and the ionic pair $I = \mathrm{A}(1)\mathrm{A}(2) + \mathrm{B}(1)\mathrm{B}(2)$. Then @eq:pic-four-terms says
$$ \Psi_\mathrm{MO} = \frac{C + I}{2 + 2S} . $$

*Step 2. The numbers in front.* Both groups have the same one. The distance is only in the denominator, and that belongs to both.

*Step 3. The areas.* The area under $C^2$ has two squares, each 1, and twice the mixed term, which is $S \cdot S$. So it is $2 + 2S^2$. For $I^2$ it is the same, $2 + 2S^2$. Equal numbers in front and equal areas: the two parts have equal squares at *every* distance.

*Step 4. What is left over.* The whole area must be $(2 + 2S)^2 = 4 + 8S + 4S^2$. The two squares give $4 + 4S^2$. The missing $8S$ is the mixed area of $C$ and $I$. It belongs to neither of them.
:::

A word about words. In this chapter the *weight* of a term is the number in front of it. A *chance* goes with its square. And because of step 4, a chance for "covalent" is well defined only when the overlap is small.

There is a second way to count, and it has no such trouble. Cut space in two halves, with a plane in the middle between the protons. How often are both electrons in the *same half*? In the first picture each electron has the chance one half to be on the left, and it does not ask where the other one is. Two electrons are like two coins. Two coins show the same side in half of all throws. So the answer is 50 percent, at 1 bohr and at 1000 bohr (@fig:pic-half-ionic).

::: figure fig:pic-half-ionic {fig=q1-11-half-ionic-at-any-distance width=0.95}
How often both electrons are in the same half of space. For one orbital it is 50 percent at any distance. The grey points are the best functions that we computed: a little less near the bond length, and nearly nothing beyond 6 bohr.
:::

At the length of the bond this is not bad at all. The best functions give 42 percent there. But look at the right end of the figure. At 6 bohr the two atoms have little to do with each other, and the first picture still puts both electrons at one of them in every second look.

::: figure fig:pic-check-terms {fig=q1-11-check-terms width=0.95}
For question 1 of the check. Four pictures of two electrons at two atoms, or at three.
:::

::: check chk:both-in-one-orbital
1. In @fig:pic-check-terms, which pictures belong to an ionic term, and which to a covalent one?
2. Multiply out $[\mathrm{A}(1) - \mathrm{B}(1)]\,[\mathrm{A}(2) - \mathrm{B}(2)]$. Which terms get a minus?
3. Three coins, each for one electron, and three electrons in one half or the other. If they do not feel each other, how often are all three in the same half?
4. Somebody says: "At 1.6 bohr the second electron brings a push of 15 eV, so it must weaken the bond." What is missing in this sentence?
:::

One picture is on the sheet. Now we go back one year, to Zurich.
