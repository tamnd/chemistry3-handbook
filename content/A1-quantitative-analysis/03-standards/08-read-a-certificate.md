---
title: Read a Certificate
---

## Two salts, two papers {#sec:std-papers-question}

You have a pencil, a calculator and two certificates of NIST. You touch no substance. One question leads you: *when I weigh one of these salts, what limits my result, the salt or the balance?*

::: lab lab:std-read-a-certificate (Read a certificate) {kind=data data=srm-certificates}

Here is a part of what the two papers say [@srm84l; @srm136f].

| | SRM 84L | SRM 136f |
| --- | --- | --- |
| Salt | potassium hydrogen phthalate | potassium dichromate |
| Certified value | 99.9934 % | 99.9954 % |
| Expanded uncertainty | 0.0076 % | 0.0044 % |
| Factor $k$ | 2.04 | 2.00 |
| Portion | more than 300 mg | 250 mg or more |
| Drying | ground, 2 h at 120 °C | 2 h at 110 °C |
| Date of issue | 5 February 2024 | 23 January 2023 |
| Valid until | 1 April 2029 | 1 February 2028 |

The second salt is poisonous and can cause cancer [@pubchem2026]. You meet it here only as numbers.

1. *Take the factor back.* Compute the standard uncertainty of each value, in percent and in milligrams for one gram of salt.
2. *The smallest portion.* You weigh the smallest portion that each paper allows, on a balance with a standard uncertainty of 0.15 mg for a weighing by difference. How large is the relative uncertainty of the mass? By which factor is it larger than that of the salt?
3. *Who wins?* Combine the two for each salt. By how much would the result be better if the salt were perfect?
4. *Turn it round.* From which mass on is the balance as good as the salt? Would you weigh so much for one titration?
5. *The calendar.* Today is the day on your calendar. Which of the two papers still speaks?
6. *A missing line.* A friend copied the first column of the table for the notebook and left out one line. With this salt each base looked up to 0.05 percent stronger than it was. Which line was it?

:::

## Compare {#sec:std-papers-compare}

**The factor.** 0.0037 percent for the phthalate and 0.0022 percent for the dichromate. In one gram of salt these are 0.037 mg and 0.022 mg. No balance that shows 0.1 mg sees this.

**The smallest portion.** For 300 mg the mass is uncertain by 0.050 percent, 13 times as much as the salt. For 250 mg it is 0.060 percent, 27 times as much.

**Who wins?** For the phthalate $\sqrt{0.050^2 + 0.0037^2} = 0.0501$ percent, and with a perfect salt 0.0500. For the dichromate the two numbers cannot be told apart. So the balance limits the result, and the salt does not. This is what a standard should be: something that you can forget after you have read its paper.

**Turned round.** For the phthalate $0.15 \text{ mg}/0.000037 = 4.0$ g, and for the dichromate 6.8 g. For one titration of 25 mL nobody weighs so much. But there is another way. Somebody can dissolve 5 g in a weighed kilogram of water and take weighed portions from it. Then the one large weighing serves for ten titrations.

**The calendar.** We wrote this in December 2026, and both spoke. When you read it, one or both may be silent.

**The missing line.** The drying, with its word *ground*. Crystals that were dried but not ground gave 99.94 to 99.99 percent, so up to 0.05 percent less than the value. Less acid in the portion needs less base, and whoever does not know it thinks that the base is strong.

## Change one thing {#sec:std-papers-change}

Take the sodium chloride of SRM 919b into the table: 99.835 percent, expanded uncertainty 0.020 percent with the factor 2, and portions of 170 mg or more [@srm919b]. Do tasks 1 to 4 again. The smallest portion of this salt is the lightest of the three, and its uncertainty is the largest. Who limits the result now, and by which factor?
