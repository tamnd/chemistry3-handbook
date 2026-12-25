---
title: The curve that is known
---

For two electrons there is no exact formula. But there is a curve that nobody doubts. It is computed with the distance of the two electrons in the function, to more than ten digits [@pachucki2010]. We need four of them.

## Five functions and one curve {#sec:pic-five-curves}

::: figure fig:pic-five-curves {fig=q1-11-five-curves width=1}
Five functions and the known curve. Thin lines: unchanged atoms. Thick lines: the best size. All five lie above the known curve, as Chapter 7 demands.
:::

Read @fig:pic-five-curves from the bottom of the valley. The mixture is best: 75.7 pm and 4.03 eV, where 74.1 pm and 4.75 eV are right. Then read it at 6 bohr. Three of the curves are where they should be, and the two of the first picture are not.

The way to this curve has a history that is worth a minute. In 1933 Hubert James and Albert Coolidge put the distance between the two electrons into the function itself, with thirteen terms [@jamescoolidge1933]. Electronic computers did not exist yet. The known curve of today goes the same way with many more terms.

## What is still missing {#sec:pic-what-is-missing}

Our best mixture has round atoms and two arrangements. It misses 0.72 eV. We gave the two electrons more and more functions and wrote down what each kind brings (@fig:pic-missing).

::: figure fig:pic-missing {fig=q1-11-what-is-still-missing width=1}
Where the rest of the depth comes from, at 1.4 bohr. The first step gives the atoms a better shape. Each later step allows the two electrons one more way to avoid each other. The order of the steps is ours, and with another order the steps have other sizes.
:::

| What the function may do | Depth, eV | Step, eV |
| ------------------------------------------ | --: | --: |
| two arrangements, round atoms | 4.03 | |
| the same with atoms of the best shape | 4.14 | 0.11 |
| one electron near the line of the protons, the other one farther out | 4.39 | 0.25 |
| one on this side of the line, the other one on that side | 4.71 | 0.32 |
| the known curve | 4.75 | 0.04 |

Chapter 8 found the same two ways in helium, in and out and left and right. The molecule has a third one, and it is the one of this chapter: one electron at each *end*. A single product of the best shape has 3.63 eV. The second arrangement brings 0.50 eV. So of the 1.1 eV that a single product misses, the two books quarrel about less than half.

A method that catches a large part of this rest for any molecule is a subject of its own. Chapter 14 begins it, and Volume Q3 goes on.

## The triplet {#sec:pic-triplet}

We still have a minus sign. If the two spins are equal, the places take the minus: $\mathrm{A}(1)\mathrm{B}(2) - \mathrm{B}(1)\mathrm{A}(2)$. The energy is $E_-$ of @eq:pic-heitler-london.

::: remark rem:pic-triplet (Equal spins repel)
Two hydrogen atoms whose spins form a triplet repel each other at every distance at which atoms bond.
:::

::: example ex:pic-triplet (Three distances)
*The question.* How strong is this push?

*The calculation* is for 2 bohr. $Q = -1.0191$, $X = -0.4640$ and $S^2 = 0.3439$. So $E_- = (-1.0191 + 0.4640)/(1 - 0.3439) = -0.846$. Two atoms have −1, and the pair lies 0.154 hartree or 4.19 eV above them.

| $R$, bohr | Singlet, $E_\mathrm{h}$ | Triplet, $E_\mathrm{h}$ | Triplet above two atoms, eV |
| --: | --: | --: | --: |
| 1.4 | −1.1055 | −0.6289 | 10.1 |
| 2 | −1.1036 | −0.8460 | 4.19 |
| 3 | −1.0417 | −0.9626 | 1.02 |

*Does it make sense?* The minus sign empties the diagonal of the plane. The two electrons cannot share the middle, and the sharing was the bond. It is not the magnets of the spins that push. They are far too weak.
:::

::: figure fig:pic-triplet {fig=q1-11-triplet-only-rises width=1}
Singlet and triplet from the known functions: a valley and a hill. Two atoms that meet with equal spins come apart again.
:::

When two hydrogen atoms meet by chance, how often do they see the valley? There are four spin states, one singlet and three of the triplet. So it is one meeting in four. In the other three they meet the hill of @fig:pic-triplet.

## What a bond is now {#sec:pic-what-a-bond-is}

This gives an old rule a reason. *Why does $\ce{H2}$ not take a third and a fourth atom?*

Bring two molecules together. An electron in the first one is already the singlet partner of its neighbour. It cannot be the singlet partner of an electron in the other molecule as well. For such a pair of strangers the spins are arranged by chance: one quarter singlet and three quarters triplet. With the numbers of the table, two hydrogen atoms of different molecules at 2 bohr feel
$$ \tfrac14(\qty{-2.82}{}) + \tfrac34(+\qty{4.19}{}) = +\qty{2.4}{}\ \text{eV} . $$
They push. A hydrogen atom has one hand, and it is taken (@fig:pic-hand). This is a rough count. Volume Q7 does it with care, and it finds a weak pull at long distance as well.

::: figure fig:pic-hand {fig=q1-11-hand-of-hydrogen width=1}
Two hydrogen molecules do not become one $\ce{H4}$. Each electron is paired with its neighbour in the molecule. Between strangers the push of the triplet has three quarters, and it wins.
:::

So what is a bond, after two chapters?

- *Sharing* makes it: a lower price for an electron that has two atoms (Chapter 10).
- *A singlet* allows it: two electrons in one region need opposite spins.
- *Avoiding* improves it: the two electrons keep out of each other's way, and in our count that brings the depth from 3.63 to 4.75 eV.

None of the three belongs to only one of the two books.

::: figure fig:pic-check-depths {fig=q1-11-check-depths width=0.95}
For question 1 of the check. Four curves of $\ce{H2}$ without names.
:::

::: check chk:the-curve-that-is-known
1. The curves in @fig:pic-check-depths are: one orbital with unchanged atoms, one electron at each atom with unchanged atoms, the mixture with the best size, and the known curve. Give each its name. Use the depth *and* the right end.
2. A new program finds 4.80 eV for the depth of $\ce{H2}$ with a function and the average energy. What do you say?
3. Compute $E_-$ at 3 bohr from $Q = -1.0069$, $X = -0.1613$ and $S^2 = 0.1215$.
4. Two atoms of helium have two electrons each. Why does no pair of hands reach out there? Use the word singlet.
:::

You have the functions, the one mixing and the curve. Two sections are left: three sentences to test, and a lab in which you are the judge.
