---
title: The wrong atom
---

The screen shows a peak in the place of zinc. The report says "zinc". Is it zinc? An instrument never sees an element. It sees light in a narrow window, and it counts all light that falls through.

## Two lines on one place {#sec:flm-one-place}

Zinc has its line at 213.856 nm. Copper has a weak line at 213.853 nm. The two are 0.003 nm apart, and the window of the instrument in the method is 0.035 nm wide [@epametals2001]. That is twelve times as much. Both lines go through it together.

::: figure fig:flm-one-place-fig {fig=a3-06-two-lines-on-one-place width=1 interactive=line-chooser}
The line of zinc and a neighbour in the same window. You can choose the neighbour, make it stronger and look at the sum. The instrument gives only the sum. A model: the heights are invented, the places of the lines come from the method and from a database [@epametals2001; @kramida2024].
:::

Now take water with much copper and little zinc, for instance from a copper pipe. The method warns of this case. If you move the window slowly over the place, you see one single peak near the place of zinc, and nothing tells you that it is copper [@epametals2001].

::: definition def:flm-spectral-interference (Light from somebody else) {lean="none: a definition, with nothing to prove"}
A **spectral interference** is light of something else in the window of the line that is read. The number gets too large, and it looks like a good number.
:::

A finer spectrometer helps, but not without end. At 7,000 K the motion of the atoms makes the line of zinc 1.6 pm wide, and the two lines are only 3 pm apart. So ask the question in another way.

## Ask at a second place {#sec:flm-second-line}

An element has many lines. A neighbour that hides under one of them will hardly hide under all of them. Zinc has another strong line at 206.200 nm. It belongs to its ion [@kramida2024]. Copper has its strong line at 324.754 nm.

::: figure fig:flm-second {fig=a3-06-second-line-test width=1}
Two waters, each read at two lines of zinc. In the left one both lines tell the same amount. In the right one they do not, and the smaller number is the better guess. A model with invented numbers.
:::

::: example ex:flm-copper-under-zinc (Copper under zinc)
A model with invented numbers. A water gives 0.084 mg/L of zinc at 213.856 nm and 0.030 mg/L at 206.200 nm. At 324.754 nm it gives 9.0 mg/L of copper.

*First test.* The two lines of zinc do not agree. Something adds light to one of them.

*Second test.* A solution with 10 mg/L of copper and no zinc at all goes through the instrument. At the place of zinc it reads 0.060 mg/L. So each milligram of copper pretends to be 0.006 mg of zinc.

*Take it away.* $9.0 \times 0.006 = 0.054$, and $0.084 - 0.054 = 0.030$ mg/L. Now the two lines agree.

*Read it.* Two thirds of the "zinc" were copper. And the correction has its own error: if the factor is wrong by 10 percent, the result is wrong by 0.005 of 0.030, and this is 18 percent.
:::

If both lines agree, does this prove that it is zinc? It makes the opposite unlikely. A third line would make it more unlikely still. Each chapter of this volume has such a second question.

::: misconception mis:flm-line-is-proof (A peak in the right place is proof)
**The idea:** each element has its own lines. So a peak at the place of zinc is zinc.

**What is true:** the *whole pattern* of lines belongs to one element. A single place can belong to two, because the window is wider than a line. A line must also be read as a difference of two levels. In a study with more than a thousand students at universities this step gave serious difficulties [@ivanjek2015]. For the idea of this box itself we know of no study. @sec:flm-second-line shows the test.
:::

## Atoms that became ions {#sec:flm-ions}

In a hot flame sodium atoms lose electrons, and each one that does is lost for the yellow line. How many do depends on what else is there.

::: definition def:flm-ionization-interference (A partner that gives electrons) {lean="none: a definition, with nothing to prove"}
An **ionization interference** changes the number of free atoms of an element, because another element changes the number of free electrons in the hot gas.
:::

::: figure fig:flm-became-ions {fig=a3-06-atoms-that-became-ions width=1}
The same amount of sodium in two flames. On the right there is much potassium. It fills the gas with electrons, and more of the sodium stays as atoms.
:::

Think of it as a balance, $\ce{Na <=> Na+ + e-}$. Potassium gives up its electron at a lower cost than sodium. If much potassium is in the flame, there are many free electrons. They push the balance back to the left, and more sodium stays as atoms.

So a water with potassium seems to have more sodium than it has. The way out is not to take the potassium away. Laboratories add much of it to *all* samples and all standards [@harveyac21atoms]. Then a little more or less no longer matters.

## A compound that does not break {#sec:flm-partner}

Phosphate holds calcium fast on its way through the flame. A textbook gives numbers: water with 5 mg/L of calcium has an absorbance of 0.50. With 500 mg/L of phosphate it has only 0.38 [@harveyac21atoms]. The calcium is there and hides in a grain.

You have three ways out.

- *Go where it is hotter.* In a plasma this effect is so small that nobody needs to care about it [@harveyac21emission].
- *Offer the phosphate a better partner.* Strontium binds it, and the calcium goes free. In the example the absorbance comes back to 0.48 [@harveyac21atoms].
- *Give the standard the same company.* If the standards have the same phosphate, they lose the same share.

## The flame that swallows its own light {#sec:flm-self}

Light from the hot middle of a flame must pass the cooler edge. In the edge there are atoms of the same element, and nearly all of them are in the lower level. They take some of the light.

::: definition def:flm-self-absorption (Self-absorption) {lean="none: a definition, with nothing to prove"}
**Self-absorption** is the loss of light of a line on its way out, because atoms of the same element absorb it.
:::

::: figure fig:flm-self-fig {fig=a3-06-self-absorption width=1}
Light from the middle goes through the cool edge. The line loses its middle first, because the atoms of the edge absorb there most. On the right: the line for little sodium and for much sodium.
:::

With little sodium nothing is lost. With much sodium the glow grows more slowly than the amount, and the curve of the standards bends down. So a strong sample reads too low if one draws a straight line. The page to read of this chapter has such a curve (@sec:flm-lab-numbers).

## Which box is it? {#sec:flm-which-box}

| What is wrong | Which box | The number is | A test |
| --- | --- | --- | --- |
| another element has a line in the window | selector | too large | a second line |
| grains scatter the light of the lamp | sample | too large | broad light, or the blank with the same salt |
| the element sits in a grain that does not break | sample | too small | add a known amount, or go where it is hotter |
| much more or fewer ions than in the standard | sample | too large or too small | add much potassium to all |
| the element swallows its own glow | sample | too small | thin the water: half the amount must give half the reading |

::: figure fig:flm-check-name {fig=a3-06-check-name-the-disturbance width=1}
For the check: four cases, each with one clue.
:::

## Ask a coin without hurting it {#sec:flm-coin}

A flame and a plasma need a solution. A coin can be asked in another way, and it stays whole.

X-rays knock an electron out of the innermost shell of an atom. X-rays harm living things: they can damage cells of the body [@eparadiation2026]. So the instrument is closed or shielded, and only trained people work with it. The place in the inner shell does not stay empty. An electron from the next shell falls in, and the atom gives out an X-ray of its own. This is called *X-ray fluorescence*.

You can compute its energy. In hydrogen the step from level 2 to level 1 is $\qty{13.6}{eV} \times (1 - \tfrac14) = \qty{10.2}{eV}$, and it grows with the square of the charge of the nucleus (@eq:lin-one-electron). One electron is still in the inner shell and hides one charge. So
$$ E \approx \qty{10.2}{eV} \times (Z-1)^2 . $$ {#eq:flm-moseley}

This is the law of Moseley (@law:nuc-moseley), written as an energy.

::: example ex:flm-coin (Nickel or copper?)
Many coins are made of copper and nickel. They are neighbours in the table, with $Z = 28$ for nickel and 29 for copper. Can X-rays tell them apart?

*Nickel:* $10.2 \times 27^2 = \qty{7436}{eV}$, or 7.4 keV.

*Copper:* $10.2 \times 28^2 = \qty{7997}{eV}$, or 8.0 keV.

*Compare with the measured values.* They are 7.478 and 8.048 keV [@nistxray2026]. The simple formula is 0.6 percent too low in both cases.

*Read it.* The two lines are 0.57 keV apart. A detector that sorts X-rays by energy can part them.
:::

::: figure fig:flm-coin-fig {fig=a3-06-coin-under-x-rays width=0.95}
What one expects from an alloy of copper and nickel. The places are computed from @eq:flm-moseley. The heights and widths are invented, a model.
:::

These lines come from deep inside the atom. Bonds are a matter of the outer electrons, so it makes no difference if the nickel is in an alloy or in a salt. Nothing has to be broken into atoms first.

But the rays see the skin only. An X-ray that starts deep in the metal is swallowed on its way out. This is a trap with coins. By the rules of the European Union the middle of a one-euro coin has three layers: copper with nickel outside, pure nickel inside. Its ring is an alloy of copper, zinc and nickel [@eucoins2014].

::: figure fig:flm-skin {fig=a3-06-x-rays-see-the-skin width=0.95}
The middle of a coin with layers, cut open in the drawing only. Rays from the outer layer come back. Rays from the core are swallowed on the way. The layers are not to scale.
:::

So the answer "75 percent copper, 25 percent nickel" is true for the skin and false for the coin. The five-cent coin of the United States is made of the same alloy all through [@usc5112]. From the outside the two look alike, for the eye and for the X-rays.

::: check chk:flm-wrong-atom
1. Name the disturbance in each case of @fig:flm-check-name, and a test for it.
2. Two lines of zinc give 0.50 and 0.49 mg/L, and each reading trembles by 0.01. Is there a neighbour?
3. Which energy has the first X-ray line of zinc, with $Z = 30$?
4. Why does copper wire give the same X-ray line as copper in a blue salt?
:::
