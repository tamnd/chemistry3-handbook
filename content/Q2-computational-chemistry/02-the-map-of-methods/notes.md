---
title: Notes
---

## Sources and numbers

All energies, errors and times of this chapter are from our own runs with PySCF 2.15.1 [@sun2026]. They lie in the folders `water-ladder`, `water-map`, `methods-15`, `alkane-shapes`, `chain-times` and `small-pairs` of Q2, each with the program that made them. The exact energy of water for 13 functions is from the folder `bonds-hf` of Q1. The times are processor times on a shared server.

The structures and the reference energies of the fifteen reactions are from the set W4-11 [@karton2011], and those of the shapes of alkanes from the set ACONF. We took both from the collection GMTKN55 [@goerigk2017]. We opened the abstract of the paper of 2017 and only the title of the paper of 2011. From W4-11 we took the eighteen molecules that stand in our reactions.

The paper of Bursch and others was read in large part [@bursch2022], the one of Liang and Head-Gordon in part [@liang2025]. Of the papers on B3LYP/6-31G* [@kruse2012], GFN2-xTB [@bannwarth2019], ωB97X-V [@mardirossian2014], D4 [@caldeweyher2019] and of Becke's paper of 1993 [@becke1993] we read the abstracts. The constants of B3LYP and the words about the exact functional are from Wikipedia [@wikipediahybrid2026; @wikipediadft2026].

The seller and his shop are invented, and so are the problems that say so.

## History

::: note {for=history}
Becke's paper of 1993 has five pages, and its mixture has three constants [@becke1993]. The recipe that programs call B3LYP has other pieces in the same mixture, and a paper of 1994 is usually cited for it [@stephens1994]. PBE is from 1996 [@perdew1996], and the ladder of functionals is from the papers of a conference, printed in 2001 [@perdew2001].
:::

## For teachers

::: note {for=teachers}
The activity of @lab:lev-cards-on-the-map works without a computer. Let two groups pay for the same five orders and then compare their choices, not their sums. The fifth order is meant to fail. No class has tried it yet.

@sec:lev-rounds can be split: half of the class follows the program with a pencil for one entry of the matrix, the other half reads the printed rounds and draws @fig:lev-rounds on logarithmic paper.
:::

## One open question

Is there a functional for everything? The tests say that the best one depends on the question, and that a functional that is good for energies may be poor for other properties [@liang2025]. One can fit more constants, or add more conditions, or let a neural network learn the rule from good densities. Which of these ways leads to the exact rule, and whether any of them does, nobody knows.

## Where to read on

- Chapter 3 goes along the other direction of the map: the sets.
- Chapter 5 tests methods for a pass, and Chapter 7 uses gates for shapes.
- Chapter 12 makes a test like ours in a larger way.
- Q3 is about the wave function road, Q4 about the density road, and Q7 about the far pull.
