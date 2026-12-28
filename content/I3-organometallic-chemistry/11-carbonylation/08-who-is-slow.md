---
title: Who Is Slow?
---

Two reactors, eight runs each. The amounts that were changed are the same in both. In one the metal is rhodium, in the other it is iridium. You know what the wheel looks like. Now let the numbers say where it is stuck.

## The question {#sec:cbn-runs-question}

*Which species holds the metal in each reactor, and which reactor is helped by something that takes iodide?*

The runs are *computed, not measured*. A program took the two laws of this chapter, chose its numbers, and put small errors on the results. All amounts are multiples of those in run 1. Each reactor has its own first run, so the tables do *not* say which metal is faster.

:::: lab lab:cbn-who-is-slow (Two reactors, eight runs each) {kind=data data=carbonylation-runs}

| Run | Metal | Iodomethane | Carbon monoxide | Free iodide | Helper | Rate with rhodium | Rate with iridium |
| ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 1 | 1 | 1 | 1 | 1 | no | 1.01 | 0.99 |
| 2 | 2 | 1 | 1 | 1 | no | 2.02 | 2.00 |
| 3 | 1 | 2 | 1 | 1 | no | 2.06 | 1.03 |
| 4 | 1 | 1 | 2 | 1 | no | 1.03 | 1.92 |
| 5 | 1 | 1 | 1 | 2 | no | 1.01 | 0.56 |
| 6 | 1 | 1 | 1 | 4 | no | 0.95 | 0.35 |
| 7 | 1 | 1 | 1 | 1 | yes | 0.99 | 1.87 |
| 8 | 1 | 2 | 4 | 2 | no | 2.00 | 1.87 |

Table: Computed runs. The helper is a complex that takes up one half of the free iodide.

1. Compute the four orders for rhodium from runs 2 to 5. If the rate goes up by the factor $f$ when the amount doubles, the order is $\ln f/\ln 2$.
2. Do the same for iridium.
3. Round each order to a whole number. Which one had to be rounded most?
4. Say for each metal what has to come to the waiting species and what has to leave it. Write down the formula of the species that waits.
5. For iridium, compute the order in iodide once more from runs 5 and 6 only. Is it the same as from runs 1 and 5?
6. Look at run 7. What does the helper do in each reactor? Compare it with run 4.
7. Cover the last line. Foretell run 8 for both metals from your orders. Then look.
8. The rate with iridium follows $(1 + 700x)/(1 + x)$, where $x$ is the ratio of the complex with three carbon monoxide to the one that waits. Suppose that $x = 0.01$ in run 1. How large is the share of the acid that comes from the rare one?

::::

## Compare {#sec:cbn-runs-compare}

| Changed | Rhodium: factor | Order | Iridium: factor | Order |
| --- | ---: | ---: | ---: | ---: |
| metal × 2 | 2.00 | 1.00 | 2.02 | 1.01 |
| iodomethane × 2 | 2.04 | 1.03 | 1.04 | 0.06 |
| carbon monoxide × 2 | 1.02 | 0.03 | 1.94 | 0.96 |
| free iodide × 2 | 1.00 | 0.00 | 0.57 | −0.82 |

*Rhodium.* One iodomethane has to come, and nothing has to leave. The square $\ce{[Rh(CO)2I2]^-}$ waits.

*Iridium.* A carbon monoxide has to come, and an iodide has to leave. Iodomethane is on the metal already. So $\ce{[CH3Ir(CO)2I3]^-}$ waits.

*The order that is not whole.* From runs 1 and 5 the order in iodide is −0.82. From runs 5 and 6 it is $\ln(0.35/0.56)/\ln 2 = -0.68$. The more iodide there is, the less it matters. Why? The complex that waits can also move its methyl by itself, slowly, and this way needs no loss of iodide. When iodide has pushed the rare complex back, the slow way is what is left.

*The helper.* With rhodium it does nothing. With iridium it brings the factor 1.89. That is the same as twice the carbon monoxide, because both make the quotient of carbon monoxide and iodide twice as large.

*Run 8.* For rhodium only iodomethane counts, and the rate should be 2. For iridium four times the carbon monoxide and twice the iodide make the quotient twice as large, so the rate should be that of run 4. The program without errors gives 2.00 and 1.86.

*The share.* The rare complex gives $700 \times 0.01 = 7$ parts and the other one gives 1. So $7/8 = 88$ percent of the acid comes from one iridium atom in a hundred.

*How sure is it?* The errors have a width of 2 percent. An order from two such rates has an error of about 0.04, because the errors of the two add to $\sqrt 2 \times 2 = 2.8$ percent, and $0.028/\ln 2 = 0.04$. So 0.06 for iodomethane is as good as zero. And −0.82 is *not* as good as −1.

## Change one thing {#sec:cbn-runs-change}

Somebody builds a third reactor. There the acetyl complex $\ce{[(CH3CO)M(CO)I3]^-}$ waits, because hardly any carbon monoxide gets into the liquid. Which numbers would runs 2 to 7 have?

(2, 1, 2, 1, 1 and 1. The order in carbon monoxide is one, as with iridium, but iodide does not matter. So the runs with iodide tell the two apart. This is the right end of the rhodium wheel: when there is far too little carbon monoxide, @eq:cbn-rate stops, and the third step is the slow one.)
