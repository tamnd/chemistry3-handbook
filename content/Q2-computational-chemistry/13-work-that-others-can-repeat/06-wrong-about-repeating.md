---
title: What people get wrong about repeating
---

Two wrong ideas have had their box already: that fifteen programs cannot all be wrong (@mis:aga-agree-right), and that a good paragraph is enough (@mis:aga-paragraph-enough). Here are two more. After them we ask how far you can trust a number that others have repeated.

## The same again {#sec:aga-same-again}

::: misconception mis:aga-repeatable-right (What comes out each time is right)
"I ran it ten times, and it was the same ten times. So it is right." At a balance this thought has some sense. A hand shakes and air moves, so ten equal readings show at least that these are small. A program has no hand that shakes. With the same input it goes the same way again, with every mistake in it, and the tenth run tells you what the first one told you. In @sec:aga-agreement-truth even fifteen *different* programs repeat one error. F3 has two words for the two things, precision and trueness (@def:tru-precision, @def:tru-trueness). We expect the idea from everybody who comes from the laboratory to the computer. We found no study that asked about it for computed work.
:::

::: figure fig:aga-stamp {fig=q2-13-error-repeatable-is-right width=1}
A stamp that lost its last letter. Nobody can say that it does not repeat well.
:::

So is it useless to run a thing again? No. If the second run is *not* the same, you have found something loose, and you found it cheaply. Repeating can show that a study is broken. It cannot show that the study is right.

::: misconception mis:aga-ten-decimals (Ten decimals in the output are ten decimals of truth)
"The program prints −323.4567812342, and it would not print the last digits if they meant nothing." But a program prints as many digits as somebody told it to print. The last ones change with the number of threads. The ones in the middle change with the grid and the rule for stopping. The first ones after the point change with the basis and the functional. @sec:aga-how-many puts numbers to two of them. We expect this idea from everybody who has used a pocket calculator. We found no study about it.
:::

## How far to trust it {#sec:aga-trust}

What does each kind of agreement give you? These are the numbers of this chapter, from the closest to the widest.

- **Three programs, one molecule, one method.** Water with B3LYP is the same to six decimals of a hartree, or 0.0006 kJ/mol (@sec:aga-two-versions). The programs are not your problem.
- **Fifteen programs, 71 crystals, one functional.** In the middle two of them are 1.2 meV apart for each atom, about 0.1 kJ/mol. One old program is five times as far away from all others.
- **One word, two functionals.** The two B3LYPs are 97 kJ/mol apart for water. No accuracy of a program saves you from that. A line with the version does.
- **A repeated answer against nature.** For silver all fifteen are 5 to 7 percent too large (@sec:aga-agreement-truth). For a gap between two shapes a good method still has an error of some kJ/mol, and one kilojoule moves the share of shape I by ten in 100 (@ex:aga-one-kilojoule).

So there are two bars. The small one says how well a stranger will hit *your number*. The large one says how well your number hits *nature*. In this chapter the first one was made small with files and versions. It never makes the second one smaller. If you print only one of the two, print the large one, and write what it holds.
