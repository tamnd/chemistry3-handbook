---
title: Problems
---

One star is a first step, two stars need two ideas, and three stars can take an evening. The solutions have a hint for each problem with three stars. Distances are in bohr and energies in hartree, unless the problem says something else.

## First steps

::: exercise exr:pic-name-the-terms {level=1 kind=computation}
Two electrons are in the orbital $\mathrm{A} + 2\mathrm{B}$ of a molecule whose atoms are not equal.

1. Multiply out $[\mathrm{A}(1) + 2\mathrm{B}(1)]\,[\mathrm{A}(2) + 2\mathrm{B}(2)]$. Which terms are ionic, and which weight does each term have?
2. Leave the overlap out. In how many of 25 looks are both electrons at B, both at A, one at each?
3. Which atom carries the minus sign of this bond?
:::

::: exercise exr:pic-the-wrong-end {level=1 kind=data}
Taking an electron from a fluorine atom costs 17.42 eV, and a fluorine atom gives back 3.40 eV when it takes one [@kramida2024; @linstrom2026].

1. What is the price of $\ce{F+}$ and $\ce{F-}$ out of two atoms?
2. A program puts the two electrons of the bond in $\ce{F2}$ into one orbital. How high does its curve end above two free atoms, if everything else in the program is right?
3. The bond of $\ce{F2}$ costs about 1.6 eV. What does the program say about a molecule that is pulled apart?
4. *What does this number not say?* Does part 2 mean that the program gives a wrong length of the bond?
:::

::: exercise exr:pic-fill-the-corners {level=1 kind=computation}
Draw four sheets like those of @fig:pic-check-equal, each with the corners AA, BB, AB and BA. Write the weights of these four functions on the corners.

1. $\psi_+(1)\,\psi_+(2)$
2. $\psi_-(1)\,\psi_-(2)$
3. $\psi_+(1)\,\psi_-(2) - \psi_-(1)\,\psi_+(2)$
4. $\psi_+(1)\,\psi_-(2) + \psi_-(1)\,\psi_+(2)$

Set the largest weight of each sheet to 1. Which of them is the triplet of @sec:pic-triplet? Which one puts both electrons at one atom at any distance?
:::

::: exercise exr:pic-read-three-curves {level=1 kind=data}
Use @fig:pic-curve-of-each. The energy is counted from two free atoms.

1. Read the depth and the length of all three valleys, as well as you can.
2. Two of the curves stay below zero on the right. One crosses the line. Where?
3. A molecule sits in the valley of the curve that crosses. What would this curve foretell for a molecule that is pulled apart by 2 Å, and what is true?
:::

## Two ideas at once

::: exercise exr:pic-make-it-one {level=2 kind=derivation}
1. Show that the area under $[\mathrm{A}(1)\mathrm{B}(2) + \mathrm{B}(1)\mathrm{A}(2)]^2$, over all places of both electrons, is $2 + 2S^2$.
2. What is it for the minus sign? What happens to the triplet function when $R$ goes to zero?
3. Somebody uses $1/\sqrt2$ in place of the right denominator. By how many percent is the area wrong at 1.4 bohr ($S$ = 0.7529) and at 4 bohr ($S$ = 0.1893)?
:::

::: exercise exr:pic-share-at-three-bohr {level=2 kind=computation}
*Before you compute:* the ionic terms have a weight of 0.26 near the bond length. Do you expect more or less at 3 bohr? Write it down.

With unchanged atoms at 3 bohr the two configurations have −0.9828 and −0.5750, $H_{12} = 0.1737$ and $S = 0.3485$.

1. Find the lower energy of the mixture.
2. The number in front of the second configuration is $c = (E - H_{11})/H_{12}$. Compute $c$, $t$ and $\lambda$.
3. The second configuration has a much larger share here than near the bond length. Yet the ionic terms have become smaller. How do these two go together?
4. *What does the number not say?* A friend reads off $\lambda^2$ and says: "Both electrons are at one atom in 2 percent of all looks." What is wrong with it at 1.4 bohr and nearly right at 4 bohr?
:::

::: exercise exr:pic-not-half-ionic {level=2 kind=computation views=true}
In hydrogen fluoride the pair of the bond has moved towards fluorine. Volume P1 found from the dipole that 41 percent of one charge has gone over (@chk:between-the-corners). Put both electrons in one orbital $c_\mathrm{F}\,\mathrm{F} + c_\mathrm{H}\,\mathrm{H}$ and leave the overlap out.

1. Describe the bond in three views: what a measurement finds, where the pair is, and how we write it.
2. Each electron brings the charge $c_\mathrm{F}^2$ to fluorine. An equal pair would bring one half each. Show that $c_\mathrm{F}^2 = 0.705$ and $c_\mathrm{H}^2 = 0.295$.
3. In how many of 100 looks are both electrons at F, both at H, one at each?
4. Now build another function, one electron at each atom and in addition the term with both at F, and none with both at H. How often must both be at F, so that the charge is the same? Compare with part 3. Can the dipole decide between the two functions?
:::

::: exercise exr:pic-lithium-hydride {level=2 kind=data views=true}
Lithium gives an electron away for 5.39 eV, and hydrogen takes it for 0.75 eV [@kramida2024; @linstrom2026]. @fig:pic-problem-lih has two curves for a pair of Li and H: two neutral atoms, and two ions that pull each other with $14.40/R$ electronvolts, $R$ in ångström.

1. At which distance do the two curves cross?
2. The molecule has a length of 1.596 Å and a dipole of 5.88 D [@linstrom2026]. One whole charge at this distance would give 7.66 D. What share is it?
3. Describe the pair near the lowest place and at 10 Å in three views: what you could measure, where the electrons are, which terms the function has.
4. A picture with one orbital for both electrons: is it a good first step near, and is it one far away?
:::

::: figure fig:pic-problem-lih {fig=q1-11-problem-lih width=0.95}
For @exr:pic-lithium-hydride: two neutral atoms, and two ions as points of charge. The push at short distance is left out, so the drawing stops before the lowest place.
:::

::: exercise exr:pic-the-push-of-the-triplet {level=2 kind=data}
With many functions our program finds better energies for the triplet than the table in @ex:pic-triplet has.

| $R$, bohr | 1.4 | 2 | 3 | 4 | 5 | 6 |
| --- | --: | --: | --: | --: | --: | --: |
| $E$, $E_\mathrm{h}$ | −0.7817 | −0.8965 | −0.9717 | −0.99313 | −0.99847 | −0.99964 |

1. How high is the triplet above two atoms at 1.4, 2 and 3 bohr, in electronvolts? By how much was the simple function too high?
2. By which factor does the height fall for one more bohr, between 3 and 4, and between 4 and 5?
3. In a gas at 300 K an atom has an energy of about 0.026 eV to spend. How near do two atoms with equal spins come?
4. Compare your distance with the length of the molecule.
:::

::: exercise exr:pic-two-kinds-of-hydrogen {level=2 kind=context}
A proton has a spin too, and two protons obey the same rule as two electrons. In $\ce{H2}$ the spins of the protons form a singlet or a triplet. The molecule turns, and the singlet allows only the states of turning $J = 0, 2, 4, \ldots$ The triplet allows only $J = 1, 3, 5, \ldots$ The first kind is called *para* hydrogen, the second one *ortho* (@fig:pic-problem-kinds).

1. In warm hydrogen each of the four spin functions is equally frequent. What is the ratio of ortho to para?
2. The step from $J = 0$ to $J = 1$ is 118.6 cm⁻¹. How much is it for one mole, in kJ? (One cm⁻¹ is 0.01196 kJ/mol.)
3. In the liquid at 20 K nearly all molecules want the lowest state, and 99.8 percent are para in the end [@wikipediaspinisomers2026]. But the change is slow. How much heat comes out of one mole of fresh liquid while it changes?
4. One mole of the liquid needs 0.904 kJ to boil. Why do makers of liquid hydrogen let the change happen *before* they fill the tank?
:::

::: figure fig:pic-problem-kinds {fig=q1-11-problem-hydrogen-of-two-kinds width=0.95}
For @exr:pic-two-kinds-of-hydrogen: the lowest states of turning, para on the left and ortho on the right.
:::

## An evening each

::: exercise exr:pic-a-third-road {level=3 kind=derivation}
In 1949 Coulson and Fischer let each function *lean*: $a = \mathrm{A} + \kappa\mathrm{B}$ and $b = \mathrm{B} + \kappa\mathrm{A}$, and then put one electron into each: $a(1)\,b(2) + b(1)\,a(2)$ [@shaik2021].

1. Multiply out, and sort by $C$ and $I$.
2. Show that this is the function of @der:pic-one-mixing with $\lambda = \dfrac{2\kappa}{1 + \kappa^2}$.
3. Which $\kappa$ gives $\lambda = 0.2645$? What do $\kappa = 0$ and $\kappa = 1$ give?
4. A colleague says that this function has no ionic terms, for each electron has a function of its own. Is he right? What would you say about the word "ionic" now?
:::

::: exercise exr:pic-the-end-of-the-curve {level=3 kind=estimation}
Far away the picture with one electron at each atom gives a gain that goes roughly like $S^2$.

1. Test it. The energies of unchanged atoms are −1.0025247 at 5 bohr, −1.0005092 at 6 and −1.0000174 at 8. The squares of the overlap are 0.009327, 0.002218 and 0.0001035. How constant is the ratio?
2. Why $S^2$ and not $S$, as in the ion?
3. The known curve has −1.0008357, −1.0000556 and −1.0000088 at 6, 8 and 10 bohr. The function gives −1.0000005 at 10 bohr. How large is the part that is missing at 6, 8 and 10 bohr?
4. Does this part fall like an exponential or like a power of $1/R$? Find the power from two neighbours. Where could such a pull come from, if not from sharing?
:::

::: exercise exr:pic-twist-a-double-bond {level=3 kind=computation views=true}
In ethene two p functions stand side by side, one at each carbon atom, and two electrons are in them (@fig:pic-problem-twist). Now one half of the molecule is turned by the angle $\theta$. The overlap of the two functions is $S = S_0\cos\theta$. The carbon atoms stay where they are.

1. At 90° $S$ is zero, and $\psi_+$ and $\psi_-$ have the same energy. Both electrons in $\psi_+$: what share of ionic terms does this function have, and how far apart are the two carbon atoms?
2. The two configurations then have the same energy $E_0$, and $H_{12} = k$ with $k > 0$. Find the lower energy of the mixture, and $c$, $t$ and $\lambda$.
3. Describe the twisted molecule in three views. Which first step would you take for it, and why is distance not the point?
4. At 90° the $X$ of @eq:pic-heitler-london has only the push $K$ left, and that is positive. Which of the two, singlet or triplet, has the lower energy in this picture?
:::

::: figure fig:pic-problem-twist {fig=q1-11-problem-dihydrogen-in-carbon width=0.95}
For @exr:pic-twist-a-double-bond: ethene, flat and twisted, with the two p functions that the electrons are in.
:::

::: exercise exr:pic-fit-a-spring {level=3 kind=data}
Near its lowest place the known curve is nearly a spring. Take these five points [@pachucki2010]:

| $R$, bohr | 1.0 | 1.2 | 1.4 | 1.6 | 1.8 |
| --- | --: | --: | --: | --: | --: |
| $E$, $E_\mathrm{h}$ | −1.124540 | −1.164935 | −1.174476 | −1.168583 | −1.155069 |

1. The constant of a spring is $k = [E(R - h) + E(R + h) - 2E(R)]/h^2$. Compute it at 1.4 bohr with $h = 0.2$.
2. The vibration has $\sqrt{k/\mu}$ in atomic units, with $\mu = 918.1$ for two protons. One such unit is 219 475 cm⁻¹. Compare with the measured 4401 cm⁻¹.
3. A better rule uses all five points: $k = [-E_{1.0} + 16E_{1.2} - 30E_{1.4} + 16E_{1.6} - E_{1.8}]/(12h^2)$. What does it give?
4. Why was the first result too high by two percent? What does this say about the word "spring"?
:::

::: exercise exr:pic-orbitals-are-wrong {level=3 kind=context}
A page on the web says: "**Orbitals are wrong.** They say that a broken $\ce{H2}$ molecule turns into $\ce{H+}$ and $\ce{H-}$ half of the time. Every chemist knows that this is nonsense. Real electrons sit in pairs between atoms. Throw your orbitals away!" (The page is invented.)

1. What is right in it?
2. Find two mistakes, and give a number against each.
3. Which question would you ask the writer about *his* picture?
4. Write a fair answer of at most 60 words. It should not say that one of the pictures has won.
:::
