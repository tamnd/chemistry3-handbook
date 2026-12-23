---
title: One at each atom
---

Heitler and London began at the other end. Far apart there are two hydrogen atoms, and nobody doubts what they look like. What happens to this function when the atoms come near?

## An electron for each atom {#sec:pic-an-atom-each}

Put electron 1 at A and electron 2 at B. The function is A(1)B(2). But this gives the electrons names, and Chapter 6 has forbidden that. B(1)A(2) is as good, and only the sum or the difference of the two is allowed. The spins are a singlet, so the places take the plus sign.

::: definition def:pic-valence-bond (The second picture: one electron for each atom) {lean="none: a definition, with nothing to prove"}
**Valence bond theory** starts with electrons that belong to atoms, and pairs them. For two hydrogen atoms:
$$ \Psi_\mathrm{VB} = \frac{\mathrm{A}(1)\mathrm{B}(2) + \mathrm{B}(1)\mathrm{A}(2)}{\sqrt{2 + 2S^2}}\times\tfrac{1}{\sqrt2}(\uparrow\downarrow - \downarrow\uparrow) . $$ {#eq:pic-vb-function}
:::

You know this function. It is the covalent half of @eq:pic-four-terms, and nothing else. On your sheet, take the two counters away from AA and BB and lay them on AB and BA.

::: figure fig:pic-one-at-each-atom {fig=q1-11-one-at-each-atom width=0.95}
The function of the second picture on the same plane, at 4 bohr. Two hills are left, one for each way to give an electron to each atom. The two corners with both electrons at one atom are nearly empty.
:::

@fig:pic-one-at-each-atom has two hills in place of four. This picture has an opinion about two electrons: they avoid the same atom. Near the bond length the clouds of the two atoms overlap, so they still meet. At 1.4 bohr both are in the same half in 39 percent of all looks.

## Which area makes the depth {#sec:pic-which-area}

Now the energy. There are two products in the function, and two areas come out. Let $\hat H$ have everything in it: the motion, the pull, and the push of the electrons and of the protons. Then
$$ Q = \iint \mathrm{A}(1)\mathrm{B}(2)\,\hat H\,\mathrm{A}(1)\mathrm{B}(2)\,\mathrm{d}\tau_1\mathrm{d}\tau_2, \qquad X = \iint \mathrm{A}(1)\mathrm{B}(2)\,\hat H\,\mathrm{B}(1)\mathrm{A}(2)\,\mathrm{d}\tau_1\mathrm{d}\tau_2 , $$ {#eq:pic-q-and-x}
and with the same four lines of algebra as in Chapter 10
$$ E_\pm = \frac{Q \pm X}{1 \pm S^2} . $$ {#eq:pic-heitler-london}
The plus sign is for the singlet. We keep the minus sign for later. In place of $S$ there is $S^2$, because two electrons change their atoms at once, and each of them brings one factor $S$.

*The first area, $Q$,* is the energy of two atoms that keep their electrons and their names. @fig:pic-exchange shows its curve. It has a valley, but a poor one: 0.53 eV at 99 pm.

*The second area, $X$,* belongs to the product in which each electron is "at A and at B". With it the valley is 3.16 eV, at 86.9 pm. So the exchange term makes five sixths of the bond.

::: figure fig:pic-exchange {fig=q1-11-exchange-makes-the-depth width=1}
The energy of two unchanged atoms. Dashed: electron 1 stays at A and electron 2 stays at B. Full line: the function with both products. The step between the two lowest places is 2.6 eV.
:::

What is inside of $X$? Open it at 1.6 bohr. It has three parts, in hartree:

| Part of $X$ | What it is | Value |
| --- | ------------------------------- | --: |
| $2S\,b$ | motion and pull of both protons, for the shared region $\phi_\mathrm{A}\phi_\mathrm{B}$ | −1.2181 |
| $K$ | the push of the two electrons in that region | +0.2716 |
| $S^2/R$ | the push of the protons | +0.3038 |
| $X$ | all together | −0.6427 |

The number $b$ is the area over $\phi_\mathrm{A}\phi_\mathrm{B}$ with the energy of one electron, −0.8735. It is the $\beta$ of Chapter 10 without the push of the protons. So look at the signs. The push of the electrons, which Chapter 6 called the exchange energy, is *positive*. It works against the bond. The depth comes from the first line. That is an electron that has two atoms for itself, and you know this from the ion.

::: example ex:pic-exchange-by-hand (How much the exchange brings)
*The question.* By how much does the second product lower the energy at 1.6 bohr?

*The formula.* Take $Q$ away from @eq:pic-heitler-london:
$$ E_+ - Q = \frac{X - QS^2}{1 + S^2} . $$

*The calculation.* $Q = -1.0154$, $X = -0.6427$ and $S^2 = 0.4861$. So $E_+ - Q = (-0.6427 + 0.4936)/1.4861 = -0.1003$ hartree, or −2.73 eV. The energy is $-1.0154 - 0.1003 = -1.1157$.

*Does it make sense?* As in Chapter 10, a large part of $X$ is only the overlap: 0.4936 of 0.6427. What counts is the rest.
:::

## What "exchange" means {#sec:pic-what-exchange-means}

The word has done much harm. It sounds as if the two electrons ran from atom to atom and as if this running held the atoms together. @fig:pic-what-changes-places puts three things apart.

::: figure fig:pic-what-changes-places {fig=q1-11-what-changes-places width=1}
Three things with one name. An exchange is a step on paper: write 2 for 1 and 1 for 2. The exchange area is a number for the region that both functions share. A traffic of electrons between the atoms is in neither of the two formulas.
:::

1. *A step on paper.* You write 1 for 2 and 2 for 1, and you look at the sign. Nothing has moved.
2. *An area.* $X$ has two products in it that differ by this step. It is a number for a fixed distance, and there is no time in it.
3. *A traffic.* This one does not exist in the function. The state is stationary (Chapter 3). Its chances are the same now and later.

What *is* true: you cannot say which electron is at A. The function has both ways in it, and it has a lower energy than a function with names.

## Two depths {#sec:pic-two-depths}

::: example ex:pic-two-depths (Two curves against one)
*The question.* Which picture gives the better molecule?

*First with unchanged atoms.* @fig:pic-curve-of-each has both curves.

::: figure fig:pic-curve-of-each {fig=q1-11-curve-of-each-picture width=1}
Both pictures with unchanged atoms, and the exact curve. The energy is counted from two free atoms.
:::

| Function | Length, pm | Depth, eV |
| --- | --: | --: |
| both in one orbital, unchanged atoms | 84.8 | 2.70 |
| one at each atom, unchanged atoms | 86.9 | 3.16 |
| both in one orbital, best size | 73.3 | 3.49 |
| one at each atom, best size | 74.8 | 3.78 |
| exact | 74.1 | 4.75 |

*Then with the best size.* You remember from Chapter 10 that atoms shrink in a molecule. Write $\mathrm{e}^{-\zeta r}$ and let each curve choose its $\zeta$ at each distance. At the lowest place the first picture takes 1.193 and the second one 1.166. Both valleys get deeper, and both lengths jump to the right place (@fig:pic-let-both-shrink).

*The answer.* The second picture is nearer to the truth, by 0.3 to 0.5 eV. Both miss about one electronvolt. Both can only err upwards (Chapter 7), and both do.
:::

::: figure fig:pic-let-both-shrink {fig=q1-11-let-both-shrink width=1}
The same two pictures when the atoms may choose their size. Thin lines: unchanged atoms. Thick lines: the best size at each distance.
:::

The first picture has lost the first round. It is too fair: it gives the two electrons one atom as often as two. The second picture is too strict: it never plans for a visit. We will see in @sec:pic-how-ionic who is nearer to the truth on this point.

::: figure fig:pic-check-which {fig=q1-11-check-which-picture width=0.95}
For question 1 of the check. Three functions on the plane of two electrons, without names.
:::

::: check chk:one-at-each-atom
1. In @fig:pic-check-which one plane belongs to the first picture, one to the second picture, and one to a function that the rule of Chapter 6 forbids. Which is which?
2. At 2 bohr $Q$ is −1.0191, $X$ is −0.4640 and $S$ is 0.5865. Compute $E_+$, and find the depth at this distance in electronvolts.
3. In which line of the table for $X$ is the push of the electrons, and does it help the bond?
4. A film on the web shows two electrons that jump to and fro between two protons, faster and faster as the atoms come near. What would you write below it, in one sentence?
:::

Near the bond length the two pictures differ by a few tenths of an electronvolt. Now pull.
