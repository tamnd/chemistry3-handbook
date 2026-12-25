---
title: Three Roads of Glucose
---

**Not yet tested by a person.** A program has computed all numbers of this page from the same table. No reader has worked through it yet.

## The question {#sec:nbr-glucose-question}

*How well do thirteen old measurements know the pH where glucose turns slowest?*

You need a pencil, graph paper and a calculator. The table is from the year 1907. C. S. Hudson measured glucose in water and in hydrochloric acid at 24.7 °C, and he took the six rates in weak base from a paper of Osaka, at 25 °C [@hudson1907]. The constants are per minute, with logarithms to the base ten. You only read numbers here. Hydrochloric acid burns the skin [@pubchem2026], and nobody needs it for this page.

::: lab lab:nbr-glucose-roads (Three constants from thirteen points) {kind=data data=hudson-1907}

| Helper | Concentration, mol/L | $k$, per minute |
| --- | --- | --- |
| OH⁻ | 2.2 × 10⁻⁶ | 0.0326 |
| OH⁻ | 3.3 × 10⁻⁶ | 0.0382 |
| OH⁻ | 3.1 × 10⁻⁶ | 0.0446 |
| OH⁻ | 4.4 × 10⁻⁶ | 0.0494 |
| OH⁻ | 5.5 × 10⁻⁶ | 0.0640 |
| OH⁻ | 6.6 × 10⁻⁶ | 0.0705 |
| pure water | | 0.0106 |
| H⁺ | 0.001 | 0.0098 |
| H⁺ | 0.005 | 0.0112 |
| H⁺ | 0.01 | 0.0121 |
| H⁺ | 0.03 | 0.0169 |
| H⁺ | 0.06 | 0.0253 |
| H⁺ | 0.1 | 0.0354 |

**1. The acid road.** Draw $k$ against $[\mathrm{H}^+]$ for the six rows with acid. Lay a straight line through them. Its slope is $k_{\mathrm{H}^+}$, and where it meets the axis you read $k_0$.

**2. The base road.** Draw a second graph for the six rows with base, with its own scale. You get $k_{\mathrm{OH}^-}$, and a *second* $k_0$.

**3. The same place twice.** Both lines should meet the axis at one height. Do they? Which of the two values do you trust more, and why?

**4. The slowest pH.** Put your constants into @eq:nbr-slowest, with $K_\mathrm{w} = 1.0 \times 10^{-14}$.

**5. How sure?** Lay the steepest line and the flattest line that you would still accept through the base points. How far does your pH move?

**6. Pure water.** The row with pure water was in neither graph. Foretell its rate at pH 7 from your three constants, and compare.

**7. The hidden road.** The weak base in the rows of Osaka is more than a source of OH⁻. What else could it do, and which test would show it? Can you do the test with this table?

:::

## Compare {#sec:nbr-glucose-compare}

- *Acid.* The best line has the slope $0.258 \pm 0.003$ L/(mol min) and the start $0.0096 \pm 0.0002$ per minute, from six points.
- *Base.* The slope is $8800 \pm 900$ L/(mol min) and the start $0.013 \pm 0.004$ per minute, from six points.
- *The same place.* The two starts agree within their errors. The acid line knows it twenty times better, for one of its points is almost at zero. Hudson fixed $k_0$ and got 9750 for the base. With 0.0096 fixed, our fit gives 9500.
- *The slowest pH.* $\tfrac12(14.00 + \lg(0.258/8800)) = 4.73$, and 4.71 with Hudson's constant.
- *How sure?* An error of 10 percent in the slope moves the pH by $\tfrac12 \lg 1.1 = 0.02$. So the *formula* gives a sharp number even from poor points. But the rate stays within 1 percent of its lowest value from pH 3.4 to pH 5.9. The place is well known, and it is of little use.
- *Pure water.* At pH 7 you get $0.0096 + 0.0009 = 0.0105$, and the table has 0.0106.
- *The hidden road.* The base could take a proton by itself, with a term $k_\mathrm{B}[\mathrm{B}]$. The test is Section 2: one pH, more and more buffer. The table does not give the amount of the base, so it cannot answer. You may write "agrees with three roads", and you may not write "there are only three roads".

**What can you conclude?** Three roads describe thirteen points within about 10 percent for most rows and up to 13 percent for one. That a law fits is a reason to use it. That a road is missing in the law is no reason to believe that it is missing in the flask.
