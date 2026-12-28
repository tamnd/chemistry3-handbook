---
title: Problems
---

Use 1 D for 20.82 $e$ pm, so one elementary charge over 100 pm makes 4.803 D. If a problem does not say it, a charge is in units of $e$, and our own numbers are from B3LYP at the minimum of B3LYP/6-31G*. Problems 2, 4, 7 and 10 have invented numbers, and say so.

::: exercise exr:chg-share-by-halves {level=1 kind=computation}
Two atoms bring one electron each. The two electrons are in the orbital $0.50\,\phi_1 + 0.70\,\phi_2$, and the overlap is $S = 0.40$.

*(a)* How large is the norm?

*(b)* How many electrons does each atom get by halves? Which charges are these?

*(c)* Now share the overlap in the ratio of what each atom has already. What changes?

*(d)* Somebody says: "The second charge is larger, so it is the real one." What do you answer?
:::

::: exercise exr:chg-two-sets-one-arrow {level=1 kind=computation}
Formaldehyde is a gas that is poisonous and can cause cancer [@nciformaldehyde2024]. We need it on paper only. All its atoms lie in a plane. Along the middle line carbon is at 0, oxygen at 120.6 pm and both hydrogen atoms at −59 pm. Two *invented* rules give these charges:

| Rule | C | O | each H |
| --- | ---: | ---: | ---: |
| first | +0.10 | −0.30 | +0.10 |
| second | +0.50 | −0.50 | 0 |

*(a)* Check the sum of each row. Compute both dipole moments.

*(b)* The measured value is 2.33 D [@cccbdbdipoles2022]. Which of the two rules comes nearer?

*(c)* Hold the hydrogen atoms at zero, and find the charge of oxygen that makes the same dipole moment as the first rule.

*(d)* So one dipole moment can belong to many sets of charges. Why was water different (@ex:chg-water-from-three)?
:::

::: exercise exr:chg-methods-paragraph {level=1 kind=context}
**Read the methods paragraph.** We invented this one: "The geometry of methanol was optimized with B3LYP/6-31G*. Charges were computed with the aug-cc-pVTZ basis set. The oxygen atom has a charge of −0.52, in good agreement with experiment. The dipole moment is 1.71 D. The HOMO is a lone pair on oxygen, which shows that the molecule reacts there."

*(a)* What is missing beside the charge?

*(b)* One of the numbers can agree with an experiment. Which one, and what should the authors have printed next to it?

*(c)* The set aug-cc-pVTZ is good for one of the two numbers, and dangerous for the other, if the rule is the one of halves. Say why.

*(d)* Write the last sentence again, so that it stays true.
:::

::: exercise exr:chg-three-lines {level=1 kind=data}
Three *invented* rules X, Y and Z were tried on one oxygen atom with four sets that grow from left to right:

| Rule | set 1 | set 2 | set 3 | set 4 |
| --- | ---: | ---: | ---: | ---: |
| X | −0.31 | −0.33 | −0.34 | −0.34 |
| Y | −0.55 | −0.68 | −0.71 | −0.72 |
| Z | −0.36 | −0.74 | −0.49 | −0.11 |

*(a)* Which rule counts functions and shares by halves? What tells you?

*(b)* X and Y both stand still at the end. Does one of them have to be wrong?

*(c)* Your friend has −0.71 by rule Y with set 3 for one molecule, and −0.34 by rule X with set 4 for another. She says that the first oxygen atom is twice as negative. What can she say?

*(d)* Set 4 is the largest, and it has the lowest energy. Which of the three numbers in its column would you print in a table, and with which words?
:::

::: exercise exr:chg-guess-the-dipole {level=1 kind=estimation}
**Guess the error first.** The measured dipole moment of water is 1.86 D. How far from it is the one of our cloud in STO-3G, and how far the one in 6-31G*? Write down two guesses in D, with their signs. Then look at @ex:chg-measured-dipoles.

*(a)* Were your guesses too large or too small?

*(b)* Turn an error of 0.20 D into $e$ pm. How many electrons would have to move from the hydrogen atoms to oxygen, over 59.7 pm along the middle line, to make it?

*(c)* Water has 10 electrons. Which part of them is this?

*(d)* By how much do the five charges of @fig:chg-opening differ? Compare this with (b).
:::

::: exercise exr:chg-sum-is-the-charge {level=2 kind=derivation}
A molecule has the nuclei $Z_\mathrm A$ and $N$ electrons.

*(a)* Integrate the density $\rho = \sum_{\mu\nu}P_{\mu\nu}\phi_\mu\phi_\nu$ over all space. Write the result with the matrices $\mathsf P$ and $\mathsf S$.

*(b)* Show that the charges of @eq:chg-mulliken add up to the charge of the molecule.

*(c)* Is this true for any shares of the overlap, or only for halves?

*(d)* Does a correct sum show that the single charges are good?
:::

::: exercise exr:chg-two-scales {level=2 kind=data views=true}
@fig:chg-problem-scales has two molecules from a talk. Both are *invented*, and each has two atoms. The speaker said: "The left one has a far stronger negative side."

*(a)* Read the two scales. How low is the lowest potential at the edge of each molecule, by the colours?

*(b)* Is the speaker right?

*(c)* What would you ask before you compare them at all? Name two things that the picture does not tell.

*(d)* *Glass, balls, cloud.* Say in one sentence each what the difference means for a liquid of these molecules, for a single neighbour, and for the cloud.
:::

::: figure fig:chg-problem-scales {fig=q2-11-problem-red-place width=1}
Two invented molecules from a talk, each with a scale of its own, in kJ/mol for a charge of $+1\,e$. The white balls are the atoms.
:::

::: exercise exr:chg-ion-needs-a-zero {level=2 kind=derivation}
A molecule has the total charge $Q$ and the dipole moment $\boldsymbol\mu$. You move the zero point of the places by $\mathbf d$.

*(a)* Put the new places into @eq:chg-dipole. Show that the new dipole moment is $\boldsymbol\mu - Q\,\mathbf d$.

*(b)* What follows for a neutral molecule?

*(c)* The zero point of an ion with $Q = +1\,e$ moves by 100 pm. By how much does the dipole moment change?

*(d)* Two programs print 1.2 D and 3.6 D for the same ion with the same cloud. What do you ask?
:::

::: exercise exr:chg-propane {level=2 kind=data}
Six rules cut the cloud of propane, C₃H₈. The numbers were computed by others [@vegamartin2026].

| Atom | Löwdin | weighted Löwdin | Mulliken | MD | DPOD | field |
| ------------ | ---: | ---: | ---: | ---: | ---: | ---: |
| C in the middle | −0.90 | −0.34 | −0.31 | 0.09 | 0.00 | 0.20 |
| each outer C | −0.76 | −0.55 | −0.89 | 0.11 | 0.10 | −0.40 |
| each H of CH₂ | 0.32 | 0.18 | 0.25 | −0.03 | −0.02 | 0.00 |
| one H of each CH₃ | 0.29 | 0.18 | 0.27 | −0.03 | −0.01 | 0.09 |
| each other H of CH₃ | 0.30 | 0.18 | 0.26 | −0.05 | −0.03 | 0.10 |

MD and DPOD are two rules that are built with dipole moments. The paper explains them.

*(a)* Which atom gets the most different answers?

*(b)* Which rules say that the middle carbon atom is positive? Would you say so to a colleague?

*(c)* The measured dipole moment is 0.084 D [@cccbdbdipoles2022]. Why is it so small, whatever the charges are?

*(d)* Add up the charges of the CH₂ group and of one CH₃ group for each rule. Are the rules nearer to each other now? Why?
:::

::: exercise exr:chg-story-with-charges {level=2 kind=context}
We invented this paragraph: "The carbon atom of formaldehyde has the charge +0.25 and the one of acetone +0.43. Formaldehyde takes up water far more readily. We computed the first charge with a small set and the second with a large one, both by halves. The more positive carbon atom of acetone is surrounded by two methyl groups, which explains the result."

*(a)* Going by the charges only, you would predict something else. What?

*(b)* Find three faults in the reasoning.

*(c)* Which number would you compute to test how readily a molecule takes up water? (O2, Chapter 2 measures it.)

*(d)* Write two sentences about formaldehyde and acetone that stay true.
:::

::: exercise exr:chg-judge-of-a-set {level=2 kind=data}
Four runs for water with B3LYP, computed by others [@cccbdbcharges2022]. The charge is by halves.

| Set | dipole moment in D | charge of oxygen |
| ------------ | ---: | ---: |
| cc-pVTZ | 1.919 | −0.436 |
| aug-cc-pVTZ | 1.847 | −0.355 |
| aug-cc-pVQZ | 1.846 | −0.588 |
| Sadlej pVTZ | 1.862 | +0.623 |

*(a)* The measured dipole moment is 1.857 D. Put the four sets in order, with the best first.

*(b)* Put the *charges* on the nuclei. Oxygen stands 59 pm from the middle of the two hydrogen atoms. Which dipole moment does each row make, and to which side does it point?

*(c)* A colleague takes aug-cc-pVQZ for her force field, because its charge makes the best dipole moment in (b). What do you say?

*(d)* Which charge would oxygen need to make 1.857 D? Which rule of this chapter would you try first, to get near it?
:::

::: exercise exr:chg-turn-and-keep {level=3 kind=derivation}
Two filled orbitals $\varphi_1$ and $\varphi_2$ have the length 1 and stand at right angles. Turn them by @eq:chg-turn.

*(a)* Show that $\varphi_1'^2 + \varphi_2'^2 = \varphi_1^2 + \varphi_2^2$ at each place.

*(b)* Show that the new two also have the length 1 and stand at right angles.

*(c)* The levels are $\varepsilon_1$ and $\varepsilon_2$, and there is no coupling between $\varphi_1$ and $\varphi_2$. Find the mean energy of $\varphi_1'$ and the coupling between $\varphi_1'$ and $\varphi_2'$.

*(d)* Put in −12.6 and −14.8 eV and 45°. How do you get the two old levels back from your result?

*(e)* Why does the proof break down if one of the two orbitals is empty?
:::

::: exercise exr:chg-blind-fit {level=3 kind=derivation}
Methane has carbon in the middle and four hydrogen atoms at 109 pm. Put $+1\,e$ on carbon and $-\tfrac14\,e$ on each hydrogen atom.

*(a)* How large is the dipole moment?

*(b)* Work out the potential at a distance of 300 pm from carbon, in the direction of one of the hydrogen atoms. The other three are then 351.7 pm away. Two charges of one $e$ have $1389.4/r$ kJ/mol, with $r$ in units of 100 pm.

*(c)* The same between the hydrogen atoms: at a place 300 pm away, two of them are at 253.2 pm and two at 373.8 pm.

*(d)* What would $+1\,e$ by itself give at this distance? Compare.

*(e)* A fit cannot see a potential below 1 kJ/mol. How uncertain is the charge of carbon then?
:::

::: exercise exr:chg-a-rule-of-your-own {level=3 kind=context}
Invent a rule that gives a charge to each atom.

*(a)* Write it in at most three sentences, so that another person gets the same numbers.

*(b)* Which question does it answer?

*(c)* Test it on paper: does the sum give the charge of the molecule? Do two atoms that are alike by symmetry get the same charge? What happens to hydrogen if all functions sit on the neighbour?

*(d)* Does your rule have a limit when the set grows? How do you know?

*(e)* Give your three sentences to somebody else, and let her apply them to @ex:chg-two-functions. Did you both get the same number?
:::
