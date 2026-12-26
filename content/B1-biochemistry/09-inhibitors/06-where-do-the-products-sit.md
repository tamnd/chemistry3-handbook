---
title: Where do the products sit?
---

In Chapter 8 the 29 samples of 1913 told you two numbers, once the products were allowed into the pocket. But who says that the products sit *in the pocket*? They might sit in another place. In this lab two laws stand before the same table. You need an evening, a spreadsheet, and squared paper for the second part. Nobody has tried this page yet, so we cannot say how long it takes.

## Where we are {#sec:inh-lab-start}

You have two laws. In both the products are a brake, with one number $a$ for the two together, and $P$ is the product that has been made.

- *Same seat:* $r = r_\mathrm{max}[\mathrm{S}]\,/\,([\mathrm{S}] + K_\mathrm{M}(1 + aP))$.
- *Another seat:* $r = r_\mathrm{max}[\mathrm{S}]\,/\,\bigl(([\mathrm{S}] + K_\mathrm{M})(1 + aP)\bigr)$.

Added up over a whole run, the first one gives the time of @eq:mmk-integrated. The second one gives, with $L = \ln\bigl([\mathrm{S}]_0/([\mathrm{S}]_0 - P)\bigr)$,
$$ r_\mathrm{max}\,t = P + \tfrac12 aP^2 + K_\mathrm{M}\bigl((1 + a[\mathrm{S}]_0)\,L - aP\bigr). $$ {#eq:inh-integrated-other}

Test this formula before you use it. With $a = 0$ it must be the plain law, and it is.

Before you begin, guess: will the two laws fit the 29 samples equally well?

::: lab lab:inh-two-products (Two seats for two products) {kind=data data=michaelis-menten-1913}

**The samples.** Part one uses the 29 samples that are printed in @lab:mmk-invertase-1913. Part two uses tubes into which a product was put before the start [@johnson2011]. The last column tells how many times faster the tube without the product started.

| Sucrose, mmol/L | Product added, mmol/L | Slowdown |
| ------------ | -------------------- | ------------ |
| 83.3 | glucose 83.3 | 1.18 |
| 83.3 | fructose 83.3 | 1.26 |
| 41.6 | glucose 83.2 | 1.27 |
| 41.6 | fructose 83.2 | 1.43 |
| 41.6 | fructose 83.3 | 1.33 |

**With a spreadsheet.**

1. *Same seat.* Take your sheet from @lab:mmk-invertase-1913, or make a new one with the columns $P$, $T$, $r$ and $m$ as it is told there. Let $K_\mathrm{M}$, $r_\mathrm{max}$ and $a$ go free, and make the sum of the squares as small as you can. Write down the three numbers and the sum.
2. *Another seat.* Copy the sheet. In the copy take $T$ from @eq:inh-integrated-other and $r$ from the second law above. Fit again, from a start at $K_\mathrm{M}$ = 25, $r_\mathrm{max}$ = 1 and $a$ = 0.01.
3. *Compare the sums.* Which law has the smaller one? Is the difference large?
4. *Compare the numbers.* The two laws now disagree about $K_\mathrm{M}$, about $r_\mathrm{max}$ and about $a$. By which factors?

**With paper.**

1. Take 1 away from each slowdown. This is the *excess*. Add the excess of glucose and of fructose at 83.3 mmol/L of sucrose. Do the same at 41.6, with the mean of the two values for fructose.
2. Work out what each law foretells for the two sums. On the same seat the excess is $aP\,K_\mathrm{M}/(K_\mathrm{M} + [\mathrm{S}])$, on another seat it is $aP$. Here $P$ is 83.3 mmol/L. Use the $K_\mathrm{M}$ and the $a$ that belong to each law. If you did not do part one, take 16.4 mmol/L and 0.028 L/mmol for the same seat, and 26.9 and 0.0127 for another seat.
3. Draw a graph with the sucrose along the bottom and the excess upwards. Put in your two measured dots and the two curves.

**Your sentence.** Finish this for a friend: "The products sit \_\_\_\_, and I know it from \_\_\_\_ and not from \_\_\_\_."

:::

## Compare {#sec:inh-lab-compare}

Do your own work first. The program computes the share for each time without a short cut. The spreadsheet does it as you do.

| Law and way | $K_\mathrm{M}$, mmol/L | $r_\mathrm{max}$, mmol/(L min) | $a$, L/mmol | Sum of squares |
| ---------------------- | ------------ | ------------ | ------------ | ------------ |
| same seat, program | 16.4 ± 1.5 | 0.764 ± 0.029 | 0.028 ± 0.006 | 0.0094 |
| same seat, spreadsheet | 17.4 | 0.776 | 0.0279 | 0.0101 |
| another seat, program | 26.9 ± 2.3 | 0.98 ± 0.06 | 0.0127 ± 0.0021 | 0.0087 |
| another seat, spreadsheet | 27.9 | 0.99 | 0.0127 | 0.0091 |

Table: Two laws and the same 29 samples.

- *The runs cannot decide.* The law with the *wrong* seat fits a little better. The difference is less than one part in ten of a small sum, and with 29 samples this means nothing. Each law bends its three numbers until it lies on the dots.
- *Why not?* In these runs the product always comes at the cost of the sugar. When there is much product there is little sugar. So the runs never show the case that would part the laws: much product *and* much sugar.
- *The added product decides.* The measured sums are 0.44 and 0.65. The same seat foretells 0.39 and 0.66. Another seat foretells 1.06 both times. That is wrong by more than a factor of two at 83.3 mmol/L, far more than a ruler on a curve can err. Could a weaker brake on the other seat save this law? Then the runs fit less well. When we fitted the samples and the two tubes together, the other seat left the larger sum.
- *And the direction.* With less sugar the brake got stronger. A brake on another seat would not have noticed.

A good fit is therefore no witness for a picture of molecules. Somebody has to change one thing by itself. The authors of 1913 did it, with a few extra tubes.

## Your points {#sec:inh-lab-points}

Give yourself points, twenty in all.

| Part | Points | Read again |
| ---------------------------------------- | ------ | ------------ |
| three numbers with units for the same seat | 4 | @sec:mmk-products |
| three numbers with units for another seat | 4 | @sec:inh-slower-hands |
| the two sums of squares, and "the runs cannot decide" | 4 | @sec:mmk-how-sure |
| the measured and the foretold excess in one graph | 5 | @ex:inh-less-sugar |
| your sentence | 3 | @sec:inh-put-it-in |

## Change one thing {#sec:inh-lab-change}

- *One constant for each product.* Give glucose and fructose their own $K_\mathrm{I}$ and fit all 29 samples. What does your spreadsheet do? (Both products are always there in equal amounts. So the runs know only the *sum* $1/K_\mathrm{I} + 1/K_\mathrm{I}'$.)
- *Only the early samples.* Keep the 17 samples in which less than half of the sugar was split. Our program then gives $a$ = 0.008 ± 0.018 L/mmol for the same seat. What do these samples know about the brake?
- *Plan a tube.* You may make one more tube. How much sucrose, how much glucose and how much fructose do you take to part the two laws best?
