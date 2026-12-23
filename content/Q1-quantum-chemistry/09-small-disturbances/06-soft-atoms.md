---
title: Soft atoms
---

*A data lab.* You need this page, a pencil, squared paper and a calculator with a root, and about 40 minutes. No person has done the lab yet.

## The question

Which atoms are soft, and can you tell it from one other number? Section 9.3 had two ideas. A *large* atom is soft, because $z$ is large there. An atom that holds its electron *loosely* is soft, because its gaps are small. For a real atom with 18 or 54 electrons you cannot do the sum. But you can test the ideas.

::: lab lab:nud-soft-atoms (Which atoms are soft?) {kind=data data=soft-atoms}

The table has the polarizability of ten atoms [@cccbdbpolarizability2026] and the energy that takes their first electron away [@kramida2024].

| Atom | Polarizability, Å³ | Ionization energy, eV |
| ------ | -------- | -------- |
| H | 0.667 | 13.598 |
| He | 0.208 | 24.587 |
| Ne | 0.381 | 21.565 |
| Ar | 1.664 | 15.760 |
| Kr | 2.498 | 14.000 |
| Xe | 4.005 | 12.130 |
| Li | 24.33 | 5.392 |
| Na | 24.11 | 5.139 |
| K | 43.4 | 4.341 |
| Zn | 5.75 | 9.394 |

1. *Guess first.* Cover the middle column. Order the ten atoms from hard to soft, by the last column only. Then look. How many atoms stand in a wrong place?
2. *Make a length.* Take the third root of each polarizability. For hydrogen it is 0.874 Å, or 87 pm. Compute it for helium, xenon and potassium. Compare them with what you know about the sizes of these atoms.
3. *Draw.* Plot the logarithm of the polarizability against the logarithm of the ionization energy. You may use @fig:nud-lab-plot and only draw the line.
4. *Read the slope.* By how much does the logarithm of the polarizability fall when the logarithm of the energy grows by one?
5. *Test a formula.* If you put the ionization energy into the denominator of the second order and nothing else, you expect the slope −1. If the size of the atom follows from the energy too, as in hydrogen-like atoms, where a length goes with $1/\sqrt{E_\mathrm{i}}$, you expect −2. What do you find?

:::

::: figure fig:nud-lab-plot {fig=q1-09-data-lab-softness width=1}
The ten atoms of the lab, on logarithmic scales. The two lines have the slopes −2 and −3 and go through hydrogen.
:::

## Compare

- *The order.* By the ionization energy it is He, Ne, Ar, Kr, H, Xe, Zn, Li, Na, K. By the polarizability it is He, Ne, H, Ar, Kr, Xe, Zn, Na, Li, K. Only hydrogen is far out of its place, and lithium and sodium change places by 1 percent.
- *The lengths.* Helium 59 pm, hydrogen 87 pm, xenon 159 pm, potassium 351 pm. These are lengths of the size of an atom. The third root of a softness is a size, though nobody has put a ruler there.
- *The slope.* A straight line through all ten points has the slope −2.9. So neither of the two simple expectations is right. The energy in the denominator gives one power, the size of the cloud gives a second one, and there is a third one left over.
- *Where is the third?* In the number of electrons that take part. Hydrogen has one electron to lean, and helium has two. Xenon has eight in its outer shell and more behind them. Multiply the energy out and look at $\alpha_\mathrm{p}E_\mathrm{i}^2$ in Å³ eV²: 123 for H, 126 for He, but 413 for argon, 589 for xenon and 818 for potassium. The atoms at the end of the list have more to give than one number can say.
- *Hydrogen is odd.* The page of the source calls its list "experimental". But 0.667 Å³ is just the $\tfrac92a_0^3$ of @eq:nud-hydrogen, to all its digits. So we take it for a value of the theory. The page does not say so, and we have not opened the old collection that it names. Before you compare a theory with a measurement, look whether the measurement is one.

## What this lab does not show

Ten points and a line are not a law. We chose atoms with full shells or with one electron outside, and zinc. The values for hydrogen, lithium and potassium come from an older collection than the seven others. Our source gives no uncertainty for each value. If you want to go on, take ten more atoms from the page of the source, and draw them with another sign. Do they follow the same line?

## Change one thing

- *Molecules.* The list of the source has 1.710 Å³ for N₂ and 1.100 Å³ for one N atom, and 0.787 Å³ for H₂ and 0.667 Å³ for H. Is a molecule as soft as its two atoms together? Which way does the bond change it? Give a reason with gaps.
- *One electron at a time.* The ion He⁺ has one electron and $Z = 2$. All its lengths are half of those of hydrogen and all its energies are four times as large. What is its polarizability? ($\tfrac92/16 = 0.28\,a_0^3$.) Compare it with half of the value for helium, and say what this tells you about the push between the two electrons.
