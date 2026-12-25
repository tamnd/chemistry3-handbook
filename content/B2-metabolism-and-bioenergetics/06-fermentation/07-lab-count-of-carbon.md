---
title: The Product That Nobody Measured
---

## Three fermentations with a hole {#sec:fer-count-of-carbon}

A laboratory lets three kinds of cells ferment glucose without oxygen. It measures what comes out. In each case one product was forgotten. You can find it, with a pencil.

**Not yet tested by a person.** An AI agent made up the masses for this page and checked the sums with a program. No cells were used, and no person has worked through the lab yet.

::: lab lab:fer-count-of-carbon (Find the product that nobody measured) {kind=data data=three-fermentations}

You need paper, a pencil and a calculator. No substance is used, so you need no safety glasses. It takes about 40 minutes.

*The data.* In each case 1802 mg of glucose, which is 10.0 mmol, are gone. The acids are given as acids, and each mass can be wrong by about 2 percent.

| Cells | What was measured, in mg |
| --- | ---------------------- |
| A | lactic acid 893, CO₂ 446 |
| B | glycerol 371, ethanol 640, CO₂ 698 |
| C | acetic acid 1189, CO₂ 893 |

*The helpers.* Molar masses in g/mol, and electrons for each molecule on its way to CO₂:

| Product | Molar mass | Carbon | Electrons |
| --- | ---: | ---: | ---: |
| lactic acid | 90.08 | 3 | 12 |
| ethanol | 46.07 | 2 | 12 |
| glycerol | 92.09 | 3 | 14 |
| acetic acid | 60.05 | 2 | 8 |
| CO₂ | 44.01 | 1 | 0 |
| hydrogen, H₂ | 2.016 | 0 | 2 |

1. **Guess first.** In which of the three cases is the hole largest?
2. **Turn** each mass into mmol.
3. **Add up the carbon** and compare with the 60 mmol that went in.
4. **Add up the electrons** and compare with the 240 mmol that went in.
5. **Divide** the missing electrons by the missing carbon. Which product fits? How many mmol of it are there?
6. **Doubt.** Take the largest mass of case B 2 percent higher. How much do the two missing numbers change?

:::

## What we found {#sec:fer-count-found}

| Cells | Carbon missing | Electrons missing | Electrons for each carbon |
| --- | ---: | ---: | ---: |
| A | 20.1 mmol | 121 mmol | 6.0 |
| B | 4.3 mmol | 17 mmol | 4.0 |
| C | 0.1 mmol | 82 mmol | no carbon |

- **A made ethanol,** 10 mmol of it. Six electrons for each carbon atom is the number of ethanol and of no other product in the list. So these cells make lactate, ethanol and CO₂, one of each from a glucose.
- **C made hydrogen,** 41 mmol. No carbon is missing, but a third of the electrons is. The only product without carbon that carries electrons is H₂. A gas that nobody collected!
- **B is a trap.** Four electrons for each carbon atom fit to acetic acid, 2.1 mmol, *and* to lactic acid, 1.4 mmol. The books cannot tell them apart, because both have the formula $(\ce{CH2O})_n$. When we made up the case, we took acetic acid. You could not know it.

And the doubt? In case B 2 percent more of the CO₂ change the missing carbon from 4.3 to 4.0. With 2 percent more of the ethanol the missing electrons fall from 17 to 14. A small hole is a difference of large numbers, and it suffers from the errors of all of them. In A and C the holes are large, and they stand.

The three cases have what the law promises: you can test a list of products without knowing one enzyme. *If the electrons do not close, then something is missing in your list, and not in nature.*
