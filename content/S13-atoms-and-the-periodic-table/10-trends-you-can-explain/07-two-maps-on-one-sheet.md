---
title: Two maps on one sheet
---

**Not yet tested by a person.** A small program made the graph and the products. No person has drawn the sheet by hand yet.

## The question

Small atoms hold their electrons better. This is a sentence with two numbers in it, a size and a price. Is it a rough saying, or is there a number behind it? You have 26 elements to find out.

Before you begin, sketch what you expect. The radius goes to the right, and the price goes up. Do the points lie on a straight line, on a curve, or in a cloud?

::: lab lab:tre-two-maps (Small and dear) {kind=data data=covalent-radii materials=none}

The lab takes about an hour. You need a sheet of squared paper, a pencil and a calculator. The radii are from a list of 2008 [@cordero2008], and the first prices are from the list of 1958 [@moore1958]. The elements are those of the main groups from lithium to strontium.

| | Radius, pm | Price | Product | | Radius, pm | Price | Product |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Li | 128 | \qty{5.39}{eV} | | S | 105 | \qty{10.4}{eV} | |
| Be | 96 | \qty{9.32}{eV} | | Cl | 102 | \qty{13.0}{eV} | |
| B | 84 | \qty{8.30}{eV} | | Ar | 106 | \qty{15.8}{eV} | |
| C | 76 | \qty{11.3}{eV} | | K | 203 | \qty{4.34}{eV} | |
| N | 71 | \qty{14.5}{eV} | | Ca | 176 | \qty{6.11}{eV} | |
| O | 66 | \qty{13.6}{eV} | | Ga | 122 | \qty{6.00}{eV} | |
| F | 57 | \qty{17.4}{eV} | | Ge | 120 | \qty{7.88}{eV} | |
| Ne | 58 | \qty{21.6}{eV} | | As | 119 | \qty{9.81}{eV} | |
| Na | 166 | \qty{5.14}{eV} | | Se | 120 | \qty{9.75}{eV} | |
| Mg | 141 | \qty{7.65}{eV} | | Br | 120 | \qty{11.8}{eV} | |
| Al | 121 | \qty{5.99}{eV} | | Kr | 116 | \qty{14.0}{eV} | |
| Si | 111 | \qty{8.15}{eV} | | Rb | 220 | \qty{4.18}{eV} | |
| P | 107 | \qty{10.5}{eV} | | Sr | 195 | \qty{5.69}{eV} | |

1. Draw the two axes, the radius from 0 to 230 pm and the price from 0 to 23 eV. Put in the 26 points, and write the symbol beside each.
2. Look at the form. If one atom has twice the radius of another one, what has happened to the price?
3. Multiply the two numbers of each element. Write the product into the table, as a whole number.
4. Compute the mean of the 26 products.
5. Find the three elements whose products lie farthest from the mean. Think of a reason for one of them.

:::

## Compare

Finish your own sheet before you look at @fig:tre-lab-two-maps.

::: figure fig:tre-lab-two-maps {fig=s13-10-lab-two-maps width=1}
The 26 elements. On the curve the radius times the price is 1040. The three open circles lie farthest from it.
:::

- **The form.** The points follow a curve and no straight line. It falls fast at the left and slowly at the right. Twice the radius means about half the price.
- **The number.** The products lie between 690 and 1675, and their mean is about 1040. So you can make a guess for any atom of the main groups: divide 1040 by its radius in picometres, and you have its price in electronvolts. For selenium that gives $1040/120 = 8.67$, and measured are 9.75.
- **The three farthest.** They are argon with 1675, krypton with 1624 and bromine with 1416. All three stand at the end of a row or next to it, and all three are too dear for their size.
- **A reason.** Go along row 3 from sodium to argon. The radius falls from 166 to \qty{106}{pm}, by a factor of 1.57. The price rises from 5.14 to \qty{15.8}{eV}, by a factor of 3.07. So the price gains more from the growing plus than the size does. The product climbs along each row, and at the end of the row it is the largest.

Is the size of argon to blame? It is hardly known, as you saw in @sec:tre-a-map-of-sizes. But its bar is only 10 pm long to each side. That can change the product by a tenth, and argon is too high by more than a half. So no, the reason must be another one.

Did you choose lithium or boron as one of your three? Their products are 690 and 697, and that is too low by a third. The mean divided by 690 is 1.51, and 1416 divided by the mean is 1.36. So with quotients lithium is farther away than bromine. "Farthest" is a word that you have to define before you use it.

## Change one thing

- Take only the metals of the table. Is the product more alike among them?
- Foretell the price of caesium from its radius, \qty{244}{pm}. @fig:tre-price-map shows how good the guess is.
