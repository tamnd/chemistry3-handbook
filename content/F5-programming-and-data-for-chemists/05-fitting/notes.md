---
title: Notes
---

## History

::: note {for=history}
The table of run 26 is by Farrington Daniels and Elmer Johnston, 1921 [@daniels1921]. They had no computer. They drew a smooth curve through their readings by hand, took the pressures from it at round times, and computed the constant from the logarithms. Our program does the same work in less than a second, and it also inherits their decisions, because we only have the numbers that they printed.

Francis Anscombe published his four sets of numbers in 1973. All four have the same straight line and the same $r^2$, and only one of them is a line with some scatter [@anscombe1973]. We know the sets from a handbook on the web, and we did not open his paper.
:::

## For teachers

::: note {for=teachers}
Two steps by hand (@sec:cur-two-steps) are worth ten minutes in every class, with or without computers. A learner who has filled the two tables knows that a fit is only a small sum, done again and again. Four people can share the four rows.

The fog can be played too. One learner closes the eyes and may ask only for the slope at the place where he "stands" on a curve that another one holds. He says how far he goes. After three rounds the class talks about the valley behind the ridge. Do this at a table with a finger on paper, and not by walking about.

@lab:cur-cup-for-an-hour is not yet tested by a person. It fits into two lessons if the cups are filled at the start of the first one. Each group fits its own cup, and then all the constants go onto the board. Their scatter is @sec:cur-names-in-a-bag with your own data.

For a short course take the start of @sec:cur-one-number up to the two steps by hand, then @sec:cur-more-than-one-valley and @sec:cur-names-in-a-bag, and leave out all listings.
:::

## Where the numbers come from

- *Outputs.* All outputs are from runs of the programs in `examples/F5/cmd`, with Go 1.26.5 on a server with Linux and a processor of the kind amd64. All of them were computed a second time with a program in Python that shares no code with them, and they agree. The one exception is the 67,084 of @ex:cur-lost, which is made by rounding: the second program gives 66,214 there.
- *Simulated runs.* The 4000 runs of @sec:cur-equal-errors and the 100,000 of @ex:cur-next-point use chance numbers with a bell curve and equal errors of 0.02. The numbers in the table of @ex:cur-next-point were also computed with a formula, without chance. The run of the second student in @sec:cur-which-two is a single one, and another one would give other numbers inside the same ±.
- *Run 26.* The pressures were read by the authors from a smooth curve, and the pressure at the start of the reaction is computed from the one at the end [@daniels1921]. So the ± of our fits is too small. The page has the numbers of the table only.
- *The enzyme.* The 18 runs and the value $31 \pm 3$ µmol/L are from the paper and its data [@frere2023]. We use each sixth reading. The start of each run comes from its last absorbance, as in P4 Chapter 11.
- *Invented.* The four points of @sec:cur-one-number, the points of the figures for the checks, the student with the glowing sample, and the reports in the exercises. The table of the cup is computed.
- *More to try.* The National Institute of Standards and Technology of the USA has a public collection of sets for testing programs that fit curves, each with certified answers. They are made to be difficult. We print none of the readings, because a notice of copyright stands on them. Look for "StRD nonlinear regression", and send your own program there.

## Where it goes

Chapter 6 fits peaks, and there two numbers are tied as soon as two peaks touch. Chapter 7 finds the frequencies of many waves at once, without any start. Chapter 8 lets the model itself be a set of reactions that a program must solve in small steps. The weights of single points and the end that nobody knows have their home in P4 Chapter 3.

## Talk about it

1. A program finds a good curve in a second. What did people think about while they did the same by hand for an afternoon?
2. In a group each person fits the same data and may choose the model. Should the report show all the results or only the best one?
3. "The computer says ± 0.004." Who is responsible for this number?
