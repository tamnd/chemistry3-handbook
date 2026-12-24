---
title: How Long?
---

## Four ends of a molecule {#sec:mvl-four-ends}

Until now nothing happened to our molecule. It only moved house. But a leaf that falls in autumn is gone in a few years, and a plastic cup beside it is not. Both can be reached by the air, the water and the sun. What makes the difference?

A molecule in nature can end in four ways (@fig:mvl-four-ends).

::: figure fig:mvl-four-ends {fig=e2-02-four-ends width=1}
Four things that take a molecule apart outdoors, and what each of them needs. A drawing.
:::

- *Light.* It can break a bond, if the molecule takes it in. Most molecules let the light of the sun pass, and then nothing happens. The sun reaches only the upper side of a leaf, the upper millimetre of the ground and the upper metres of clear water.
- *Water.* It can take the place of an atom in the molecule, for example of a chlorine atom. It is everywhere, and for many molecules it is slow. The pH matters.
- *The radical OH.* It is the cleaning agent of the air. It takes a hydrogen atom from nearly everything that has one. There is little of it, and only by day. Chapter 3 shows where it comes from.
- *Living things.* Bacteria and fungi in the soil and the water take apart what they can use as food, and some things besides. They have enzymes, warmth permitting and water permitting. In the soil they do most of the work.

Each of the four needs something at the molecule to get hold of. A sugar has it everywhere. A ring with chlorine atoms on all sides offers little.

::: definition def:mvl-persistence (Persistence) {lean="none: a definition"}
The **persistence** of a substance is how long it lasts in one part of nature until it has been changed into something else. It is given as a half-life for a *named place*: in the air, in water, in a soil, in the mud of a lake.
:::

If each molecule has the same chance to be changed on each day, the amount falls as in @sec:fas-first-order: one half after each half-life. Let $n$ be the number of half-lives. Then the share $(1/2)^n$ is left.

When several things work at the same time, their *rates* add, and not their times. If light and bacteria each take one percent in a day, both take two percent in a day, and it lasts half as long:

$$ \frac{1}{t_{1/2}} = \frac{1}{t_\mathrm{light}} + \frac{1}{t_\mathrm{water}} + \frac{1}{t_\mathrm{OH}} + \frac{1}{t_\mathrm{life}}. $$ {#eq:mvl-rates-add}

So the *fastest* way out decides, and a molecule lasts long only when all four are slow. It is the opposite of the chain of Chapter 1, where the slowest box decided (@sec:wdg-two-tubs). There the boxes stood one behind the other. Here the doors stand side by side.

## One molecule, and a range from 22 to 6000 {#sec:mvl-range}

How long does DDT last? In the years from 1982 to 1993 laboratories in fourteen countries, most of them warm, did the same experiment. They put DDT with marked carbon atoms into a soil outdoors and measured what was left [@atsdrddt2022].

::: figure fig:mvl-range {fig=e2-02-range-of-a-half-life width=1}
Half-lives of DDT and its first products, on a scale of powers of ten. In the soils of warm countries they were measured, from 22 to 365 days, and in one strongly acid soil in Brazil one half was not yet gone after 672 days. The bar for the temperate zone puts earlier reports together. The values for light and for OH are estimates. All from the profile of the ATSDR [@atsdrddt2022].
:::

In a soil in the Sudan one half was gone after 22 days. In a soil in China it took 365 days. In a strongly acid soil in Brazil it took more than 672 days, and then the experiment was over. For the temperate zone the profile gives 837 to 6087 days, and that is 2.3 to 17 years. It is one molecule in all of them (@fig:mvl-range).

So "the half-life of DDT" does not exist. There is one for each place. Heat, water, acid, light and the kind of life in the soil are all in it. If you read a single number, ask: where, and at what temperature?

And now a surprise. Why was it so fast in the warm countries? You think of busy bacteria. They had a part in it. But the profile says that the main loss there was into the *air* [@atsdrddt2022]. The DDT was not dead. It had left.

::: example ex:mvl-two-doors (Gone from the field)
In a warm soil a half-life of 22 days is measured. Suppose that the DDT in this soil would be taken apart with a half-life of one year if none could fly away. This year is our assumption, and nobody measured it there. How much of the loss went into the air?

A guess first: 22 days are much less than a year, so nearly all.

The sum: by @eq:mvl-rates-add, $1/22 = 1/365 + 1/t_\mathrm{air}$. This gives $t_\mathrm{air} = 23.4$ days. The share of the air in the loss is $22/23.4 = 0.94$.

*What this means:* the field is clean after a year, and 94 percent of what was in it is somewhere else, whole. A half-life that was measured in a field counts two things together: what was taken apart, and what went away. Only the first one is an end.
:::

This is one of the most useful questions in the whole subject, so let us print it once more. *Taken apart, or gone away?* The person who writes "it disappears within a month" often does not say.

## What is left after ten years {#sec:mvl-ten-years}

::: example ex:mvl-ten-years (Ten years with 365 days, one year with 22)
How much is left after ten years if the half-life is 365 days? And how much after one year if it is 22 days?

A guess first: you know that $2^{10}$ is about a thousand.

The sum: ten years are ten half-lives, and $(1/2)^{10} = 1/1024$. About one thousandth is left. For the second soil, one year has $365/22 = 16.6$ half-lives, and $(1/2)^{16.6} = 1.0\times 10^{-5}$. One hundred-thousandth is left.

*What this means:* a tonne becomes a kilogram in the first soil, and that kilogram is still much for something that is measured in nanograms. In a field of the temperate zone with a half-life of 17 years, two thirds of the tonne are still there after ten years.
:::

::: figure fig:mvl-ten-half-lives {fig=e2-02-ten-half-lives width=1}
What is left of DDT and its products in four soils over ten years, on a scale of powers of ten. On such a scale a constant half-life is a straight line. Computed from four half-lives in the profile [@atsdrddt2022].
:::

Straight lines are what the formula gives. A real soil is not so tidy. In the experiments the second half took longer than the first one [@atsdrddt2022]. What flies away easily has flown, and what is left sits deep in the brown matter. So a line that you draw from the first months will promise too much.

*And what comes after?* When DDT loses one hydrogen and one chlorine atom, DDE is made. It is a molecule of nearly the same size, with $\log K_\mathrm{ow} = 6.51$, and in many places it lasts longer than its parent. "Changed into something else" is an end for the first molecule. It is not always an end of the story. For this reason the studies count the sum of DDT and its products.

At some hours light helps. In water DDT itself takes in hardly any sunlight, and the profile estimates more than 150 years. For DDE it gives one day in summer and six days in winter, in clear water near the surface.

::: check chk:mvl-last
@fig:mvl-check-last shows what is left of two substances in one soil.

1. Read both half-lives.
2. Of which one is more left after 60 days, and by what factor?
3. Substance A goes into the air and stays whole there, and B is taken apart by bacteria. Which of the two would you rather find in a report on the state of the *soil*, and which in a report on the state of the *earth*?
:::

::: figure fig:mvl-check-last {fig=e2-02-check-last width=1}
For @chk:mvl-last. Two substances in one soil. The numbers are invented.
:::
