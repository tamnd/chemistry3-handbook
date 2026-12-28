---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess before you compute, and write the guess down. Use 1 $E_\mathrm{h}$ = 2625.5 kJ/mol and $RT$ = 2.479 kJ/mol at 25 °C. All of this is work on paper.

## First steps

::: exercise exr:pln-three-conversions {level=1 kind=computation}
Change the unit.

- *(a)* −1.1167 $E_\mathrm{h}$, the energy of the hydrogen molecule from the small card of Q1, Chapter 13, into kJ/mol.
- *(b)* 0.00010 $E_\mathrm{h}$ into kJ/mol.
- *(c)* 436 kJ/mol, the strength of the bond of $\ce{H2}$, into $E_\mathrm{h}$.
- *(d)* A paper prints two total energies with three decimals and discusses a gap of 2 kJ/mol. What do you say?
:::

::: exercise exr:pln-name-the-two-runs {level=1 kind=context}
Name the two sides of each question, and say whether the atoms balance.

- *(a)* How much energy does it cost to press a molecule of ammonia flat? (The gas burns skin and eyes and is toxic to breathe [@pubchemammonia2026].)
- *(b)* How strongly do two water molecules hold each other?
- *(c)* Does formaldehyde give off heat when it takes up hydrogen and becomes methanol? (Formaldehyde burns the skin and can cause cancer [@njformaldehyde2016], and methanol is a poison that can blind and kill [@pubchemmethanol2026]. Here they are only names in an equation.)
- *(d)* Is the $\ce{O-H}$ bond of methanol longer than that of water?
:::

::: exercise exr:pln-size-of-a-vibration {level=1 kind=estimation}
Water has three vibrations, near 3700, 1600 and 3800 cm⁻¹. Each keeps half a quantum even at 0 K. A wave of 1000 cm⁻¹ has a quantum of 11.96 kJ/mol.

- *(a)* Guess: is the energy of this trembling closer to 1, to 50 or to 1000 kJ/mol?
- *(b)* Compute it, in kJ/mol and in $E_\mathrm{h}$.
- *(c)* Which part of the total energy is it? And how does it compare with a gap of 4 kJ/mol?
- *(d)* The trembling is not in $E$. When may you forget it in a difference?
:::

::: exercise exr:pln-read-the-file {level=1 kind=context}
Take the input file of @fig:pln-input. For each change, say whether the energy that comes out changes, and whether the model, the question or only the picture on the page has changed.

- *(a)* Somebody moves all three atoms by 1 Å to the right.
- *(b)* Somebody changes `cc-pvdz` into `cc-pvtz`.
- *(c)* Somebody changes the charge to 1 and the number of unpaired electrons to 1.
- *(d)* Somebody types the coordinates in bohr and leaves the rest as it is.
- *(e)* Somebody writes a line above the file: "water at 25 °C".
:::

::: exercise exr:pln-one-wrong-unit {level=1 kind=data}
Four people computed the gap between the bent and the straight shape of butane in the same way. Their notes are invented, and one of them wrote a wrong unit.

| Person | Gap |
| --- | --- |
| A | 0.00107 $E_\mathrm{h}$ |
| B | 2.81 kJ/mol |
| C | 0.67 kJ/mol |
| D | 0.0291 eV |

- *(a)* Bring all four to kJ/mol. One eV is 96.485 kJ/mol.
- *(b)* Who is wrong, and which unit did this person mean?
- *(c)* Which share of the molecules is bent at 25 °C by the note of B, and which by the note of C as it stands? Is it a small mistake?
:::

## Two ideas, or a graph

::: exercise exr:pln-factor-both-ways {level=2 kind=derivation}
Let $f$ be the factor by which an equilibrium constant is wrong.

- *(a)* Show that an error $\delta = RT\ln f$ belongs to the factor $f$.
- *(b)* Which error costs a factor of two at 25 °C?
- *(c)* A substance reacts in two steps, one after the other, and both Gibbs energies are too high by 3 kJ/mol. By which factor is the constant of the whole reaction wrong? How does this follow from the two factors?
- *(d)* A factor of ten costs 5.7 kJ/mol at 25 °C. How much at 500 K?
:::

::: exercise exr:pln-three-gaps {level=2 kind=computation}
Three pairs of shapes, A and B, with one shape of each kind. The gap is $E_\mathrm{B} - E_\mathrm{A}$ in kJ/mol. Take it as a gap in Gibbs energy at 25 °C.

| Pair | Gap | Error of the method |
| --- | --- | --- |
| 1 | 12 | 8 |
| 2 | 3 | 2 |
| 3 | 6 | 8 |

- *(a)* Draw the three bands on one line with zero marked.
- *(b)* For which pairs is it certain that A is more common?
- *(c)* Compute the smallest and the largest share of B for each pair.
- *(d)* For which pair does a better method bring most, if you want to know the *share*? And if you want to know the *sign*?
:::

::: exercise exr:pln-one-atom-in-gas {level=2 kind=context views=true}
A program gives $E$ for one argon atom in empty space. Somebody asks for "its Gibbs energy of solution in water".

- *(a)* In a picture: draw the two sides of this question. How many particles must be in each box?
- *(b)* In symbols: write the Gibbs energy of solution as a difference. Which term does the program have a part of?
- *(c)* In words, for a friend who has not read this chapter: why can no calculation of the one atom give the answer?
- *(d)* What else must be fixed before the number has one value? Think of how much argon is in one litre on each side.
:::

::: exercise exr:pln-paragraph-with-holes {level=2 kind=context}
@fig:pln-paragraph has a paragraph from the methods section of a paper. We invented it, and such paragraphs exist.

- *(a)* Find the four holes. For each, write the question that you would send to the author.
- *(b)* Which hole makes the number useless, and which only makes it hard to repeat?
- *(c)* Write the paragraph again with invented but complete entries. How many more words do you need?
:::

::: figure fig:pln-paragraph {fig=q2-01-problem-paragraph-with-holes width=1}
For @exr:pln-paragraph-with-holes. An invented methods paragraph with four holes.
:::

::: exercise exr:pln-eight-digits {level=2 kind=context views=true}
Two programs give the same energy to eight digits for the same input.

- *(a)* In a list: write three mistakes that this agreement excludes, and three that it does not.
- *(b)* In a picture: draw a target with the measured value in the middle. Mark the two programs. Then mark the same two programs with another set of functions.
- *(c)* In one sentence: what would two programs show that agree in only three digits?
- *(d)* A paper says, "The result was confirmed with a second program." What was confirmed?
:::

::: exercise exr:pln-hidden-question {level=2 kind=context}
"Is A more stable than B?" is short for a longer question. Write the longer one for each case, and say whether it can be answered with two energies.

- *(a)* Is ethanol more stable than dimethyl ether?
- *(b)* Is acetone more stable than water?
- *(c)* Is the shape of alanine with two charges more stable than the neutral one?
- *(d)* A mixture of hydrogen and oxygen stands in a closed vessel for a hundred years. Is it stable?
:::

## An evening

::: exercise exr:pln-share-to-five {level=3 kind=derivation}
Two shapes, one of each kind, have the gap $\Delta$. The share of the upper one is $x = 1/(1 + \mathrm{e}^{\Delta/RT})$.

- *(a)* Show that a small error $\delta$ in the gap changes the share by $-x(1 - x)\,\delta/RT$.
- *(b)* For which gap is the share most sensitive? How good must the gap be there, so that the share is right to 0.05 at 25 °C?
- *(c)* Now take $\Delta$ = 10 kJ/mol. Do not use the formula of (a), but compute how far the gap may fall until the share has gone up by 0.05. Why does the formula of (a) not work here?
- *(d)* A shape has a twin, as in butane. Do (b) again for the share of both bent shapes together.
:::

::: exercise exr:pln-hot-enough {level=3 kind=computation}
An error of 4 kJ/mol is a factor of 5.0 at 25 °C.

- *(a)* At which temperature is it only a factor of two?
- *(b)* What is the factor at 77 K, the temperature of boiling nitrogen?
- *(c)* A friend concludes: "So calculations are better for hot reactions." Find what is right in this and what is wrong. Remember that $\Delta G = \Delta H - T\Delta S$, and that $\Delta S$ is computed, too.
- *(d)* Say $\Delta H$ has an error of 4 kJ/mol and $\Delta S$ one of 8 J/(mol K), and both make $\Delta G$ too high. Which value does the factor come close to when it gets hotter and hotter?
:::

::: exercise exr:pln-what-cancels-in-water {level=3 kind=estimation}
**Guess the error first.** Hartree-Fock with 201 functions gives −76.0670 $E_\mathrm{h}$ for water and −75.8188 $E_\mathrm{h}$ for the three free atoms. How large, in percent, is its error for the energy that holds the atoms together? Write down your guess: 1, 10 or 30 percent.

- *(a)* The measured energy of the three atoms is −76.1093 $E_\mathrm{h}$, and 927 kJ/mol are measured for taking the molecule apart. What is the true energy of the molecule, if you leave the motion of the nuclei out? (That is a mistake of about 50 kJ/mol. Keep it in mind.)
- *(b)* Compute the error of the method for the atoms, for the molecule and for the difference, in kJ/mol.
- *(c)* How much of the error of the molecule has cancelled? Was your guess good?
- *(d)* Why does it not cancel as well as between two shapes of ethanol? What does the molecule have that the atoms do not have?
:::

::: exercise exr:pln-a-page-of-your-own {level=3 kind=context}
Take a question of your own about a substance in your kitchen. No calculation is asked for.

- *(a)* Write the seven parts.
- *(b)* Ask yourself the ten questions of @lab:pln-write-the-plan one day later.
- *(c)* Many questions about a kitchen end at part 3, because no model of a few molecules can answer them. If yours is one of these, say what is missing, and then change the question until it can be answered.
:::
