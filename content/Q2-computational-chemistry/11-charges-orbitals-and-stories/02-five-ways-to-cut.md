---
title: Five ways to cut
---

Two people share a flat, and one bill comes for the light. Who pays how much? They can split it in halves. They can count the lamps in each room. Or somebody sits outside and watches the windows. All three ways add up to the bill. A cloud of electrons can be shared in the same three ways: by the functions that built it, by the room, or by what an outsider feels.

::: figure fig:chg-five-cuts {fig=q2-11-one-cloud-five-cuts width=1}
One cloud and five cuts, drawn for methanol. The first three rules count functions, the fourth cuts the room, and the fifth looks from outside. The numbers are the charges of the oxygen atom, B3LYP/def2-TZVP.
:::

@fig:chg-five-cuts shows the five rules of this chapter. In each of them the electrons of the atom are counted and taken from the charge of its nucleus. What is left is an **atomic charge**. The rules differ only in how they count.

## Halves of the overlap {#sec:chg-halves}

The program builds its cloud from functions, and each function sits at an atom. Robert Mulliken wrote down in 1955 how to count with them [@mulliken1955]. The density is a sum over pairs of functions, $\sum P_{\mu\nu}\phi_\mu\phi_\nu$. Integrate it, and you get the number of electrons, $\sum P_{\mu\nu}S_{\mu\nu}$. If both functions of a pair sit at one atom, the electrons of this pair belong to the atom. If they sit at two atoms, each atom gets half.

::: figure fig:chg-halves {fig=q2-11-share-by-halves width=1}
Two functions on two atoms. Each square belongs to one atom. The product in the middle belongs to both, and the first rule cuts it into halves.
:::

Sum up what one atom gets, as in @fig:chg-halves, and you have the oldest rule that is still in use.

::: definition def:chg-mulliken (Charge by halves) {concept=atomic-charge lean="none: a sum of products of matrix elements"}
The *Mulliken charge* of atom A is the charge of its nucleus minus the electrons that this sharing gives to its functions:
$$ q_\mathrm A = Z_\mathrm A - \sum_{\mu\,\text{at A}}(\mathsf{PS})_{\mu\mu}. $$ {#eq:chg-mulliken}
:::

::: example ex:chg-two-functions (A bond of two functions)
*A bond has two electrons in the orbital $0.40\,\phi_1 + 0.75\,\phi_2$. The overlap is $S = 0.50$. How many electrons does each atom get?*

*The norm.* $0.40^2 + 0.75^2 + 2\cdot0.40\cdot0.75\cdot0.50 = 0.1600 + 0.5625 + 0.3000 = 1.0225$. The orbital has a norm that is a little too large. We divide by it at the end.

*The three parts,* each for two electrons: 0.320 on atom 1, 1.125 on atom 2, and 0.600 in the overlap.

*Halves.* Atom 1 gets $(0.320 + 0.300)/1.0225 = 0.61$, and atom 2 gets $(1.125 + 0.300)/1.0225 = 1.39$. The sum is 2.00.

*The charges.* If each atom brought one electron, the charges are +0.39 and −0.39.
:::

Why halves? Look at the coefficients. Atom 2 has nearly twice as much of the orbital as atom 1, and it still gets only half of the overlap. Nothing in nature says that this is right or wrong. It is a rule.

The rule has a weak place, and @fig:chg-wide shows it. It asks where the *centre* of a function is, and not where the function is large. A set with wide functions has some on carbon that reach far over the oxygen atom. If the program uses one of them to describe the cloud *at oxygen*, the electrons are booked on carbon.

::: figure fig:chg-wide {fig=q2-11-wide-function-reaches-over width=1}
A wide function whose centre is the carbon atom, and the density of the free oxygen atom at its own place. Where the two lie over each other, the first rule books the electrons on carbon.
:::

Drive this to the end. Take water, and put *all* functions on the oxygen atom, a large number of them. With enough functions you can describe any cloud from one centre. The energy is fine, the density is fine, the dipole moment is fine. And the rule gives each hydrogen atom the charge +1, for there is no function on it that could hold an electron.

## Make them square first {#sec:chg-square-first}

The overlap makes the trouble, so one can get rid of it before counting. Q1 did this to solve the equation of the orbitals (@sec:gue-make-square). There is one way that treats all functions alike and changes them as little as possible. Per-Olov Löwdin described it in 1950 [@lowdin1950], and the charges that are counted afterwards have his name.

For the two functions of @ex:chg-two-functions the new coefficients are 0.580 and 0.828. Their squares, times two and divided by the norm, are 0.66 and 1.34 electrons. The charges are +0.34 and −0.34. *The same two electrons, the same cloud, and 0.05 electrons have changed their owner,* because we counted in another way.

Is this better? No charge can come out of an overlap any more, and that removes some of the oddest results. But the new functions are mixtures. A bit of carbon is now in the functions "of oxygen", and wide functions are mixed more than others.

## A small set of atoms {#sec:chg-intrinsic}

Both rules suffer from the many functions of a good set. So why not count with few? A free oxygen atom has five orbitals with electrons in them: 1s, 2s and three 2p. Gerald Knizia showed in 2013 how to take these few functions and to bend them until they describe the filled orbitals of the molecule *exactly* [@knizia2013]. The large set does the work, and the count runs over a handful of functions of the atoms. He called them intrinsic atomic orbitals. We print the charges under the name "intrinsic".

The rule needs an answer to one question that the others do not have: what does the free atom look like? This choice is hidden in a table inside the program.

## Cut the room {#sec:chg-hirshfeld}

Forget the functions now, and look at the cloud. At some place near the bond the density is 0.30 electrons per unit of volume. Whom does it belong to? Fred Hirshfeld asked in 1977 what the *free* atoms would have there [@hirshfeld1977]. If the free carbon atom would have 0.05 at this place and the free oxygen atom 0.15, then oxygen gets three quarters of what is there in the molecule, and carbon one quarter. It is the way in which a firm pays its owners: by the shares that they brought in. Later papers call rules of this kind the rules of the stockholders [@manz2020].

::: figure fig:chg-weights {fig=q2-11-cut-by-free-atoms width=1}
The part of the density that each atom gets, along the line through carbon and oxygen of methanol. The free atoms are round and come from Hartree-Fock/def2-TZVP.
:::

@fig:chg-weights shows that the border is soft. Near a nucleus everything belongs to it. In the middle both have a part. The rule does not care which functions made the cloud. This is a good thing when you change the set. But it starts from free, neutral atoms, so its charges come out small. Another study counted about 2000 molecules with 26 rules. This rule gave the smallest charges of all, and the largest came from a rule that cuts through the low places of the density. Between the two lay a factor of nearly five [@manz2020].

## Ask from outside {#sec:chg-field}

The last rule does not look at the electrons at all. Suppose you want to know what a neighbour feels. A neighbour is outside, and there the molecule makes an electric potential. So take some hundred points around the molecule, compute the true potential of nuclei and cloud at each of them, and then look for point charges on the atoms that make nearly the same potential (@fig:chg-fit). U. Chandra Singh and Peter Kollman published such a rule in 1984 [@singhkollman1984].

::: figure fig:chg-fit {fig=q2-11-fit-from-outside width=1}
The points around methanol at which the potential is matched. They lie on four walls, from 1.4 to 2.0 times the size of the atoms. The points in front are left out in the drawing.
:::

This rule answers a clear question, and one can say how good the answer is: how far is the potential of the charges from the true one? But it has a blind spot. An atom deep inside the molecule is far from every point, and its neighbours lie in between (@fig:chg-buried). You can add charge to it and take the same amount from the atoms around it, and outside nearly nothing changes. The fit still gives a number for it, with four digits. @@buriedtext@@

::: figure fig:chg-buried {fig=q2-11-buried-atom-is-blind width=1}
Propane, computed with B3LYP/def2-TZVP. The bars show by how much the misfit of the potential grows when the charge of one atom is moved by 0.1 $e$ and all others may follow. A short bar means that the fit hardly sees the atom.
:::

For water you need no program for such a fit. Three atoms, two of them alike, and the sum is zero: one number is free, and the dipole moment fixes it.

::: example ex:chg-water-from-three (Water from its dipole moment)
*Which charges on the three atoms of water make its dipole moment? The OH bonds are 95.78 pm long, and the angle is 104.48°.*

*The distance.* The middle line between the bonds cuts the angle into halves. Along it, the hydrogen atoms lie $95.78\cdot\cos 52.24° = 58.65$ pm from the oxygen atom.

*The rule of P1.* One elementary charge over 100 pm makes 4.803 D (@def:sha-dipole). With the charge $q$ on each hydrogen atom the dipole moment is $2q\cdot0.5865\cdot4.803 = 5.634\,q$ in D.

*A molecule in the gas* has 1.855 D [@cccbdb2022]. So $q = 0.329$, and oxygen has −0.66.

*A model for the liquid* has 2.35 D (@fig:spr-water). So $q = 0.417$, and oxygen has −0.83.

*Check.* The model TIP3P has −0.834 on oxygen [@lammpstip3p2026]. You have found its charge again, with a cosine and one division.
:::

But be careful. This number is the answer to the question "which three *points* make this dipole moment?". Water is not made of three points. The cloud around the oxygen atom leans to the side of the lone pairs, and this makes a part of the dipole moment with no charge on any atom at all.

## Which rule for what? {#sec:chg-which-rule}

@fig:chg-rules puts the five rules side by side. None of them is wrong. Each is an exact answer to a question that you may or may not have asked.

::: figure fig:chg-rules {fig=q2-11-five-rules-table width=1}
Five rules, the question that each of them answers, and its weak place.
:::

So the least that a charge needs is its name.

::: law law:chg-name-the-rule (A charge has three names) {evidence=lab:chg-dipole-by-three lean="none: a rule for writing, not a statement of mathematics"}
A charge of an atom is stated with the rule, the method and the set. Two charges may be compared only if all three are the same.
:::

::: check chk:chg-which-rule
@fig:chg-check-rule has four people who need a charge. Which rule would you give to each of them, and why?
:::

::: figure fig:chg-check-rule {fig=q2-11-check-which-rule width=1}
Four people and what they want to do with a charge.
:::
