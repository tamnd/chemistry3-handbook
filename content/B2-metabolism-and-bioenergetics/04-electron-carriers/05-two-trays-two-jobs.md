---
title: Two Trays, Two Jobs
---

## One phosphate apart {#sec:nad-one-phosphate}

There is a second carrier with the same ring. Its name is *NADP⁺*, and its full form is NADPH. The P stands for one more phosphate. It hangs far away from the working ring, on the sugar beside the adenine (@fig:nad-two-trays) [@wikipedianadp2026].

::: figure fig:nad-two-trays {fig=b2-04-two-trays width=1}
NAD⁺ and NADP⁺ as building sets. The working ring at the left is the same. The additional phosphate is at the other end.
:::

What does this phosphate do for the chemistry? Nothing! The ring takes the same hydride at the same carbon atom. The standard potential is the same, −0.320 V. Even the light is the same, so an instrument cannot tell NADH from NADPH [@blacker2016].

*Then what is it for?* It is a label for the enzymes. An enzyme whose groove has a positive charge at the right spot holds NADP⁺ and lets NAD⁺ go. Another enzyme has a negative charge there, as the aspartate in @fig:nad-pocket, and it keeps the phosphate out. We measured it: the two oxygen atoms of this aspartate are 2.5 and 2.7 Å from the two OH of the sugar. For a phosphate there is neither room nor welcome.

Look what a cell wins by this. It has two crowds of trays that do not mix. It can keep one of them empty and the other one full, *in the same water*.

## A cell moves the rungs {#sec:nad-real-potential}

What does "full" mean in volts? In P7 you saw that a potential depends on how much there is of both forms (@law:nst-one-electrode). For a carrier, this is all we need:

$$ E = E^{\circ\prime} + \frac{RT}{nF}\,\ln\frac{[\text{empty}]}{[\text{full}]} . $$ {#eq:nad-real-potential}

If both forms are equally many, the logarithm is zero, and the rung stands where the table has it. With many empty trays, $E$ goes up in number and down in our drawing: such a crowd takes electrons gladly and hardly gives any. With many full trays it is the other way round.

At body temperature and for two electrons, each factor of ten moves the potential by $2.303\,RT/2F$ = 30.8 mV. For one electron it is twice as much, 61.5 mV. (Strictly, $E^{\circ\prime}$ itself belongs to 25 °C. We use it at 37 °C as well, and with two digits this does no harm.)

::: figure fig:nad-empty-full {fig=b2-04-empty-and-full width=1}
The real potential of a carrier with $E^{\circ\prime}$ = −0.320 V at 37 °C, from full on the left to empty on the right. One line serves both carriers. The marks are the three crowds of this section.
:::

::: example ex:nad-real-ratio (NAD in two rooms)
In the cytosol there are about 1000 NAD⁺ for each NADH, and in the mitochondrion about 10 [@borst2020]. Where do the two crowds stand?

*Solution.* With @eq:nad-real-potential:

- cytosol: $-0.320 + 3 \times 0.0308 = -0.228$ V;
- mitochondrion: $-0.320 + 1 \times 0.0308 = -0.289$ V.

*Check.* Both are lower in our drawing than the table says, for in both rooms most trays are empty. In the mitochondrion a review also gives about one tray in ten as full [@mookerjee2021]. Other sources have 700 to 1 for the cytosol [@wikipedianad2026]. With 700 the result is −0.232 V. So a careless ratio costs only 5 mV, and the logarithm forgives a lot.
:::

::: example ex:nad-two-jobs (A crowd that is full)
For NADPH a table gives a real potential of −0.370 V [@wikipediahalfreactions2026]. How many full trays are there for each empty one?

*Solution.* The potential has moved by $-0.370 - (-0.320) = -0.050$ V. Turn @eq:nad-real-potential around:
$$ \frac{[\text{NADPH}]}{[\text{NADP}^+]} = e^{\,2F \times \qty{0.050}{}/RT} = e^{\,2 \times \qty{96.485}{} \times \qty{0.050}{}/\qty{2.579}{}} = 42 . $$

*Check.* With 30.8 mV for a factor of ten, 50 mV is $10^{1.63} = 42$. The table itself says "around 50", and that would be 52 mV. The two agree as well as two rounded numbers can.
:::

::: check chk:nad-real-potential
@fig:nad-check-real has the line of a carrier for **one** electron, at 37 °C.

1. What is its $E^{\circ\prime}$?
2. How steep is the line, in mV for each factor of ten? Why is it not 30.8?
3. The cell has 100 empty ones for each full one. What is $E$?
:::

::: figure fig:nad-check-real {fig=b2-04-check-real-potential width=0.97}
For @chk:nad-real-potential. The potential of a carrier against the number of empty ones for each full one.
:::

## Two directions at once {#sec:nad-two-jobs}

Now put the two crowds side by side. In the cytosol NADPH stands at −0.370 V, and NAD⁺ with its few NADH at −0.228 V. The gap is 0.142 V. If a hydride went from NADPH to NAD⁺, it would release

$$ 2 \times \qty{96.485}{} \times \qty{0.142}{} = 27\ \mathrm{kJ/mol}. $$

And in the table both carriers have the *same* number. All of these 27 kJ/mol come from the crowds, and nothing from the ring.

What does the cell do with two crowds? It works in two directions at the same time.

- **NAD⁺, mostly empty, collects.** It takes electrons from fuels. A crowd of empty hands makes even a stubborn giver give. The full trays go to the breathing chain.
- **NADPH, mostly full, builds.** To make a fat from smaller pieces, electrons must be pressed *into* carbon atoms. This needs a giver with a push. Chapter 13 fills these trays with electrons from sugar, and Chapter 12 fills them with light.

::: figure fig:nad-map {fig=b2-04-map-the-trays width=1}
The map of this volume. The signs show where trays are filled, and which ones.
:::

A cell with only one kind of tray would have to choose. If it kept the crowd full, no fuel could get rid of its electrons. If it kept it empty, nothing could be built. One more phosphate saves it from the choice. It is a label, and a label is paid for once.

::: example ex:nad-malate (A stubborn giver)
Malate should give its electrons to NAD⁺ (Chapter 7 needs this). Malate stands at −0.17 V and NAD⁺ at −0.32 V. Can it work?

*Solution.* In the table it cannot: the step of −0.15 V costs +28.9 kJ/mol. Now take the cytosol, with 1000 NAD⁺ for each NADH. The balance is reached when both pairs have the same real potential. For malate this means −0.2277 V, which is 0.0577 V more negative than in the table. By @eq:nad-real-potential,
$$ \frac{[\text{oxaloacetate}]}{[\text{malate}]} = e^{-2 \times \qty{96.485}{} \times \qty{0.0577}{}/\qty{2.579}{}} = \qty{0.013}{} . $$

*Check.* So one molecule in 75 is oxaloacetate, and that is enough if the next enzyme takes it away at once. With as many NADH as NAD⁺ it would be one in 75,000. The empty crowd makes the difference between a trickle and nothing.
:::

You have two tools now. The ladder says what a step is worth when nobody has filled or emptied anything. The ratio says how far a cell has moved the rung. Whoever uses the first and forgets the second will find many reactions of life "impossible". They have been running for a long time.
