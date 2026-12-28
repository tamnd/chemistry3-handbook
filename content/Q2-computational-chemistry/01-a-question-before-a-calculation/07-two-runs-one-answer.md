---
title: Is the calculation done?
---

**A lab on paper.** You need a calculator, squared paper and the table on this page. It takes about an hour.

## The question

You make the set of functions larger and larger. When may you stop? A good sign would be a number that no longer changes. But *which* number do you watch?

::: lab lab:pln-two-runs-one-answer (Sixteen runs for one molecule) {kind=data data=water-ladder}

We computed one water molecule sixteen times by the Hartree-Fock method, always at the same shape, each time with another set of functions. Here are eleven of the runs. The measured dipole moment of the molecule is 1.855 D [@cccbdb2022].

| Set | Functions | $E$ in $E_\mathrm{h}$ | Dipole moment in D |
| --- | ---: | --- | --- |
| STO-3G | 7 | −74.96303 | 1.725 |
| 3-21G | 13 | −75.58541 | 2.436 |
| 6-31G* | 18 | −76.00911 | 2.220 |
| def2-SVP | 24 | −75.96098 | 2.134 |
| cc-pVDZ | 24 | −76.02677 | 2.057 |
| aug-cc-pVDZ | 41 | −76.04139 | 2.000 |
| def2-TZVP | 43 | −76.05900 | 2.159 |
| cc-pVTZ | 58 | −76.05713 | 2.026 |
| aug-cc-pVTZ | 92 | −76.06057 | 1.984 |
| cc-pVQZ | 115 | −76.06479 | 2.008 |
| cc-pV5Z | 201 | −76.06705 | 2.003 |

**Your work.**

1. **Guess.** Which of the two numbers comes to rest first, the energy or the dipole moment? Write it down.
2. **One family.** Take the four sets of the family cc-pVDZ, cc-pVTZ, cc-pVQZ, cc-pV5Z. Compute each step of the energy in kJ/mol, and each step of the dipole moment in D and in percent.
3. **Two pictures.** Draw both against the number of functions for all eleven runs. Use a scale for the energy on which you can see the last three steps.
4. **Two of a kind.** Find two sets whose energies differ by about 5 kJ/mol and whose dipole moments differ by more than 0.1 D. Then find two sets whose dipole moments are nearly equal and whose energies differ by more than 60 kJ/mol.
5. **The measurement.** Which set comes closest to 1.855 D? Would you recommend it?
6. **Decide.** A friend needs the dipole moment to 0.05 D. Which set do you give him, and which sign tells him that he is done?

:::

## Compare

Do your own work first. These are our numbers.

- **One family.** The energy goes down by 79.7, then 20.1, then 5.9 kJ/mol. The dipole moment changes by −0.031, −0.018 and −0.005 D, which is 1.5, 0.9 and 0.2 percent.
- **Two of a kind.** cc-pVTZ and def2-TZVP differ by 4.9 kJ/mol and by 0.133 D. And aug-cc-pVDZ, with 41 functions, has the dipole moment of cc-pV5Z with 201, to 0.003 D. Their energies are 67 kJ/mol apart.
- **The measurement.** The smallest set of all, STO-3G, comes closest. It misses by 0.13 D and the largest set by 0.15 D.

**So when are you done?** Neither number watches over the other. A total energy that is still falling by 20 kJ/mol can go with a dipole moment that is long at rest. And an energy that is as good as that of a neighbour says nothing about the dipole moment. The reason is where the functions sit. The energy gains most from functions near the nuclei, where the electrons are fast. The dipole moment needs functions far outside, where the cloud is thin, and the sets with "aug" have these.

The rule is short. **Watch the number that you need.** Make the set larger, and see whether *this* number moves by less than you allow. For the friend with 0.05 D, aug-cc-pVDZ is good enough *as a set*, and he sees it because the next larger set of the same family changes his number by only 0.016 D. But he is not done. At the end of the ladder this method still misses the measured value by 0.15 D, three times his limit. He needs a better method, and no larger set can give him that.

**And the smallest set?** It has the best value and the worst reason. Its next larger neighbour jumps to 2.44 D, so nothing is at rest there. Two errors have cancelled by accident: the set is too small, and the method makes the cloud of water too lopsided. With 201 functions the first error is gone and the second stays, 0.15 D or 8 percent. If you recommend STO-3G because it "fits", you will be punished at the next molecule.

**What the table cannot tell.** All sixteen runs have the nuclei at one shape and held still. The measured molecule moves. That changes its mean dipole moment a little, and the table does not say how much.
