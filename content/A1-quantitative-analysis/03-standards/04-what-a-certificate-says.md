---
title: What a Certificate Says
---

The jar arrives, and with it four pages of paper. Most people look for the large number, write it down and put the paper into a folder. What did they miss?

## Six fields {#sec:std-map}

@fig:std-certificate shows the paper of our salt, with six fields in colour. The numbers are the real ones [@srm84l].

::: figure fig:std-certificate {fig=a1-03-certificate-map width=1}
A certificate as a map. Six fields matter when you stand at the balance. The drawing is ours and shortened, and the numbers are those of SRM 84L.
:::

1. **The value.** 99.9934 percent. Read of *what*: "the mass fraction of total acid, expressed as potassium hydrogen phthalate". So the paper promises protons. It does not say that nothing else is in the jar.
2. **The uncertainty.** ± 0.0076 percent. This is not one standard uncertainty.
3. **The factor.** $k = 2.04$. The number after ± was multiplied by it, so that the interval holds the true value with about 95 percent confidence (@def:rep-coverage). For your budget you take it back: $0.0076/2.04 = 0.0037$ percent.
4. **The portion.** More than 300 mg. Below that the grains may differ.
5. **The drying.** The laboratory grinds the salt, dries it at the given temperature for the given time, and lets it cool over a drying agent. The number holds *after* this and not before.
6. **The date.** Valid until 1 April 2029.

The third field is the one that costs beginners most. Volume F3 has the reason why makers print the wide interval: they speak to people who decide, and those should be right 95 times in 100. But in a sum of squares each number must be of the same kind. Whoever puts 0.0076 beside a standard uncertainty makes the salt twice as bad as it is.

## How do they know? {#sec:std-thirty}

One portion of the salt would have been enough to get a number. NIST chose 16 bottles by a plan with chance in it, and did 30 titrations with a current and a clock [@srm84l]. @fig:std-thirty shows the plan and the result.

::: figure fig:std-thirty {fig=a1-03-thirty-titrations width=1}
Left, 16 bottles were opened, and 30 titrations were done. Right, the certified value with its interval, and below it the range that dried but unground crystals gave. The certificate does not print the single results, so there are none here.
:::

Why 16 bottles? With one bottle they would know *this* bottle. The certificate has to speak for bottles that they never opened, and one of these is on your shelf. You know this question from Chapter 1. The salt was one heap before it was divided into bottles, and it has to be sampled like maize.

And look how narrow the upper band is beside the lower one. The lower band is the same salt without the mortar. For a titration that is good to 0.1 percent it is all the same. For the last digit of the paper, the mortar is a part of the number.

## Four papers on one line {#sec:std-wide-narrow}

Certificates differ. @fig:std-wide has four of them.

::: figure fig:std-wide {fig=a1-03-wide-and-narrow width=1}
Four certificates of NIST and how far their values reach, each as a part of the value and with a factor of about 2. The scale goes in steps of ten [@srm84l; @srm136f; @srm919b; @srm186g].
:::

| Material | Certified value | ± with factor $k$ | $k$ |
| --- | --- | --- | --- |
| SRM 136f, potassium dichromate | 99.9954 % | 0.0044 % | 2.00 |
| SRM 84L, potassium hydrogen phthalate | 99.9934 % | 0.0076 % | 2.04 |
| SRM 919b, sodium chloride | 99.835 % | 0.020 % | 2 |
| SRM 186g, two phosphates for a buffer | pH 6.8640 at 25 °C | 0.010 | 2.0 |

The sodium chloride is less pure than the other two, and still it is a good standard. Do you see why? Nobody asked it to be pure. We asked to *know* how pure it is. The value 99.835 percent goes into the calculation, and only the 0.020 percent stays as a doubt.

The last one is of another kind. It is a mixture for setting a pH meter, and its number is a pH. An uncertainty of 0.010 in the pH sounds small. But the pH is a logarithm, and a step of 0.010 is a factor of $10^{0.010} = 1.023$, so 2.3 percent in the activity of the hydrogen ions. This is three hundred times more than the 0.0076 percent of the phthalate. Chapter 12 will tell you why pH cannot do better.

And our phthalate, for which many books give a pH? Its own paper says: this material is certified for its acid only, and "is not intended for use as a pH standard" [@srm84l]. The same salt, and the promise is for one question.

## What it does not promise {#sec:std-not-promise}

A certificate speaks about a material that was stored and used as it says. It cannot speak about your spatula. If somebody puts a used portion back into the jar, leaves the jar open over lunch, or skips the drying, then the paper is still true, but no longer about this jar.

And it does not promise anything about your result. A salt that is known to 0.004 percent, in a flask whose end point is known to 0.08 percent, gives a result that is good to 0.08 percent.

## The day after the last day {#sec:std-date}

The paper of the buffer salts says: valid until 30 April 2023 [@srm186g]. We read it in December 2026. Has the powder gone bad on 1 May 2023 (@fig:std-expired)?

::: figure fig:std-expired {fig=a1-03-expired width=1}
A certificate whose date has passed. The promise ends on that day, and the powder does not know the date.
:::

Two dry salts in a closed bottle do not look at the calendar. What ended is the promise. Until the date somebody watched the material and would have written to you if its number had changed. After the date nobody does. The number may still be right, but now it is *your* claim, and you need a comparison to support it. You can compare the old jar with a new one. If the two agree within their uncertainties, you have learned something about the old jar. You have not made its paper young again.

::: check chk:std-read-it
@fig:std-check-read has a part of a certificate for sodium chloride, SRM 919b.

1. What is the standard uncertainty of the value, in percent?
2. A laboratory weighs 175.0 mg after the drying. How many millimoles of sodium chloride are in it? Its molar mass is 58.44 g/mol. Leave out the air.
3. The paper says that the salt should not be weighed when the humidity is above 60 percent. But table salt drinks only above 75 percent. Give a reason for the lower number.
:::

::: figure fig:std-check-read {fig=a1-03-check-read-it width=1}
For the check. Four fields of the certificate of SRM 919b, shortened.
:::
