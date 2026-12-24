---
title: Sixteen buffers from 1943
---

In this lab the program meets numbers that somebody measured. You need no glass and no water. If you have no computer, use the output below, and do steps 1, 2 and 5 with a pencil.

## The question {#sec:eqc-data-lab}

In 1943 Roger Bates and S. F. Acree mixed two phosphates in many amounts and measured the pH with a cell of hydrogen and silver [@bates1943]. Sixteen of their mixtures, A1 to A16, have nearly equal parts: $m_1$ of $\ce{NaH2PO4}$, as much $\ce{NaCl}$, and $m_2$ of $\ce{Na2HPO4}$. They run from thick to thin. The numbers are in `data/P2/phosphate-buffers-nbs/extract/table-8.csv`. The amounts are in mol for each kilogram of water, and we take them for mol/L.

By our table all 16 should have a pH near 7.2 (@ex:eqc-phosphate). Did they?

:::: lab lab:eqc-phosphate-buffers (Sixteen buffers) {kind=data data=phosphate-buffers-nbs}

**Your work.**

1. **Write the recipe.** Solution A1 has $m_1 = 0.09079$ and $m_2 = 0.08961$. How much $\ce{Na+}$, $\ce{Cl-}$, $\ce{H2PO4-}$ and $\ce{HPO4^{2-}}$ is in it? What are the totals of $\ce{H+}$ and $\ce{PO4^{3-}}$?
2. **Compute one pH by hand.** Use the constant 7.207 and the ratio of the two phosphates, and forget the salt.
3. **Let the program do all 16.** Run `go run ./F5/cmd/09-buffers`, or read the output below. Compare the first two columns. How far is it off for A1, and how far for A16?
4. **Draw.** Put the miss, computed minus measured, against the ionic strength in the last column. Do it for the pH without salt and for the pH with salt.
5. **Explain the sign.** Two ions share the $\ce{H+}$ here, one with the charge $-1$ and one with $-2$. Which of the two gains more from the salt around it? In which direction must the pH go?
6. **Find the limit.** Up to which ionic strength is the pH with salt right within 0.02? Up to which within 0.05?
7. **Search for another culprit.** Could a wrong constant explain what is left? Think of A16 and of A1 at the same time.

::::

```text
$ go run ./F5/cmd/09-buffers
name  measured  no salt  with salt  strength
A1       6.634    7.201      6.794    0.4504
A2       6.666    7.201      6.793    0.3642
A3       6.711    7.201      6.802    0.2732
A4       6.766    7.201      6.827    0.1849
A5       6.793    7.201      6.844    0.1497
A6       6.921    7.201      6.941    0.0520
A7       6.633    7.199      6.792    0.4490
A8       6.662    7.199      6.791    0.3697
A9       6.717    7.199      6.803    0.2571
A10      6.769    7.199      6.828    0.1777
A11      6.854    7.199      6.887    0.0913
A12      6.879    7.199      6.906    0.0746
A13      6.923    7.199      6.943    0.0502
A14      6.940    7.199      6.957    0.0425
A15      6.974    7.199      6.989    0.0296
A16      7.003    7.199      7.016    0.0208
```

::: figure fig:eqc-lab-table {fig=f5-09-lab-buffer-table width=1}
Four of the sixteen buffers: measured, computed without salt and computed with the rule of Davies. Data: Bates and Acree 1943 [@bates1943].
:::

## What you should find {#sec:eqc-lab-answer}

A1 has $2 m_1 + 2 m_2 = 0.3608$ mol/L of $\ce{Na+}$, 0.0908 of $\ce{Cl-}$ and of $\ce{H2PO4-}$, and 0.0896 of $\ce{HPO4^{2-}}$. The totals are $2 \times 0.09079 + 0.08961 = 0.2712$ for $\ce{H+}$ and 0.1804 for $\ce{PO4^{3-}}$. By hand the pH is $7.207 + \lg(0.08961/0.09079) = 7.201$. This is what the program finds without salt.

The measured pH is 6.634. The difference is 0.57, so the $\ce{H+}$ is off by a factor of nearly four. For the thinnest mixture, A16, it is 0.20. So the pH without salt is wrong in all 16, always in the same direction, and more so when there is more salt. A chance error does not look like this.

With the rule of Davies A16 comes out as 7.016 and measured is 7.003. A12 is off by 0.027 and A1 by 0.16. Within 0.02 the rule is good up to an ionic strength of about 0.05 mol/L, and within 0.05 up to a little below 0.15. The correction has the right direction, because $\ce{HPO4^{2-}}$ has two charges, and the cloud of the salt holds it more strongly than $\ce{H2PO4-}$. So more $\ce{H2PO4-}$ gives its $\ce{H+}$ away, and the pH falls.

And step 7? A wrong constant would move all 16 by the same amount. Our 7.207 is 0.009 above the 7.198 of the paper, and this explains most of the miss of A16. It cannot explain the 0.16 of A1. There the rule itself has come to its end, as @sec:act-three-rules shows for other salts.

**Look at yourself, too.** After step 2 you had 7.20, a good number with a good reason. Would you have doubted it without the measurement? It is wrong by half a unit of pH, and nothing in the calculation looked strange.

**Change one thing.** Let the program mix one part of A1 with nine parts of water. Many people learn that a buffer keeps its pH when it is diluted. With a tenth of each amount and the rule of Davies, the pH goes from 6.79 to 6.95. The solution A14 in the table is nearly this mixture, and it was measured at 6.940. The ratio of the two phosphates did not change. The salt did.
