---
title: One line of output
---

We start with the line itself. You learn what it counts, from which zero, and why it is as large as it is. At the end you can answer your friend's first question, and you see why she has to ask another one.

## What the number counts {#sec:pln-what-it-counts}

Every energy is counted from somewhere. The height of a mountain is counted from the sea, and the tables of heats in P3 are counted from the elements. A program for molecules has no sea and no table of elements. It has nuclei and electrons, so it takes the only zero that all molecules share: everything taken apart.

::: definition def:pln-total-energy (Total energy) {lean="none: a definition of words; the energy operator has its home in Q1"}
The *total energy* $E$ of a molecule is the energy of all its electrons and nuclei, with the nuclei held still at given places. Its zero is the state in which all electrons and all nuclei are infinitely far from each other and at rest.
:::

For water these are 13 particles: ten electrons, one oxygen nucleus and two protons. Far apart and at rest they have the energy zero. Let them fall together and they give energy away, so the molecule lies far below zero. That is all that the minus sign says.

::: figure fig:pln-zero {fig=q2-01-zero-of-the-energy width=1}
From nothing to a molecule in two steps. The first step makes atoms from 13 particles. The second makes a molecule from atoms, and on this scale you can hardly see it.
:::

The unit is the hartree, $E_\mathrm{h}$. One hartree for each molecule is 2625.5 kJ for each mole. So your friend's −76.02677 is
$$ E = \qty{-76.02677}{} \times \qty{2625.5}{kJ/mol} = \qty{-199608}{kJ/mol}. $$ {#eq:pln-water-kj}
Two hundred thousand kilojoules for 18 grams of water. No reaction that you know comes near this number, and there is a good reason.

## Why it is so large {#sec:pln-why-large}

Look at the two steps of @fig:pln-zero again, now with numbers. They all come from the same method, Hartree-Fock with the large set cc-pV5Z.

| | $E$ in $E_\mathrm{h}$ | Share |
| --- | --- | --- |
| one oxygen atom | −74.8188 | 98.4 % |
| two hydrogen atoms | −1.0000 | 1.3 % |
| the step from three atoms to the molecule | −0.2483 | 0.3 % |
| water molecule | −76.0670 | 100 % |

Nearly everything is the oxygen atom. And most of the energy of the oxygen atom belongs to the two electrons next to its nucleus, which do not care whether there is hydrogen in the neighbourhood. All of chemistry is in the last 0.3 percent. If you wish to weigh a captain and you have only a scale for ships, you can weigh the ship with the captain on board, then without him, and subtract. That is what we do from here on. The total energy is the ship.

::: figure fig:pln-depth {fig=q2-01-depth-of-the-well-to-scale width=1}
Three bars, and each is a piece of the one before it, enlarged. The whole energy of a water molecule, the part that three atoms give when they join, and a gap of 4 kJ/mol between two shapes.
:::

::: example ex:pln-how-large (How large is 4 kJ/mol?)
*Two shapes of a molecule differ by 4 kJ/mol. Which part of the total energy of water is this? And how many decimals of a hartree do you need to see it?*

*In hartree.* Divide by 2625.5:
$$ \frac{\qty{4}{kJ/mol}}{\qty{2625.5}{kJ/mol}} = \qty{0.00152}{}. $$
So 4 kJ/mol are 0.0015 $E_\mathrm{h}$. You see it in the third decimal.

*As a part.* Divide by the total energy of @eq:pln-water-kj:
$$ \frac{\qty{4}{kJ/mol}}{\qty{199608}{kJ/mol}} = \qty{2.0e-5}{}. $$
That is two parts in 100 000, so the answer of the question at the start of the chapter is C.

*The last decimal.* The fifth decimal, 0.00001 $E_\mathrm{h}$, is worth 0.026 kJ/mol. With five decimals you lose nothing that a chemist can measure. With two decimals you lose up to 13 kJ/mol, more than most gaps between shapes.

*A picture for it.* If 4 kJ/mol were a captain of 70 kg, the total energy would be a ship of 3500 tonnes.
:::

::: figure fig:pln-zoom {fig=q2-01-zoom-into-the-total width=1 interactive=zoom-into-the-total}
The way from the total energy to a question of chemistry, in steps of ten. On a screen you go down step by step and see at each step which things have this size.
:::

@fig:pln-zoom goes down in steps of ten from the total energy to the size of a question. The strength of both bonds is in the third step. The gaps between shapes come only in the fifth and sixth.

## Right to the last digit, and right about what? {#sec:pln-same-digits}

Is the friend's number right? This is a fair question, and it has a sharp answer. A group in Virginia teaches students to write their own program, and it puts test numbers on the net. One of them is a water molecule in a given shape, by the Hartree-Fock method with the small set STO-3G [@crawfordh2o2026]. We typed the same shape into another program, PySCF [@sun2026].

| Program | Set | $E$ in $E_\mathrm{h}$ |
| --- | --- | --- |
| the project in Virginia | STO-3G | −74.942079928192 |
| ours, PySCF 2.15.1 | STO-3G | −74.942079928192 |

Twelve decimals, and all are equal. Two groups of people wrote these programs. If one of them had a mistake in an integral, you would see it. Such an agreement says that the *arithmetic* is right.

Now leave the program as it is and change the set of functions. The shape in the next table is a little different, and it is the same in all three lines.

| Set | Functions | $E$ in $E_\mathrm{h}$ | Dipole moment in D |
| --- | --- | --- | --- |
| STO-3G | 7 | −74.96303 | 1.73 |
| cc-pVDZ | 24 | −76.02677 | 2.06 |
| cc-pV5Z | 201 | −76.06705 | 2.00 |

The second line is your friend's number. So now you know what she did: Hartree-Fock, one molecule, the set cc-pVDZ. Two programs agree in twelve decimals, and two sets already disagree in front of the decimal point (@fig:pln-same-digits). Both facts are true at the same time, because they are about different things. The first is about the program, and the second is about the model that you gave to it.

::: figure fig:pln-same-digits {fig=q2-01-same-digits-two-programs width=1}
Left, one model in two programs. All digits agree. Right, one program and three sets of functions. The numbers part ways in front of the decimal point.
:::

And the molecule itself? You can estimate its true total energy from measurements. The energy of an atom is the price of taking all its electrons away, one after the other. For the three atoms the measured prices add up to 76.109 $E_\mathrm{h}$ [@kramida2024]. To take water apart into atoms costs 927 kJ/mol more, or 0.35 $E_\mathrm{h}$ (P2, Chapter 3). So water lies near −76.5 $E_\mathrm{h}$, and *every* number in our tables is too high by 0.4 $E_\mathrm{h}$ or more. That is over 1000 kJ/mol, more than the strength of both bonds of the molecule together.

Would you use a method that is wrong by more than the whole molecule? People do it every day, and they get good answers. The next section says why.

::: check chk:pln-total
1. Which of these belong to the zero of the total energy: the elements hydrogen and oxygen at 25 °C, three free atoms, or three nuclei and ten electrons far apart?
2. A program prints −0.4999 $E_\mathrm{h}$ for a hydrogen atom. Give it in kJ/mol. What does this energy buy you if you pay it?
3. Two programs give −76.02677 and −76.02677 for the same input. A friend says, "So it is a good energy for water." What do you answer?
4. Someone gives an energy with two decimals, −76.03 $E_\mathrm{h}$. How large is the part that was cut away, at most, in kJ/mol?
:::
