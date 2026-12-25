---
title: Two esters and one question
---

@ex:tsx-nitro ended with a "perhaps". Two lines, four points each, and a difference of entropy that is three errors large. Now you take the same eight numbers and make the "perhaps" smaller. You need no new measurement. You need a better question.

**Not yet tested by a person.** Our program has done the sums, but no reader has done this lab for us yet.

## Ask the pair {#sec:tsx-ask-the-pair}

**The question.** Does the nitro group change the *entropy* of the pass, or only its enthalpy? Your guess: ______

::: lab lab:tsx-two-esters (Two esters and one question) {kind=data data=circular-510-lines}
You need a pencil, squared paper and a calculator. All the work is with numbers. Nobody has to open a bottle.

These are rate constants for hydroxide with ethyl benzoate and with its relative that has a nitro group in the *para* place. The medium was acetone with water [@nbs1951]. Both rows come from one and the same paper of the time, at the same four temperatures.

| $t$, °C | $1/T$, 1/K | plain ester, L/(mol s) | with the nitro group, L/(mol s) | ratio $q$ | $\ln q$ |
| --- | --- | --- | --- | --- | --- |
| 0 | 0.0036610 | $3.02 \times 10^{-4}$ | $3.58 \times 10^{-2}$ | 118.5 | 4.775 |
| 15 | 0.0034704 | $1.27 \times 10^{-3}$ | $1.21 \times 10^{-1}$ | ______ | ______ |
| 25 | 0.0033540 | $2.87 \times 10^{-3}$ | $2.44 \times 10^{-1}$ | ______ | ______ |
| 40 | 0.0031934 | $9.56 \times 10^{-3}$ | $6.87 \times 10^{-1}$ | ______ | ______ |

**Your work.**

1. *Look first.* Without a sum: if the nitro group changed *only* the entropy, how would the ratio $q$ go with the temperature?
2. *Fill in* the two empty columns.
3. *Find the law.* Write @eq:pas-line for both esters and subtract. Show that
$$ \ln q = -\frac{\Delta\Delta H^\ddagger}{R}\cdot\frac{1}{T} + \frac{\Delta\Delta S^\ddagger}{R}. $$ {#eq:tsx-ratio-line}
   Here $\Delta\Delta H^\ddagger$ is the enthalpy with the nitro group minus the one without it, and in the same way for the entropy.
4. *Draw* $\ln q$ against $1/T$, and put the best line through the four points by eye. Read its slope, and compute its height at $1/T = 0$.
5. *Test it.* Cover one of the points and draw the line again. Do this for each of the four. How far does $\Delta\Delta S^\ddagger$ move? Does it ever come to zero?
6. *Write one sentence* as an answer to the question.
:::

## What came out {#sec:tsx-what-came-out}

Do not read on before you have a sentence.

::: figure fig:tsx-data-lab-fit {fig=o3-06-data-lab-fit width=1}
Left: the two lines of Eyring. They look parallel, and one cannot see that they are not. Right: the logarithm of the ratio, much enlarged. Data from the Bureau of Standards [@nbs1951], our fits.
:::

**You see:** if only the entropy had changed, $q$ would be the same at all four temperatures. But the ratio falls from 119 to 72 while it gets warmer. So the enthalpy is different, and that is the slope. And the four points lie much closer to their line than before. In the separate lines they scatter by about 2 percent. In the ratio it is 0.8 percent.

**The numbers:** the slope is 1066 K, so $\Delta\Delta H^\ddagger = -8.9 \pm 0.2$ kJ/mol. The height at $1/T = 0$ is 0.866, so $\Delta\Delta S^\ddagger = +7.2 \pm 0.7$ J/(mol K). If you leave out one point, the entropy moves between 6.5 and 8.5. It never comes near to zero.

**The sentence:** the nitro group changes both. Of the 11.0 kJ/mol by which the pass is lower at 25 °C, 8.9 are enthalpy and 2.1 are entropy.

::: figure fig:tsx-data-lab-ellipse {fig=o3-06-data-lab-ellipse width=1}
The difference between the two esters, twice. The large ellipse treats the two lines as strangers. The small one uses the ratio. The zero of the entropy lies outside of the small one by a wide margin.
:::

## Why was the ratio so much better? {#sec:tsx-why-the-ratio}

Because the two esters have shared their errors. If the bath was a little warmer than the thermometer said, *both* constants came out too high, by nearly the same factor. In the ratio this factor is gone. That is the reason why chemists like to measure a new reaction and an old one side by side, on the same day and in the same bath.

*What does this lab leave out?* Two things. An error that is not shared stays in the ratio, and with four points nobody can be sure how large it is. And we have typed the numbers from pictures of old pages, once, and then once more. No person has compared them with the page yet. A wrong digit would look like chemistry.

And what does the +7 *mean*? We can only guess. Perhaps the nitro group takes a part of the charge at the pass, and then the water has less to hold. Perhaps not. The number says how much. It does not say why.
