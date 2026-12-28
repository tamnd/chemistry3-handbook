---
title: Summary
---

A computed number has a place on a map with two directions: how the electrons feel each other, and out of which functions the orbitals are made (@fig:lev-summary).

::: figure fig:lev-summary {fig=q2-02-summary-map width=1}
The map with six places: where they lie, what a molecule of twice the size costs, how far they were wrong, and what they are good for.
:::

- *The name.* Method, slash, set. Two slashes mean "at the structure of" (@def:lev-level).
- *One determinant.* HF goes round until nothing changes, 15 rounds for water in the smallest set (@ex:lev-water-rounds). It misses how electrons keep apart.
- *Fitted constants.* A semiempirical method leaves out most integrals. It is cheap, and safe only near the molecules of its fit (@def:lev-semiempirical).
- *The wave function road.* MP2 adds the square of the tie over the gap for each lifted pair (@eq:lev-small-tie). CCSD lets the lifts know of each other, and "(T)" adds the triples by a formula at the end.
- *The density road.* A functional turns the density into an energy (@def:lev-functional). The exact one exists, and nobody knows it. A hybrid takes a share of the exchange from HF.
- *The far pull.* HF, LDA, PBE and B3LYP do not have it in their recipe. A correction like D4 adds it for almost no time.
- *The price.* Time grows as $K^p$, with $p$ near 3, 4, 5 and 7 (@law:lev-scaling). Twice the size costs 8, 16, 32 or 128 times the time.
- *The errors.* For our fifteen reactions the mean size goes from 8.5 kJ/mol for MP2/cc-pVTZ to 135 for HF/STO-3G. A dear method in a small set is worse than a cheaper one in a good set. Reactions with oxygen gas are the bad case.
- *The choice.* First the question, then the method. The same for all sides of a difference (@law:lev-same-for-both).
- *The limit.* All these methods begin with one determinant. For a bond that is pulled far apart and for many metals this start is wrong (@law:lev-one-determinant).

## The formulas and their limits

| Formula | Number | It holds when |
| --- | --- | --- |
| $E \approx E_1 - K_{12}^2/(E_2 - E_1)$ | @eq:lev-small-tie | the tie is small against the gap |
| $t = c\,K^p$ | @eq:lev-scaling | large molecules, one method, one kind of set, enough memory |
| $P(P+1)/2$ with $P = K(K+1)/2$ | @ex:lev-integrals | all different pushes of $K$ functions, none skipped |
