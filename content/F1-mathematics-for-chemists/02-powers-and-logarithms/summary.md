---
title: Summary
---

You wanted to draw one ruler for the hydrogen ions of an acid and of lye, and it went past the Moon. With a ruler that counts factors, the same marks are 13 cm apart. @fig:lgs-chapter-map has everything that grew out of this one change of ruler.

::: figure fig:lgs-chapter-map {fig=f1-02-chapter-map width=1}
The chapter on one page. In the middle is the one idea, that equal steps are equal factors. Around it are the places where chemistry uses it.
:::

- *The ruler of powers of ten.* One step is a factor of ten. A doubling is 0.30 of a step, anywhere on the ruler.
- *The logarithm.* It answers a question: ten to which power is this? Zero and negative numbers have none.
- *The three rules.* A product becomes a sum, a quotient becomes a difference, and a power comes down as a factor. There is no rule for a sum.
- *Quantities.* A logarithm takes a pure number. Divide by a reference first, and say which one. For pH it is 1 mol/L.
- *Differences count factors.* A step of 0.30 in pH is a factor of two. An error of 0.01 is 2.3 % of the concentration.
- *The number e.* It is what one becomes when it grows at 100 % for one unit of time, without a break. In $\mathrm{e}^{-kt}$ the speed of the loss stands openly in the exponent.
- *Two rulers in one.* $\ln x$ is 2.303 times $\log_{10} x$. The number appears wherever the two meet.
- *Half-lives.* In each half-life, half of what is there goes away. Ten of them leave a thousandth.
- *Straight lines.* Choose the axes on which a law is straight, take the constant from the slope, and then look at what is left over.

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $10^a \times 10^b = 10^{a+b}$ | @eq:lgs-add | always |
| $\log_{10}(ab) = \log_{10} a + \log_{10} b$ | @eq:lgs-product | $a$ and $b$ are positive pure numbers |
| $\log_{10}(a/b) = \log_{10} a - \log_{10} b$ | @eq:lgs-quotient | the same |
| $\log_{10} a^n = n \log_{10} a$ | @eq:lgs-power | $a$ is positive |
| $\mathrm{pH} = -\log_{10} ([\ce{H+}]/(\qty{1}{mol/L}))$ | @eq:lgs-ph | the solution is dilute |
| $A = \log_{10}(I_0/I)$ | @eq:lgs-absorbance | always, it defines $A$ |
| $\Delta_\mathrm{r}G^\circ = -\qty{5.708}{kJ/mol} \times \log_{10} K$ | @eq:lgs-gibbs | 25 °C |
| $\ln x = 2.302585 \log_{10} x$ | @eq:lgs-change | $x$ is positive |
| $\mathrm{e}^x \approx 1 + x$ | @eq:lgs-small-x | $x$ is small; at 0.1 the error is 0.5 % |
| $N = N_0\,\mathrm{e}^{-kt}$ | @eq:lgs-decay | the same share is lost in each equal time |
| $t_{1/2} = \ln 2/k$ | @eq:lgs-half-life | the same |
| $\ln p = \text{constant} - \Delta_\mathrm{vap}H/(RT)$ | @eq:lgs-vapour | over a small range of temperature; over 80 degrees it is off by up to 2 % |

The rules are mathematics, and nothing can happen to them. The laws in the lower half are about nature, and each of them had to be tested. A straight line on the right paper is such a test.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $\log_{10} x$ | decimal logarithm, a pure number | @sec:which-power |
| $\ln x$ | natural logarithm, a pure number | @sec:the-number-e |
| $\mathrm{e}$ | the base of the natural logarithm, 2.71828 | @sec:the-number-e |
| $A$ | absorbance, a pure number | @sec:the-logarithm-of-a-quantity |
| $k$ | constant of a decay, 1/s, 1/h or 1/d | @sec:the-number-e |
| $t_{1/2}$ | half-life, s, h or d | @sec:the-number-e |
| $N$, $N_0$ | amount now and at the start | @sec:the-number-e |
| $\Delta_\mathrm{vap}H$ | heat of vaporization, kJ/mol | @sec:straight-lines-from-curves |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. Where does 2 stand between 1 and 10 on a ruler of powers of ten, and where does 20 stand? (@sec:powers-and-decades)
2. Which question does $\log_{10}$ ask? Why is there no answer for zero? (@sec:which-power)
3. What does an error of 0.02 in a pH mean for the concentration? (@sec:the-logarithm-of-a-quantity)
4. A substance is lost at 18 % per day, and after one day 17 % is gone. How can both be right? (@sec:the-number-e)
5. How do you read a half-life from a semi-logarithmic plot without any calculation? (@sec:straight-lines-from-curves)
6. You have drawn the best line through your points. What do you look at next? (@sec:straight-lines-from-curves)
