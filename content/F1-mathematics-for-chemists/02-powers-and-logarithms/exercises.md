---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. For the first group leave the calculator in the drawer until you have a guess. The numbers 0.30 for 2 and 0.48 for 3 go a long way.

## First steps

::: exercise exr:lgs-six-bottles {level=1 kind=data views=true}
Six bottles have these concentrations of a salt, in mol/L: 0.50, \qty{5.0e-3}{}, \qty{2.5e-4}{}, \qty{2.0e-5}{}, \qty{4.0e-8}{} and \qty{3.0e-10}{}. Draw a ruler of powers of ten from $10^{-10}$ to 1 with 1 cm for each step, and mark the six. How far from the left end is each mark? Which two neighbours are closest on your ruler? Now think of an ordinary ruler of 10 cm that ends at 1 mol/L. Where are the six on that one?
:::

::: exercise exr:lgs-four-logs {level=1 kind=computation}
$\log_{10} 2 = 0.301$. Without a calculator, find the decimal logarithms of 4, of 5 and of 20. Then find that of 0.002.
:::

::: exercise exr:lgs-falls {level=1 kind=context}
The pH of a small lake was 6.50 last year, and it is 6.20 now. A newspaper writes: "The lake has become 5 % more acid." Where does the 5 % come from? What would you write in its place? Use one sentence, and do not use the word logarithm.
:::

::: exercise exr:lgs-three-halves {level=1 kind=computation}
Which share is left after three half-lives? Find the picture of it in @fig:lgs-half-lives and count the dots. How many days are that for radon-222, with 3.8232 days for one half-life? Which share has *decayed* in this time?
:::

::: exercise exr:lgs-one-percent {level=1 kind=computation}
After how many half-lives is 1 % left? First give two whole numbers between which the answer must lie. Then calculate it. How long does it take for radon-222?
:::

::: exercise exr:lgs-three-axes {level=1 kind=data}
@fig:lgs-prob-scale has three axes. Each claims to be logarithmic. One of them is wrong. Which one, and how do you see it without measuring?
:::

::: figure fig:lgs-prob-scale {fig=f1-02-prob-scale width=1}
For @exr:lgs-three-axes. Three axes from 1 to 100.
:::

::: exercise exr:lgs-dark-glass {level=1 kind=context}
A piece of dark glass has the absorbance 2.0. Which share of the light comes through? You lay a second glass with the absorbance 0.30 on it. Which share comes through both (@fig:lgs-prob-two-glasses)? A friend says: "The first glass stops 99 %, so a second one of the same kind stops the last 1 %." What comes through two dark glasses of 2.0?
:::

::: figure fig:lgs-prob-two-glasses {fig=f1-02-prob-two-glasses width=1}
For @exr:lgs-dark-glass. Two beams of light and two pairs of glasses.
:::

## Two ideas at once

::: exercise exr:lgs-thirty {level=2 kind=computation}
A reaction has $\Delta_\mathrm{r}G^\circ = -30.0$ kJ/mol at 25 °C. What is $K$? One factor of ten costs \qty{5.708}{kJ/mol}. Your value of the energy is uncertain by 1 kJ/mol. By which factor is $K$ uncertain?
:::

::: exercise exr:lgs-two-in-one {level=2 kind=data}
Three samples were counted for 40 hours. @fig:lgs-prob-paper has their counts per minute on semi-logarithmic paper. Which sample is a mixture of two kinds of atoms? How do you see it? For this sample the numbers are given here:

| Time, h | 0 | 1 | 2 | 3 | 4 | 6 | 8 | 10 | 20 | 30 | 40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Counts per minute | 1,000 | 733 | 543 | 408 | 312 | 194 | 132 | 99 | 51 | 35 | 25 |

Find both half-lives. Begin at the late end, where only one kind is left.
:::

::: figure fig:lgs-prob-paper {fig=f1-02-prob-paper width=1}
For @exr:lgs-two-in-one. The counts of three samples on semi-logarithmic paper. The curves are computed.
:::

::: exercise exr:lgs-quotient {level=2 kind=derivation}
Suppose you know only one rule, the one for a product, @eq:lgs-product. Derive the rule for a quotient from it. *Start:* write $a$ as $b$ times something. Then derive that $\log_{10}(1/b) = -\log_{10} b$.
:::

::: exercise exr:lgs-three-gauges {level=2 kind=context}
Three rain gauges have caught equal volumes of water. The pH values are 4.00, 5.00 and 6.00. Somebody pours all of it together and writes "pH 5.00, the mean" on the bottle (@fig:lgs-prob-gauges). Take each water as nothing but a dilute strong acid. What does a meter show? In which direction is a mean of pH values always wrong? For which three gauges would it be right?
:::

::: figure fig:lgs-prob-gauges {fig=f1-02-prob-gauges width=1}
For @exr:lgs-three-gauges. The water of three gauges goes into one bottle. The dots count the hydrogen ions, 100 to 10 to 1.
:::

::: exercise exr:lgs-which-power {level=2 kind=data views=true}
The rate $r$ of a reaction was measured at five concentrations $c$ of one substance:

| $c$, mmol/L | 10 | 20 | 50 | 100 | 200 |
| --- | --- | --- | --- | --- | --- |
| $r$, mmol/L per hour | 0.63 | 1.79 | 7.07 | 20.0 | 56.6 |

The law is $r = k\,c^n$. @fig:lgs-prob-power has the same points on two papers. On which of them can you read $n$? Find it with a ruler, and then from the first and the last column of the table. What does the rate do when the concentration doubles?
:::

::: figure fig:lgs-prob-power {fig=f1-02-prob-power width=1}
For @exr:lgs-which-power. The five points on ordinary axes and on axes with powers of ten. The numbers are made up.
:::

::: exercise exr:lgs-best-pair {level=2 kind=estimation}
This is a sum on paper. A gauge can read the pressure of water vapour to 1 %. You want the heat of vaporization near 25 °C from two temperatures, as in @ex:lgs-vapour. A friend proposes 20 and 25 °C. You think of 20 and 100 °C. How large is the error of the result from the gauge, for each pair? The two readings have separate errors, so the error of the difference of their logarithms is $\sqrt{2} \times 0.01$. The exact pressures would give 44.2 and 42.9 kJ/mol. Which pair do you take? When would your friend be right?
:::

::: exercise exr:lgs-loud {level=2 kind=context}
The level of a sound is given in decibels. It is $10 \log_{10}(I/I_0)$, where $I$ is the intensity of the sound and $I_0$ is a fixed reference. How many decibels is a factor of ten? How many is a factor of two? One machine makes 70 dB. How loud are two of them together? Which change of pH is the same factor as 30 dB?
:::

## Longer ones

::: exercise exr:lgs-no-other-base {level=3 kind=derivation}
@fig:lgs-slope-one shows three bases, and only $\mathrm{e}$ has the slope 1 at $x = 0$. Show that no other base can have it.

1. Write $b^x$ as a power of $\mathrm{e}$, for any positive base $b$.
2. Use @eq:lgs-small-x for a small $x$. What is the slope of $b^x$ at 0?
3. For which $b$ is it equal to 1? For which bases is it negative?
4. Test your result on the numbers 0.70 and 1.10 of the text. What slope has $10^x$?
:::

::: exercise exr:lgs-background {level=3 kind=data}
A counter also counts when no sample is near, because there is a little radiation everywhere. This is the background. A sample gave these counts per minute (@fig:lgs-prob-background):

| Time, min | 0 | 5 | 10 | 15 | 20 | 25 | 30 | 40 | 50 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Counts per minute | 840 | 440 | 240 | 140 | 90 | 65 | 52 | 43 | 41 |

1. What does the curve do on semi-logarithmic paper, and why?
2. Guess the background from the table. Take it away, and find the half-life.
3. Take away 30 in place of your value, and then 45. Which way does the plot of the logarithms bend each time?
4. Use this to say how one can find a background that nobody has measured. What is the risk?
:::

::: figure fig:lgs-prob-background {fig=f1-02-prob-background width=1}
For @exr:lgs-background. The nine counts on ordinary and on semi-logarithmic paper. The numbers are computed from a decay and a constant background.
:::

::: exercise exr:lgs-hidden-bend {level=3 kind=estimation}
The residuals of @fig:lgs-vapour-residuals make an arch, because the pressures come from an exact formula. A real gauge has errors. Suppose that each pressure has a random error of the same percentage. How large must it be to hide the arch? *A way in:* add up the squares of the six residuals and take the root. This is the size of the arch. Compare it with the error of one reading. You need the arch to be three times larger than the error to be fairly sure of it.
:::

::: exercise exr:lgs-other-solvent {level=3 kind=context}
In water at 25 °C the product $[\ce{H+}][\ce{OH-}]$ is $10^{-14}$, with concentrations in mol/L, so pure water has pH 7. Imagine a solvent S that also gives off hydrogen ions, and in which the product of the two ions is $10^{-30}$. @fig:lgs-prob-solvent has a ruler for each of them, and the one for S waits for its numbers.

1. What is the pH of the pure solvent?
2. How long is the scale from 1 mol/L of the one ion to 1 mol/L of the other? How many centimetres are that with 1 cm for each step?
3. A solution in S has pH 9. Is it acidic or basic? By which factor does its $[\ce{H+}]$ differ from that of the pure solvent?
4. One litre of the pure solvent S: does it hold a single free hydrogen ion of its own? How many are in a litre?
:::

::: figure fig:lgs-prob-solvent {fig=f1-02-prob-solvent width=1}
For @exr:lgs-other-solvent. The scale of pH in water, and the scale in the solvent S without its numbers.
:::
