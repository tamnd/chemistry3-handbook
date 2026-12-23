---
title: Two orbitals
---

Two hydrogen atoms that meet make a molecule. Two helium atoms do not, and so helium is a gas of single atoms. The two cases differ by one electron for each atom. Why should that decide it? The answer is in a matrix with four numbers, and you have solved this matrix twice already.

## Two levels and a coupling {#sec:eig-levels}

An *orbital* is a state of one electron, and it has an energy. Chemists draw it as a short line, and the higher the line, the higher the energy. Take two atoms that are far apart. Each has an orbital, with the energies $E_1$ and $E_2$. Now let them come close. The electron of the first atom feels the second nucleus as well, and its orbital couples with the orbital next door. This is the string between the two pendulums once more. Volume Q1 shows how strong the coupling is. It also shows that the energies of the molecule are the eigenvalues of this table:
$$ \begin{pmatrix} E_1 & \beta \\ \beta & E_2 \end{pmatrix}. $$ {#eq:eig-level-matrix}
We take that from there, and here we do the calculation.

On the diagonal stands each level by itself. Beside it stands the coupling $\beta$, which is an energy too. (The letter is the usual one in chemistry, and it has nothing to do with the sugar.) It is negative if the two orbitals have the same sign where they meet. An arrow $(c_1, c_2)$ is a mixture: so much of the first orbital and so much of the second.

::: derivation der:eig-levels (Where the two levels go)
*Step 1. The determinant.* By @eq:eig-determinant
<!-- chb:allow U003 the coupling is an energy here, and x and d are energies too, not lengths -->
$$ (E_1 - E)(E_2 - E) - \beta^2 = 0. $$

<!-- chb:allow U003 the coupling is an energy here, and x and d are energies too, not lengths -->
*Step 2. Measure from the middle.* Let $\bar{E}$ be the mean of the two levels and $d$ half of the gap, so $E_1 = \bar{E} - d$ and $E_2 = \bar{E} + d$. Write $x = E - \bar{E}$ for the distance of the new level from the middle. Then
<!-- chb:allow U003 the coupling is an energy here, and x and d are energies too, not lengths -->
$$ (-d - x)(d - x) - \beta^2 = x^2 - d^2 - \beta^2 = 0. $$

<!-- chb:allow U003 the coupling is an energy here, and x and d are energies too, not lengths -->
*Step 3. Take the root.* So $x = \pm\sqrt{d^2 + \beta^2}$, and
<!-- chb:allow U003 the coupling is an energy here, and x and d are energies too, not lengths -->
$$ E = \frac{E_1 + E_2}{2} \pm \sqrt{\left(\frac{E_1 - E_2}{2}\right)^2 + \beta^2}. $$ {#eq:eig-levels}
:::

You know a root of a sum of two squares from the triangle with a right angle. In @fig:eig-level-triangle half of the old gap and the coupling are the two short sides. The long side is half of the new gap. Two things can be read from this picture without a number. The long side is longer than each of the others, so *a coupling pushes two levels apart*. It never brings them closer. And both go the same way from the middle, one up and one down, so the mean stays. (The matrix knew that: the sum of the diagonal is the sum of the eigenvalues.)

::: lean der:eig-levels
**A computer checked this.** Lean checked that the two energies in @eq:eig-levels solve the equation of the determinant, and that no third one does. For every coupling that is not zero it also checked that the lower new level lies below both old ones, and the higher new level above both. That two orbitals give the table in @eq:eig-level-matrix went in as it is. This part is physics, and Volume Q1 gives the reason.
:::

::: figure fig:eig-level-triangle {fig=f1-09-level-triangle width=0.9}
Pythagoras for two levels. Half of the old gap and the coupling are the short sides, and half of the new gap is the long one. The levels on the right have the same middle as those on the left.
:::

::: pitfall pit:eig-mixing (Mixing is not levelling)
Hot and cold water, poured together, become warm. So you may expect that two levels that mix move towards each other. It is the other way round. The lower one goes down, and the higher one goes up. The word *mixture* is meant for the orbitals, and the energies are pushed apart.
:::

## Equal partners {#sec:eig-equal}

Two hydrogen atoms have equal orbitals, so $E_1 = E_2 = E_0$ and the gap is zero. Then the new levels are $E_0 + \beta$ and $E_0 - \beta$. The matrix has the shape of @ex:eig-two again, and the mixtures are (1, 1) and (1, −1). Because $\beta$ is negative, the *sum* is the lower one. We leave out here that the two orbitals overlap. Volume Q1 puts this in.

Now fill in the electrons. Each level has room for two. In @fig:eig-two-levels the two electrons of hydrogen both go into the lower level, and the pair gains $2|\beta|$. Helium brings four. Two of them go down by $|\beta|$, and the other two must go up by $|\beta|$. The sum is what it was before, nothing is gained, and nothing holds the atoms together. So the difference is not that helium couples less. It has to pay back on the upper level what it wins on the lower one.

::: figure fig:eig-two-levels {fig=f1-09-two-levels width=1}
The same split with two electrons and with four. The two lines outside are the orbitals of the single atoms, and the lines in the middle are the levels of the pair.
:::

How do the two mixtures look? For the sum, the waves of both orbitals have the same sign between the atoms and add up. The electron is often found there, near both nuclei. In the difference they cancel, and there is a plane between the atoms where the electron never is. @fig:eig-orbitals-drawn shows both for ethene, where two orbitals stand side by side.

::: figure fig:eig-orbitals-drawn {fig=f1-09-orbitals-drawn width=1}
The two mixtures in ethene, as signs above and below the two carbon atoms. A teal ball is a plus and a white one a minus. The balls are signs and not the real shape of the orbital.
:::

Side by side or against each other, the sum or the difference: @fig:eig-twins puts the pendulums and the orbitals next to one matrix. It cannot tell them apart. What you learn about one of them you know about the other, as long as you say what the eigenvalue means.

::: figure fig:eig-twins {fig=f1-09-twins width=1}
One matrix for two things. For the pendulums the eigenvalue is the square of a frequency, and for the orbitals it is an energy.
:::

## Unequal partners {#sec:eig-unequal}

Between carbon and oxygen the matter is different. Oxygen holds its electrons more firmly, so its orbital is the lower one. Who gets what in such a pair?

::: example ex:eig-unequal (A gap of three couplings)
Count energies in units of the coupling and start at the lower level. Then the rows are (0, −1) and (−1, 3).

*The levels.* The middle is 1.5 and half of the gap is 1.5. The root is $\sqrt{1.5^2 + 1^2} = 1.803$, so the new levels are −0.303 and 3.303. Check: the sum is 3, as on the diagonal, and the product is −1.00, as the determinant 0 − 1.

*The lower mixture.* The first row says $-c_2 = -0.303\,c_1$. So the arrow is (1, 0.303).

*The shares.* The chance to find the electron at an atom goes with the *square* of its number (Volume Q1). The squares are 1 and 0.0917, and their sum is 1.0917. So the shares are 0.916 for the lower orbital and 0.084 for the higher one.

*The upper mixture* is (−0.303, 1), and it has the same shares with the places exchanged.
:::

The lower level has gone down by only 0.303, and with equal partners it was a full 1. And the lower mixture is mostly made of the lower orbital. @fig:eig-mixture-shares has the shares for four gaps. The farther two levels are apart, the less they have to do with each other. A chemist who looks at a big molecule uses this all the time and draws lines only between levels of nearly the same height.

::: figure fig:eig-mixture-shares {fig=f1-09-mixture-shares width=1}
The shares of both orbitals in the lower mixture, for four gaps between the levels. The gap is counted in units of the coupling. For the upper mixture the colours change places.
:::

Read this for carbon and oxygen. The two electrons of the bond sit in the lower mixture, and most of it belongs to the oxygen. So the oxygen has the minus and the carbon the plus. That is the small dipole that we needed in @sec:eig-infrared. The upper mixture is empty, and it belongs mostly to the carbon. When a partner comes that brings electrons of its own, it finds the free place there. Much of the chemistry of Volume O1 begins at this carbon.

@fig:eig-unequal-levels lets the gap change. The two levels come towards each other, and where you expect them to meet they turn away. On the way they change their character: what was the first orbital on the left is the second one on the right.

::: figure fig:eig-unequal-levels {fig=f1-09-unequal-levels width=1 interactive=two-levels}
Two levels against the gap between them. The dashed lines are the levels without a coupling, and they cross. With a coupling they do not cross. Near the middle the two mixtures are half and half, and far outside each level belongs to one partner.
:::

## Two lines that share one motion {#sec:eig-fermi}

One promise is open. Carbon dioxide has no line at 1333 cm⁻¹, and light that is scattered by it shows two, at 1285 and 1388. The table says that the symmetric stretch couples with a double step of the bend [@nistco2vib2026]. A wavenumber is an energy divided by $hc$. So this is a pair of levels, and this time we know the *result*: the two lines in the middle of @fig:eig-fermi-pair. Can we go back to the table?

::: example ex:eig-fermi (From the lines back to the coupling)
The measured levels are 1285.40 and 1388.15 cm⁻¹, and for the stretch by itself the source gives 1333 cm⁻¹.

*The other level.* The sum stays. So the double step of the bend by itself is at 1285.40 + 1388.15 − 1333 = 1341 cm⁻¹, rounded. Twice the wavenumber of the bend, 667 cm⁻¹, is 1334 cm⁻¹. That is near enough to believe the story.

*The coupling.* Half of the new gap is 51.375 cm⁻¹, and half of the old one is 3.775 cm⁻¹. In the triangle of @fig:eig-level-triangle we look for the second short side:
<!-- chb:allow U003 the coupling is an energy here, and x and d are energies too, not lengths -->
$$ |\beta| = \sqrt{\qty{51.375}{}^2 - \qty{3.775}{}^2}\ \mathrm{cm^{-1}} = \qty{51.2}{cm^{-1}}. $$

*The shares.* Half a gap of 3.8 against 51.4 means shares of 0.54 and 0.46.

*How sure is this?* The source gives the 1333 with an uncertainty of 3 to 6 cm⁻¹. So the two levels could also be equally high, or change their order. The coupling hardly notices it, because half of the old gap is the short side of the triangle. It stays between 50 and 52 cm⁻¹. The shares lie between about 0.4 and 0.6.
:::

So the coupling is not large, about 4 percent of the levels. But the levels were nearly equal by accident, and then a weak coupling is enough to mix them half and half. Which of the two lines is the stretch? Neither, or both. The question has the same answer as the question which of the two pendulums is the fast one. (Such a pair is called a [Fermi resonance]{.idx}.)

::: figure fig:eig-fermi-pair {fig=f1-09-fermi-pair width=0.9}
The pair of levels in carbon dioxide. Outside are the two motions without a coupling, about 8 cm⁻¹ apart. In the middle are the two measured lines, 102.75 cm⁻¹ apart.
:::

::: check chk:eig-levels
1. The molecule H₂⁺ has one electron, and He₂⁺ has three. How much does each gain, in units of $|\beta|$? Do you expect a bond?
2. Two levels are at 0 and 4, and the coupling is −1.5. Find the new levels, and test them with the sum and the product.
3. Find the shares in the lower mixture of question 2.
4. Somebody measures two levels that are 3.0 apart. What is the largest coupling that they can have? What do you know about the partners in this case?
5. A friend says: "Bonding lowers the energy, so the mean of the two levels goes down." What does the matrix say? Where does the gain come from?
:::

Look back at the matrices of this chapter. The pendulums, the bonds of $\ce{CO2}$ and the orbitals all had the same number in the two places beside the diagonal. What the first does to the second, the second does to the first. The chain of reactions did not have this. Is it worth anything?
