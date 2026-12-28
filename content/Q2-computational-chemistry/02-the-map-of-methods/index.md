---
title: The Map of Methods
---

::: figure fig:lev-opening {fig=q2-02-opening-nine-boxes width=1}
The shop of this chapter. Nine boxes, one and the same thing in each. On each box stand the factor by which the price grows for a molecule of twice the size, and how far the box was wrong, on average, for fifteen reactions. The energies are from a table of others [@cccbdbenergy2022], the right answers from the set W4-11 [@karton2011].
:::

A shop sells the same thing in nine boxes. In each of them is the energy of a molecule. The price is computer time, and it grows with the molecule. For a molecule of twice the size one box costs 8 times as much, most cost 16 times, and two cost 128 times. On each box stands also how far it was wrong for fifteen reactions whose answers are known.

Does more money buy a smaller error? Often it does, but look closely. The box CCSD(T)/cc-pVDZ is one of the two dearest, and it is wrong by 30 kJ/mol. The much cheaper HF/cc-pVTZ is wrong by 28. And the box with the smallest error of all, 8.5 kJ/mol, is not one of the dearest two. It is MP2/cc-pVTZ.

The names do not help you much. They look like the numbers of bus lines: HF/STO-3G, PBE/cc-pVTZ, CCSD(T)/cc-pVTZ. The seller only shrugs. "They all are popular," he says. **Which box do you take?**

It would be easy if the boxes stood on a ladder, each step dearer and better than the last. This is the first picture that comes to mind, and @fig:lev-opening already does not fit it. In this chapter you get a better picture. The methods stand on a map with two directions. You will learn to read the names as places on this map, to guess the price before you pay, and to look at the errors before you believe.

::: figure fig:lev-three-views {fig=q2-02-three-views-one-molecule-many-numbers width=1}
Ethanol in three views. You see a clear liquid in a bottle. It is made of molecules with nine atoms. And one of these molecules gets a different total energy from each method. The energies are from a table of others [@cccbdbenergy2022].
:::

Ethanol, a liquid that catches fire easily [@cameoethanol2026], is one of the eighteen molecules behind the boxes. @fig:lev-three-views has its total energy by some of the methods. The highest and the lowest differ by almost 3 $E_\mathrm{h}$, about 7800 kJ/mol. The molecule has only one energy, so most of these numbers must be wrong by a great deal. This is no reason to despair: a question is a difference, and in a difference much of the error cancels, as Chapter 1 has shown. How much of it cancels is what separates a good box from a bad one.

## Goals

After this chapter you can:

- say what goes into each family of methods, and what it leaves out;
- read a name like B3LYP-D4/def2-TZVP//GFN2-xTB aloud;
- estimate how the time grows when the molecule becomes twice as large;
- choose a method for a structure, for a reaction and for two molecules that only touch, and defend the choice;
- say when no method of one determinant is allowed.

## Are you ready?

1. What does "self-consistent" mean in the method of Hartree and Fock?
2. One determinant with the best orbitals is still too high in energy. What is missing?
3. Four errors are +3, −3, +5 and −5 kJ/mol. What is their mean, and what is the mean of their sizes?
4. The product of two bell curves on two atoms is one bell curve again. Why is this good for a computer?

The answers are these. The orbitals make a cloud, and in this cloud the same orbitals come out again (@def:scf-self-consistent). The electrons keep out of each other's way at every moment, and one determinant does not know it (@def:mis-correlation-energy). The mean is 0, and the mean size is 4 kJ/mol, so look at both. And each integral then has a short formula (@sec:scf-three-bells). If the second answer is new to you, read @sec:mis-count-pairs first.

## Predict

A method needs one minute for ethanol, and its time grows with the seventh power of the size. How long does it need for a molecule that is twice as large?

- A: about 2 minutes;
- B: about 14 minutes;
- C: about 2 hours.

Write down your letter and one reason. @ex:lev-twice-as-large has the answer.
