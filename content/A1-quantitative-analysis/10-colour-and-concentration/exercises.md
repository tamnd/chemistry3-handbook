---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture, or numbers from somebody else. Three stars can take an evening, and each of them has a hint in the solutions. A pencil and a calculator are enough. All of them are sums and plans on paper, and nobody has to mix anything.

## First steps

::: exercise exr:bee-there-and-back {level=1 kind=computation}
Go along the ruler in both directions.

1. Liquids let 79, 3.2 and 0.50 percent of the light through. What are their absorbances?
2. Liquids have absorbances of 0.15, 0.75 and 2.2. How much light do they let through?
3. Which of the six would you measure as it is, and which would you change first?
:::

::: exercise exr:bee-three-filters {level=1 kind=computation}
Three grey filters let 50, 40 and 25 percent of the light through. You put all three into one beam.

1. How much light comes out at the end? Do it once with the lights and once with the absorbances.
2. Does it matter which filter stands first?
3. You want exactly a tenth of the light, and you may take two of the three. Which two?
:::

::: exercise exr:bee-iron-orange {level=1 kind=data}
Iron(II) in water has nearly no colour. With a helper molecule, *o*-phenanthroline, it becomes orange-red. Harvey's book gives a calibration line for it, at 510 nm and with $c$ in mg/L: $A = 0.0006 + 0.1817\,c$ [@harveyac21spec].

A laboratory thins a sample of water, 5.00 mL to 25.0 mL, and reads $A = 0.482$ (invented). How much iron is in a litre of the water? Is the 0.0006 of any importance here?
:::

## Two ideas at once

::: exercise exr:bee-two-dyes {level=2 kind=computation}
A green solution has two metals in it, chromium(III) and cobalt(II). No light belongs to one of them only. So you measure at two wavelengths. The coefficients and the readings are from an exercise in Harvey's book [@harveyac21spec], and @fig:bee-problem-two-dyes has them as bars. The cell is 1 cm wide.

| | $\varepsilon$ of $\ce{Cr^3+}$ | $\varepsilon$ of $\ce{Co^2+}$ | $A$ of the mixture |
| --- | ---: | ---: | ---: |
| 400 nm | 15.2 | 5.60 | 0.336 |
| 505 nm | 0.533 | 5.07 | 0.187 |

1. Write @eq:bee-sum for each of the two wavelengths. How many unknown numbers are there?
2. Solve the two equations.
3. A friend measures at 400 nm only and says: "It is all chromium." How far off is his result?
4. Why would 400 nm and 410 nm be a bad pair?
:::

::: figure fig:bee-problem-two-dyes {fig=a1-10-problem-two-dyes width=1}
For @exr:bee-two-dyes. Above: how strongly each metal takes the two lights, in L/(mol cm). Below: what the instrument read for the mixture. Numbers from [@harveyac21spec].
:::

::: exercise exr:bee-find-the-lie {level=2 kind=data}
@fig:bee-lie is a page from a notebook about the yellow dye, in a cell of 1 cm at 426 nm. The writer has drawn a straight line from the first point to the last one and read the unknown from it.

1. What is odd about the column "absorbance"?
2. The page has one lie, and nobody told it on purpose. Which word is wrong?
3. What is the concentration of the unknown? By how many percent was the writer wrong?
:::

::: figure fig:bee-lie {fig=a1-10-problem-lie-ten width=1}
For @exr:bee-find-the-lie. A page from a notebook. The readings are computed for the slope 0.053 L/(mg cm).
:::

::: exercise exr:bee-old-colorimeter {level=2 kind=computation}
With an old colorimeter you compare a known solution of 40 mg/L with a sample. You thinned the sample before, 10 mL to 50 mL. The halves of the circle are equal when the known solution is 25 mm thick and the thinned sample 32 mm.

1. What is the concentration in the sample itself?
2. Each depth can be off by 1 mm (take this as one standard uncertainty). What is the uncertainty of your result?
3. The scale is read to 0.1 mm. Does it help you to buy one that is read to 0.01 mm?
:::

::: exercise exr:bee-blue-water {level=2 kind=estimation views=true}
A glass holds 250 mL of water with a little of the blue food colour E 133 in it. The water is so pale that you must look at it from the side of a long tube to see the colour: at 630 nm a tube of 10 cm has $A = 0.10$. The coefficient is $\varepsilon = 129{,}000$ L/(mol cm), and the molar mass is 792.84 g/mol.

1. *What you see.* How much of the red light comes through the tube?
2. *The particles.* How many molecules of the dye are in the glass? How many molecules of water are there for each of them? (One litre of water has 55 mol.) Say in one sentence how you would draw this.
3. *The symbols.* What is the mass of the dye in the glass? Could your kitchen scale see it?
:::

::: exercise exr:bee-beside-the-brown {level=2 kind=data}
Somebody has put methylene blue into brown water to see where the water flows. You want to know how much of the dye is in a bottle. The table has the absorbance of 10 µmol/L of the dye in 1 cm, from [@prahlmb], and that of the brown water by itself, which is invented.

| Wavelength (nm) | 450 | 612 | 664 | 686 | 740 |
| --- | ---: | ---: | ---: | ---: | ---: |
| the dye | 0.012 | 0.381 | 0.740 | 0.272 | 0.004 |
| the brown water | 0.30 | 0.10 | 0.08 | 0.07 | 0.05 |

1. At each wavelength, how large is the brown in percent of the dye?
2. You have only the bottle and no clean brown water, so there is no blank. Which wavelength do you take, and how wrong is the result?
3. You also read the bottle at 740 nm, and you subtract this number from the reading at your wavelength. How wrong are you now? What have you assumed about the brown?
:::

::: exercise exr:bee-good-enough {level=2 kind=context}
A small factory makes a blue drink and may not put more than 100 mg/L of the dye into it. (The limit is invented.) The foreman compares each batch with a known solution, in two equal glasses, by eye. One match scatters by 8 percent. He does five matches and takes the mean.

1. Monday: 88 mg/L. Can he let the batch go?
2. Tuesday: 97 mg/L. And now?
3. Somebody wants to sell him an instrument that scatters by 0.5 percent. For which of the two days is it worth its price? What could the instrument do wrong that the eye would not?
:::

::: exercise exr:bee-dichromate-share {level=2 kind=data}
In @lab:bee-five-strengths the shares of the two ions came from the report. Now compute them. In a kilogram of the strongest solution are 100.713 mg of $\ce{K2Cr2O7}$, with a molar mass of 294.185 g/mol. The equilibrium constant, for amounts in mol/kg, is
$$ K = \frac{[\ce{Cr2O7^2-}]}{[\ce{HCrO4^-}]^2} = \qty{32.9}{} \text{ kg/mol} . $$

1. How many moles of chromium are in a kilogram? Think of the formula of the salt.
2. Let $h$ be the amount of $\ce{HCrO4^-}$. Write the sum of the chromium with $h$ and $K$, and solve for $h$.
3. What percentage of the chromium is in $\ce{Cr2O7^2-}$? Do the same for the weakest solution, 20.180 mg.
4. The salt gets five times stronger. Does the share get five times larger, too?
:::

## An evening each

::: exercise exr:bee-best-darkness {level=3 kind=derivation}
An instrument has the same error $\Delta T$ at each darkness. Find the absorbance at which the relative error of the concentration is smallest, and do it in three ways:

1. with a table: compute $T \cdot A$ for $A = 0.2, 0.4, 0.5, 0.6$ and $0.8$;
2. with a derivative. Write $T = \mathrm{e}^{-x}$, and find the largest value of $x\,\mathrm{e}^{-x}$;
3. for the photon counter, whose error is $\Delta T = k\sqrt{T}$. How far does the best place move?
:::

::: exercise exr:bee-how-dark-inside {level=3 kind=derivation}
You buy an instrument, and you want to use it up to $A = 2$ with an error of less than 1 percent of the absorbance.

1. Show that for a small share of stray light the reading is too low by about $0.434\,s\,(10^A - 1)$.
2. How large may $s$ be? What absorbance does the instrument show when you put something black into it?
3. For $s = 1$ percent, how large may $A$ be with the same demand of 1 percent? Try it out with @eq:bee-stray.
:::

::: exercise exr:bee-half-and-half {level=3 kind=derivation}
A dye is a weak acid HA with the constant $K_\mathrm{a}$, in pure water. You measure at a colour that only HA takes.

1. Show that exactly half of the dye is HA when its concentration is $c = 2K_\mathrm{a}$.
2. For the dye of @ex:bee-thin-a-dye, compute the share of HA at $c$ = 2, 5 and 10 in units of $10^{-5}$ mol/L. Does the line of $A$ against $c$ bend up or down?
3. Now a buffer holds $[\ce{H+}]$ at $1.0 \times 10^{-5}$ mol/L. What is the share of HA at the three concentrations? What has happened to the line, and what has it cost?
4. Somebody has a stock with 0.010 mol/L of the dye. He thins it a thousand times with pure water, reads the absorbance, divides by the coefficient of HA and multiplies by a thousand. What does he get?
:::

::: exercise exr:bee-sunglasses {level=3 kind=estimation}
A pair of sunglasses takes 85 percent of the light. (No sunglasses are made for looking at the sun, however dark they are.) From the number 85 one would expect a world that is nearly black. But with the glasses on you can read a newspaper on a bench in the park.

1. What is the absorbance of the glasses?
2. Suppose that an eye notices a step when the light changes by 5 percent. How many such steps are in the glasses? How many are in a filter that lets a thousandth through?
3. Explain in three sentences why "85 percent less" does not look like 85 percent of the way to black. Which scale of @fig:bee-ruler is nearer to what an eye reports?
:::

::: exercise exr:bee-plan-for-a-bend {level=3 kind=context views=true}
You have a green food colour, water, flasks, a pipette, a cell of 1 cm and one of 2 cm, and an instrument with a slit that can be set to 2 or 20 nm. Your line bends above $A = 1$. Plan an afternoon with at most six more readings, and find out why.

1. Write the six readings as a table, with the solution, the cell and the slit. Which one do you do first, and why?
2. For each of the three causes, draw what you would *see* on the paper with the points.
3. For each of the three, say in one sentence what the *particles* or the photons do.
4. For each of the three, write the *formula* that explains it. For one of them a single formula in this chapter is not enough. Which?
:::
