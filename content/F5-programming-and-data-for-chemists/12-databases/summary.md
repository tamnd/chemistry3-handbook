---
title: Summary
---

::: figure fig:dbs-summary {fig=f5-12-summary-databases width=1}
The way of one record: from the claim of a person to a line in your table, with the place in the chapter where each step is made.
:::

1. *A record is a claim.* Somebody measured, somebody typed, somebody copied. A number without its unit, its condition and its source is only half a record (@def:dbs-record).
2. *A check digit hears slips of the fingers.* It says that something is wrong and not what. It does not know if the number belongs to this jar (@alg:dbs-check-digit, @mis:dbs-in-the-database).
3. *An answer has three digits in front.* Read them before you read the text. And read the text too, because an apology can come with a 200 (@sec:dbs-page).
4. *Ask as a guest.* Store first, rules second, one question, a pause, an honest name. After a no, stop (@alg:dbs-ask).
5. *Test with something you know.* The density from the cell says at once if a crystal has the wrong number of molecules (@law:dbs-density).
6. *If two numbers disagree,* ask for the unit, the sign, the temperature and the form. If two agree, ask whether they are two (@mis:dbs-two-is-proof).
7. *Join by a key and count the losses* (@alg:dbs-merge).

You may forget the words for the network in a year, because they change. The questions stay. Who says so? Can I check it? What would I have seen if it were wrong?

## Formulas

| Formula | What it is good for | When it fails |
| ------------------------ | ------------------------ | ------------------------ |
| $\rho = Z M / (N_\mathrm{A} V)$ | test a crystal record with a balance | for a crystal with empty places or with foreign atoms in it |
| $c = \left(\sum_i i\, d_i\right) \bmod 10$ | the check digit $c$ from the digits $d_i$, counted from the right | when two slips cancel, or when a difference of 5 meets an even place |
| $n = t / (t_\mathrm{a} + t_\mathrm{p})$ | questions in the time $t$, with $t_\mathrm{a}$ for an answer and $t_\mathrm{p}$ for the pause | when the program does not wait for its answers |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------- | ------------ |
| $Z$ | units of the formula in one cell of a crystal | @sec:dbs-density |
| $V$ | volume of the cell, Å³ | @sec:dbs-density |
| $\rho$ | density, g/cm³ | @sec:dbs-density |
| $M$ | molar mass, g/mol | @sec:dbs-density |
| $N_\mathrm{A}$ | the Avogadro constant, 1/mol | @sec:dbs-density |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. Which seven things stand around a number in a good record? (@sec:dbs-fields)
2. Why are the digits multiplied by their places? (@sec:dbs-check-digit)
3. A program gets 301, 404 and 429. What does it do each time? (@sec:dbs-status)
4. Where does a polite program look before it asks? (@sec:dbs-store)
5. What does the density of the cell see, and what does it not see? (@sec:dbs-density)
6. When do two databases count as one witness? (@sec:dbs-witness)
