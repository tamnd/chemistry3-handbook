---
title: Seven Verbs
---

What happens to the maize between the ship and the number? The recipe is long. But every recipe in this volume, and nearly every one that you will meet later, has the same seven steps. Each has a verb: *ask, sample, prepare, separate, measure, compare, tell* (@fig:qst-seven).

::: figure fig:qst-seven {fig=a1-01-strip-of-seven width=1}
The strip of this volume. Under each verb stands what happens to the maize, and what is left in the hand.
:::

Follow the maize along the strip. You know the *asking* already. To *sample*, an officer pushes a hollow rod, a probe, into the maize at several places and collects what the rod brings up. To *prepare*, a mill grinds all of it to a fine meal, and 50 g of the meal go on. Then a solvent takes the poison out of the meal and leaves the starch behind, and a column holds back most of the rest: *separate*. A detector gives a signal: *measure*. The signal by itself means nothing. So a solution with a known amount of the poison goes the same way, and you *compare*. At last you *tell* what you found, how sure you are, and what you did.

The strip also shows how things get smaller. A ship becomes a bag, the bag a spoonful, the spoonful a drop, and the drop a line on a screen. At each step to the right you know more about less.

| Verb | Its question | How it goes wrong | Chapters |
| ------------ | ---------------------------- | ---------------------------- | -------- |
| ask | What will be decided? | the wrong substance, no limit | 1 |
| sample | Which part speaks for the whole? | from the edge, too few, too small | 1 |
| prepare | Is all of it in the solution? | a rest on the filter, dirt from the vessel | 2 |
| separate | What else gives a signal? | a neighbour is counted as analyte | 2, 9 |
| measure | How large is the signal? | a bad reading, a drift | 5 to 10, 12 |
| compare | With what known amount? | a standard that is not what it says | 3, 11 |
| tell | How sure are you? | no uncertainty, no word about the sample | 13, 14 |

## A report on the strip {#sec:qst-report}

Real papers do not name the verbs, but you can find them. @fig:qst-one-report does it with a certificate of the National Institute of Standards and Technology. The thing with the certificate is a powder called "Typical Diet": many foods were mixed, dried and ground, so that other laboratories can test themselves with it [@srm1548b]. We cut out the lines about calcium and put each at its verb.

::: figure fig:qst-one-report {fig=a1-01-one-report-on-the-strip width=1}
The way to one number in a certificate, 1604 ± 83 mg of calcium in a kilogram. The words are shortened from the certificate [@srm1548b]. Here the ± gives the expanded uncertainty, which is two standard uncertainties.
:::

Two fields are worth a second look. For *separate*, the certificate says nothing about calcium. This is no gap: the detector sees calcium by its own colour of light, and the rest of the diet has other colours. But a good reader stops here and asks. For *compare*, it names not only a standard solution but also a way of using it. They added known amounts of calcium to the dissolved food itself, so that the matrix was the same in both. This is the trick of Chapter 11.

## The chain and its weak link {#sec:qst-chain}

A sum can be done again when it is wrong. In a chain of verbs you cannot always go back. When the bag is empty and the ship is gone, a new detector does not help. And one more thing makes the order matter: *a later verb does not see the fault of an earlier one*. If a third of the poison stays in the meal, the detector measures the other two thirds with all its digits. If the bag came from the driest corner of the ship, the method reports the driest corner.

In @fig:qst-break you can break one link at a time. Three of the breaks leave the bar around the result as short as before, although the result has moved away from the truth. Those are the dangerous ones.

::: figure fig:qst-break {fig=a1-01-break-one-link interactive=break-one-link width=1}
One link breaks, and the result moves, or its bar grows, or both. The dashed line is the truth. In print you see four cases. In the web edition you choose the verb. The numbers are invented.
:::

Where does the doubt come from in real work? For maize, somebody has taken the trouble to find out. In 2000, a group in North Carolina tested 18 lots again and again, and they split the scatter of the results into three parts [@johansson2000]. (We read the abstract only.) @fig:qst-shares has their numbers for one lot that lies exactly at the limit of 20 µg/kg, with a sample of 1.13 kg.

::: figure fig:qst-shares {fig=a1-01-where-the-scatter-comes-from width=1}
Who makes the scatter? The squares of the scatter for one test of one lot of maize at the limit. The whole bar is 274.9 (µg/kg)². Data: [@johansson2000], for a sample of 1.13 kg, a mill, a portion of 50 g and liquid chromatography.
:::

The analysis itself, with all its glass and its costly instrument, makes less than 2 percent of the bar. The choice of the kernels makes 78 percent, and the choice of the 50 g of meal makes most of the rest. If you had expected it the other way round, you are in good company. And the total is no small thing: a standard deviation of $\sqrt{274.9} = 16.6$ µg/kg at a true value of 20. One bag from this ship can give 5 and the next one 40, and nobody has made a mistake.

Why the parts are drawn as squares, and why that is the honest way to compare them, is the subject of @sec:qst-square. First we have to see where these 78 percent come from.

::: check chk:qst-missing-verb
1. Put these on the strip: "The iron tablet was crushed in a mortar." "The colour was compared with a row of five known solutions." "Twenty tablets were taken from the box."
2. @fig:qst-check-missing has a short report. One verb is missing. Which one, and what could have gone wrong there?
3. A laboratory buys an instrument with half the scatter of the old one. How much does the whole bar of @fig:qst-shares get shorter?
:::

::: figure fig:qst-check-missing {fig=a1-01-check-missing-verb width=1}
For the check. A report with a gap. It is invented.
:::
