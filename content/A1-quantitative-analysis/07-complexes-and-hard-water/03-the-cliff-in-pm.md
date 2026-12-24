---
title: The Cliff in pM
---

In Chapter 5 you followed the protons, and because their number runs through many powers of ten, you followed the pH. Here you follow the free metal, and it runs through as many. So write it in the same way.

::: definition def:edt-pm (pM) {lean="none: a definition, with nothing to prove"}
For a metal ion M, *pM* is the negative logarithm of its free concentration in mol/L: $\mathrm{pM} = -\log_{10}[\ce{M}]$. For calcium one writes pCa. Metal that sits in a complex does not count.
:::

A high pCa means little free calcium. The water of the lower village has all its calcium and magnesium free, 2.50 mmol/L together. For the moment let all of it be calcium. Then pCa is 2.60. @fig:edt-three-views shows this water in three ways.

::: figure fig:edt-three-views {fig=a1-07-three-views-hard-water width=1}
The same water three times: what you see, what swims in it, and what a chemist writes. Many thousands of water molecules for each ion are left out of the picture in the middle.
:::

## Three points and a cliff {#sec:edt-three-points}

You need no computer for the curve. Three points and one idea are enough: before the end the calcium that is left over decides, and after the end the EDTA that is left over does.

::: example ex:edt-curve (The curve by hand)
50.00 mL with 2.50 mmol/L of calcium stand in a buffer of pH 10, where $\log_{10} K' = 10.25$. The burette has EDTA with 0.0100 mol/L. The flask holds 0.125 mmol of calcium, so the end is at 12.50 mL.

**Half way, 6.25 mL.** Half of the calcium is taken. 0.0625 mmol are left in 56.25 mL: 1.11 mmol/L, pCa = 2.95. In half of the titration pCa has gained 0.35.

**A little before the end, 12.40 mL.** 0.0010 mmol are left in 62.40 mL. pCa = 4.80.

**At the end, 12.50 mL.** Nothing is left over on either side. The complex has $0.125/62.50 = 2.00$ mmol/L. A few complexes are open, and each open one gives one calcium and one free claw, so $[\ce{Ca^2+}] = [\mathrm{Y}'] = x$. From @eq:edt-conditional
$$ x = \sqrt{\frac{\qty{0.00200}{}}{10^{\qty{10.25}{}}}} = \qty{3.4}{} \times 10^{-7}\ \mathrm{mol/L}, \qquad \mathrm{pCa} = \qty{6.48}{} . $$

**A little after the end, 12.60 mL.** Now 0.0010 mmol of EDTA are too much, against 0.125 mmol of complex. That is 1 to 125. So $[\ce{Ca^2+}] = 125/K'$ and pCa = 10.25 − 2.10 = 8.15.

**At 25.00 mL.** This is twice the volume of the end, and there is as much free EDTA as complex. Then $[\ce{Ca^2+}] = 1/K'$, and pCa = $\log_{10} K'$ = 10.25.

**Control.** The exact curve, computed with one equation for all volumes, gives 2.95, 4.79, 6.48, 8.16 and 10.25.
:::

Between 12.40 and 12.60 mL, about four drops, pCa jumps by 3.4 units. Before that it needed 12 mL for two (@fig:edt-pca-curve). The end stands out like a step in a floor.

::: figure fig:edt-pca-curve {fig=a1-07-pca-curve width=1}
The curve of pCa at pH 10. In the first part the free calcium decides, and in the last part the free EDTA. The five points of the example are marked.
:::

What do the ions do meanwhile? In @fig:edt-crowd you can count them. In the first box there is free calcium beside the closed claws. At the end there is nothing but closed claws, because the open ones are too few to show. After it, empty claws swim about and wait for calcium that does not come.

::: figure fig:edt-crowd {fig=a1-07-what-swims-at-each-part width=1}
The crowd at half way, at the end and at one and a half times the end. For each box, count the free calcium and the free claws.
:::

If you think you have seen this curve before, look at @fig:edt-same-cliff. The acid and base of Chapter 5 drew it too. There is one funny difference. For a weak acid the flat piece at p$K_\mathrm{a}$ lies in front of the cliff, at half way (@sec:buf-half-way). Here the flat piece at $\log_{10} K'$ lies behind it, at twice the volume. In both cases the constant shows where a pair stands in equal amounts. The acid and its base are equal at half way. The complex and the empty claw are equal only when you have added everything twice.

::: figure fig:edt-same-cliff {fig=a1-07-same-cliff-as-acid width=1}
Two curves with one shape. Left, acetic acid with a strong base. Right, calcium with EDTA. The mark on each curve is the place where you can read the constant.
:::

## Three pH values, three cliffs {#sec:edt-three-cliffs}

Now back to the prediction from the first page. The friend had calcium in a glass at pH 5. Take the flask of the example and change nothing but the buffer.

| pH | $\log_{10} K'$ | pCa at 12.40 mL | at 12.50 mL | at 12.60 mL | jump | calcium still free at the end |
| --- | --: | --: | --: | --: | --: | --: |
| 10 | 10.25 | 4.79 | 6.48 | 8.16 | 3.4 | 0.02 % |
| 7 | 7.39 | 4.70 | 5.05 | 5.39 | 0.7 | 0.45 % |
| 5 | 4.26 | 3.50 | 3.52 | 3.53 | 0.02 | 15 % |

At pH 5 there is no cliff at all (@fig:edt-three-cliffs). The titration does not work badly. It does not work. The constant of the table, $5 \times 10^{10}$, is as large as before, and it does not help, because the hands are busy.

::: figure fig:edt-three-cliffs {fig=a1-07-three-ph-three-cliffs interactive=cliff-by-constant width=1}
The same calcium at pH 10, 7 and 5. The curves are one curve until shortly before the end. The jump is counted from 12.40 to 12.60 mL. In the web edition you choose the conditional constant and the concentration, and the height of the jump is written beside the curve.
:::

Notice where the curves part. In front of the end they lie on each other, because there the free calcium is what is left over, and no constant is asked. Behind the end each one climbs to its own $\log_{10} K'$ and stays. So the constant sets the ceiling, and the concentration sets the floor. The cliff is what fits between the two.

## How large is large enough? {#sec:edt-ten-to-eight}

At last you can see where the $10^8$ comes from.

::: derivation der:edt-ten-to-eight (The rule of ten to the eight) {lean="none: a derivation on paper, an estimate for a small free share"}
At the end the complex has the concentration $c$, and a small share $f$ of it is open. Then the free metal and the free EDTA are both $f c$, and
$$ K' = \frac{c}{(f c)^2} = \frac{1}{f^2 c} , \qquad f = \frac{1}{\sqrt{K' c}} . $$ {#eq:edt-free-share}
You want at most 0.1 percent open, so $f = 10^{-3}$. This asks for
$$ K' c \ge 10^{6} . $$ {#eq:edt-ten-to-six}
With 0.01 mol/L in the flask, $K'$ has to be $10^8$.
:::

So $10^8$ is not a law of nature. It is a wish, one part in a thousand, put together with a usual concentration. A person who is content with one percent needs only $K'c = 10^4$. And in thin water the demand rises: with 2 mmol/L the rule asks for $5 \times 10^8$.

Compare this with the border from Chapter 5. There $K_\mathrm{a}c'$ had to be $10^{-8}$, and the cliff within ± 0.1 percent of the volume was then 0.42 units (@sec:abt-will-it-work). Put $K'c = 10^6$ into the exact curve here, and the cliff within ± 0.1 percent is again 0.42. It is the same border. An instrument can use it, and an eye would like some more.

Magnesium at pH 10 shows what that means. Its $\log_{10} K'$ is 8.35, but in thin water with 2 mmol/L the product $K'c$ is only $4.5 \times 10^5$, a little below the line. From 12.40 to 12.60 mL pMg goes from 4.78 to 6.27. That is enough for a dye and a result to about half a percent. For the hardness of water, nobody asks for more.

::: check chk:edt-will-it-work
Somebody wants to titrate magnesium at pH 7, because the ammonia buffer smells. The flask is the one of the example, with 2.50 mmol/L of magnesium in place of calcium.

1. Compute $\log_{10} K'$ of magnesium at pH 7.
2. Which share of the magnesium is still free at the end? Use @eq:edt-free-share.
3. Which curve in @fig:edt-check-works is this titration, A, B or C?
4. What would you tell the person?
:::

::: figure fig:edt-check-works {fig=a1-07-check-will-it-work width=1}
For the check. Three curves of pMg for the same flask, at three pH values.
:::

You have a cliff now, more than three units high. But you cannot see it. Calcium is colourless before the end and colourless after it, and so is EDTA. Somebody has to shout "now".
