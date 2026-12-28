---
title: How far to trust it
---

A list of shares looks exact. Behind it stand a search, a method and a temperature, and each of them can be wrong. Here are the sizes of these errors, as far as we know them.

## Fifteen gaps of three chains {#sec:cnf-fifteen}

For the shapes of butane, pentane and hexane there are very good computed energies [@gruzman2009]. The collection GMTKN55 has fifteen of these gaps and the places of all atoms [@goerigk2017]. Each gap is the energy of one shape above the stretched one. We computed the same fifteen with our two cheap methods.

::: figure fig:cnf-trust {fig=q2-07-how-far-to-trust width=1}
The error of two cheap methods for fifteen gaps, computed minus reference. Orange squares: the force field MMFF94. Grey circles: GFN2-xTB. On the left are the nine shapes without a bump, on the right the six in which two ends meet. Computed here at the shapes of the collection.
:::

| Shapes | MMFF94, mean | MMFF94, worst | GFN2-xTB, mean | GFN2-xTB, worst |
| --- | --- | --- | --- | --- |
| nine without a bump | +1.3 | +3.3 | +0.3 | +2.1 |
| six with a bump | +6.2 | +10.3 | −1.1 | −1.8 |

All numbers are in kJ/mol. The force field puts every bent shape too high, all fifteen of them. Where two ends meet, it is wrong by 6 kJ/mol on average. For the count of @sec:cnf-bump this does not matter, because these shapes are rare by each method. The other error matters more. It is about half a kJ/mol for one bend, and it has the same sign at the next bend. **An error with a fixed sign grows with the length of the chain.**

GFN2-xTB is nearer, and its errors have both signs. But look at the shape of hexane with three equal bends in a row. The reference has 5.2 kJ/mol, and GFN2-xTB has 7.3. Three bends in a row are the beginning of a coil, and GFN2-xTB finds coils too dear.

There is a surprise in the reference itself. One bend costs 2.5 kJ/mol. Do three cost 7.5? No, only 5.2. The parts of a curled chain pull each other a little, and the third bend is cheaper than the first. So the simple rule "so much for each bend" is a first guess and no more.

## A molecule with hydrogen bonds is harder {#sec:cnf-harder}

In an alkane all shapes have the same kind of contacts. In alanine a strong contact is exchanged for another kind, and the errors do not cancel so well.

The two cheap methods give a warning here. MMFF94 puts shape IIa 17 kJ/mol *under* shape I. GFN2-xTB puts it 13 kJ/mol *over* shape I. The best value of the study is near zero [@barone2023]. Both methods are wrong by more than 10 kJ/mol, and they are wrong in opposite directions. A share from either of them has no meaning. For a first list of places both were good enough.

How good are the better methods? The study compared three of them with its best energies for all shapes of alanine.

| Method | Mean size of the error | Worst error |
| --- | --- | --- |
| a double hybrid with a far pull | 0.2 | 0.5 |
| MP2 | 0.3 | 1.2 |
| B3LYP with a far pull | 1.1 | 2.7 |

These numbers are in kJ/mol. They were computed by others, with sets that we did not use, and they hold for one molecule. Now read them with @fig:cnf-error-share. With the first method a share is good to a few of 100. With the last one it can be wrong by 20.

## What the number does not contain {#sec:cnf-not-in}

An error of the method is only one of five. Go through the list before you report a share.

- **The search.** A shape that nobody found has no error bar. Give the number of starts, and how often the rarest shape was found (@sec:cnf-missed).
- **The energy.** One method, one number. A second method of another kind shows how far it can move.
- **The vibrations.** Energies are not Gibbs energies. For alanine the difference was 2.5 kJ/mol (@ex:cnf-eighty).
- **The neighbours.** We computed one molecule in empty space. In a liquid or a crystal other shapes can win (Chapter 8).
- **The clock.** Shares need time to form. In a cold beam or a crystal the shapes can be held in a mixture that no formula of this chapter gives.

Which statements can bear all this? "There are two families of shapes, with different hydrogen bonds" is safe. "The four high shapes are absent" is safe too, for 20 kJ/mol is far more than any error in the list. "Shape I has 78 percent" is not. "Shape I has more than half" may be right, and the better methods say so.

## How to write it {#sec:cnf-report}

This report is invented, but a real one can look like it.

> We looked for shapes of hexane with 200 starts by chance and MMFF94, and optimized all shapes within 25 kJ/mol with GFN2-xTB. The rarest shape was found four times. Energies are from B3LYP-D4/def2-TZVP, and the Gibbs energies are for 298 K in the gas. If each bend is wrong by 0.5 kJ/mol, the share of the stretched shape lies between 16 and 26 percent. We use the mean over all shapes.

You can repeat this work, and you can see where it may fail. Compare it with the sentence "The most stable shape was used". It does not say how the shape was found, or that there are others.
