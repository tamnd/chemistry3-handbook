---
title: Notes
---

## Sources and numbers

The energies of the shop, of the map of water, of the two neon atoms and of the two shapes of butane are from CCCBDB, a database of NIST [@cccbdbenergy2022]. We copied them from its pages on 28 December 2026, and we computed the errors from them. They lie in the folder `many-levels` of Q2, with the program that made the tables. On these pages 6-31G* has 19 functions for water, with six functions of the kind d. Our own programs use five and have 18.

Our own runs are these. The rounds for water and the times of HF for water are in the folder `water-ladder`. The lifts for water and hydrogen in STO-3G are in `few-lifts`; its program needs only the standard library of Python. The times of the chains are in `small-field`. The runs of HF for water and of B3LYP for the chains used the program PySCF [@sun2026]. The energy of water with all determinants for 13 functions is from the folder `bonds-hf` of Q1. All times are from a server with other work on it, and they show the order of size and no more.

The reference energies of the fifteen reactions are from the set W4-11 [@karton2011], and that of the gap of butane is from the set ACONF. We took both from the collection GMTKN55 [@goerigk2017]. We opened the abstract of the paper of 2017 and only the title of the paper of 2011. From W4-11 we took the eighteen molecules that stand in our reactions.

The paper of Bursch and others was read in large part [@bursch2022], the one of Liang and Head-Gordon in part [@liang2025]. Of the papers on B3LYP/6-31G* [@kruse2012], GFN2-xTB [@bannwarth2019], ωB97X-V [@mardirossian2014], ωB97X-D [@chai2008], D4 [@caldeweyher2019] and of Becke's paper of 1993 [@becke1993] we read the abstracts. The constants of B3LYP and the words about the exact functional are from Wikipedia [@wikipediahybrid2026; @wikipediadft2026].

The seller and his shop are invented, and so are the times on the cards of @lab:lev-cards-on-the-map and the problems that say so.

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
