---
title: The true curve
---

**A lab on paper.** You need the table, a calculator and squared paper. The energies come from our own calculation with the exact equation, and a program compared the lowest place and the three ions with values from the literature. No person has done the lab yet.

## The question

A table has eleven energies and nothing about the motion of the electron. Can you find the kinetic energy in it all the same?

::: lab lab:ion-the-true-curve (What a curve knows) {kind=data data=h2plus-exact}

**The table.** The distances are in bohr and the energies in hartree. The free atom with a far proton has −0.5.

| $R$ | Exact, lower state | Exact, upper state | Two unchanged functions, sum |
| --: | --: | --: | --: |
| 1.00 | −0.45179 | 0.43519 | −0.28837 |
| 1.25 | −0.54180 | 0.20543 | −0.42296 |
| 1.50 | −0.58232 | 0.04350 | −0.49501 |
| 1.75 | −0.59872 | −0.07645 | −0.53382 |
| 2.00 | −0.60263 | −0.16753 | −0.55377 |
| 2.25 | −0.59995 | −0.23764 | −0.56262 |
| 2.50 | −0.59382 | −0.29207 | −0.56483 |
| 3.00 | −0.57756 | −0.36809 | −0.55908 |
| 4.00 | −0.54608 | −0.44555 | −0.53687 |
| 5.00 | −0.52442 | −0.47729 | −0.51920 |
| 6.00 | −0.51197 | −0.49064 | −0.50907 |

**Your work.**

1. **Draw.** Put the three columns on one sheet, the distance to the right and the energy upwards. Join the points with smooth lines.
2. **Depth and length.** Read the lowest place of both curves for the lower state. Give the length in picometres and the depth in electronvolts (1 bohr is 52.92 pm, 1 hartree is 27.21 eV).
3. **Who is above whom?** Check in each row that the sum lies above the exact curve. Do you know why it must?
4. **The slope.** At 1.25, 1.50, 1.75, 2.00, 2.25, 4.00 and 5.00 bohr both neighbours in the table are equally far away. There the slope is the difference of the two neighbours divided by the distance between them. Compute the seven slopes of the exact curve.
5. **The hidden energy.** Use @eq:ion-virial, $E_\mathrm{k} = -E - R\,\mathrm{d}E/\mathrm{d}R$, and find the kinetic energy at these seven places. Draw it as a new curve, with a line at 0.5 for the free atom.
6. **Read it.** Where does your curve cross the line? What does the electron gain at 4 bohr, and what does it pay at 1.5 bohr?
7. **A trap.** The unchanged functions have their lowest place near 2.5 bohr, where the slope is zero. The recipe of step 5 gives $E_\mathrm{k}$ = 0.565 there. The right value for these functions is 0.383. What went wrong?

:::

## Compare

Do the seven steps first. Then look at @fig:ion-lab-curves.

::: figure fig:ion-lab-curves {fig=q1-10-data-lab-two-curves width=1}
Left: the eleven exact energies and the curve of two unchanged functions. Right: the kinetic energy from the slopes (points) and from the function itself (line).
:::

- **Depth and length.** Exact: 2.00 bohr or 105.7 pm, and 0.1026 hartree or 2.79 eV. Unchanged functions: about 2.5 bohr or 132 pm, and 0.0648 hartree or 1.76 eV.
- **Who is above whom?** The sum is a guess for the lowest state, and no guess lies below the right energy (Chapter 7).
- **The hidden energy.**

| $R$, bohr | Slope from the table | $E_\mathrm{k}$ from the slope | $E_\mathrm{k}$ from the function |
| --: | --: | --: | --: |
| 1.25 | −0.2611 | 0.868 | 0.838 |
| 1.50 | −0.1138 | 0.753 | 0.737 |
| 1.75 | −0.0406 | 0.670 | 0.661 |
| 2.00 | −0.0025 | 0.608 | 0.602 |
| 2.25 | 0.0176 | 0.560 | 0.557 |
| 4.00 | 0.0266 | 0.440 | 0.438 |
| 5.00 | 0.0171 | 0.439 | 0.442 |

- **Read it.** The curve crosses the line between 2.25 and 4 bohr. (The exact place is 2.70 bohr.) At 4 bohr the electron has 0.06 hartree *less* energy of motion than in the atom. At 1.5 bohr it has 0.24 more.
- **How good are the slopes?** Within two hundredths of a hartree from 1.5 bohr on. At 1.25 bohr the curve bends so much that its neighbours give a bad slope.
- **The trap.** The virial theorem belongs to a function that may choose its own size. The unchanged functions may not. A recipe that is right for the exact answer can be wrong for a guess, and nothing in the number warns you.

**What have you found?** You had one curve, the whole energy. The laws of motion of the electron are inside of it, and a slope is enough to take them out. We know of no instrument that shows the kinetic energy of an electron between two protons at 1.5 bohr. With this law you know it all the same.
