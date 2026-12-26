---
title: Nine Ions on One Line
---

Nine rate constants lie before you, in no good order. With a pencil you turn them into times and heights, and then you play judge. Is it the charge that decides, or the electrons?

## The question {#sec:exg-nine-question}

*Which counts more for the time that a water molecule stays: the charge of the ion, or the number of its d electrons?*

Write a prediction before you compute. The charge / the electrons (strike out one) will be worth more, namely about ______ powers of ten.

::: lab lab:exg-fifteen-powers (Nine ions on one line) {kind=data data=water-exchange}

The lab takes about 45 minutes. You need paper, a pencil and a ruler. A calculator helps. **Not yet tested by a person.** Nothing is mixed: the lines are numbers on paper.

The constants are for one water molecule at 25 °C, from [@mejiarodriguez2023], and that of vanadium(II) from its mean stay in [@helmmerbach2019].

| Ion | d electrons | $k$ in s⁻¹ | $\log k$ |
| --- | --- | --- | --- |
| $\ce{Co^2+}$ | 7 | 3.2 × 10⁶ | 6.51 |
| $\ce{Cr^3+}$ | 3 | 2.4 × 10⁻⁶ | −5.62 |
| $\ce{Cu^2+}$ | 9 | 5.7 × 10⁹ | 9.76 |
| $\ce{Fe^2+}$ | 6 | 4.4 × 10⁶ | 6.64 |
| $\ce{Fe^3+}$ | 5 | 1.6 × 10² | 2.20 |
| $\ce{Mn^2+}$ | 5 | 2.1 × 10⁷ | 7.32 |
| $\ce{Ni^2+}$ | 8 | 3.2 × 10⁴ | 4.51 |
| $\ce{V^2+}$ | 3 | 9.1 × 10¹ | 1.96 |
| $\ce{V^3+}$ | 2 | 5.0 × 10² | 2.70 |

**Step 1.** Compute the mean stay $\tau = 1/k$ for each ion, and choose a good unit: ns, µs, ms or days.

**Step 2.** Mark each ion on the line of the sheet. Where on the line is the largest empty space?

::: figure fig:exg-sheet {fig=i2-12-sheet-fifteen-powers width=1}
The sheet for Steps 2 and 3. Above, a line in powers of ten. Below, four empty boxes for the four ions of Step 3.
:::

**Step 3.** Four ions make a square: Mn²⁺, Fe³⁺, V²⁺ and Cr³⁺. Two have the charge 2+ and two the charge 3+. Two have five d electrons and two have three. Write $\log k$ into the four boxes.

**Step 4.** Now read the square. By how many powers of ten does the exchange get slower when the charge goes from 2+ to 3+ and the number of electrons stays? There are two answers. By how many when the electrons go from five to three and the charge stays? Two answers again.

**Step 5.** Compute the height of the barrier for the first and for the last ion on your line: $73.0 - 5.71\,\log k$ in kJ/mol.

**Step 6.** Foretell. Ruthenium(II) has six d electrons with low spin, iron(II) has six with high spin. Which one keeps its water longer, and is the difference nearer to 10 or to a million or more?

:::

Do not look at @sec:exg-nine-compare before Step 6.

## Compare {#sec:exg-nine-compare}

*The times.* In order: Cu²⁺ 0.18 ns, Mn²⁺ 48 ns, Fe²⁺ 0.23 µs, Co²⁺ 0.31 µs, Ni²⁺ 31 µs, V³⁺ 2.0 ms, Fe³⁺ 6.3 ms, V²⁺ 11 ms, Cr³⁺ 4.8 days. The largest hole is between V²⁺ and Cr³⁺, seven and a half powers of ten.

*The square.*

| | five d electrons | three d electrons | slower by |
| --- | --- | --- | --- |
| charge 2+ | Mn²⁺, 7.32 | V²⁺, 1.96 | 5.4 |
| charge 3+ | Fe³⁺, 2.20 | Cr³⁺, −5.62 | 7.8 |
| slower by | 5.1 | 7.6 | |

*The verdict.* A draw. One charge more is worth 5 to 8 powers of ten, and so is the step from five electrons to three. Each of the two makes the other larger. Chromium(III) is so slow because it has *both*.

*The barriers.* $73.0 - 5.71 \times 9.76 = 17.3$ and $73.0 + 5.71 \times 5.62 = 105.1$ kJ/mol.

*Ruthenium.* It keeps its water about eight powers of ten longer than iron(II) does [@helmmerbach2019]. The low spin leaves the upper shelf empty, and all three lower orbitals are taken.

*How sure is it?* A constant that two laboratories measure can differ by a factor of two (@ex:exg-chromium-waits). That is 0.3 on the scale of $\log k$. The steps of the square are 5 to 8. The verdict does not hang on the digits.

## Change one thing {#sec:exg-nine-change}

Make another square with Fe²⁺, Fe³⁺, V²⁺ and V³⁺. Here the ions in a line are the same metal. For iron one charge more makes the exchange 4.4 powers slower. For vanadium it makes it *faster*, by 0.7. What is different? (When iron(II) becomes iron(III), one of two electrons in a lower orbital goes, and the ion has a single electron in each orbital, below and above. When vanadium(II) becomes vanadium(III), the third electron goes, and a place below falls empty. The door is open.)

**What can you conclude?** That charge and electrons both count, each by powers of ten. What you cannot conclude is *why*, because a table of numbers has no reasons in it. And four ions are few for a verdict.
