---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture that you have to read with care. Three stars can take an evening, and each of them has a hint in the solutions. You need a pencil and a calculator, and for one problem a spreadsheet. Where numbers are invented, the problem says so.

## First steps

::: exercise exr:avg-five-chains (Five chains) {level=1 kind=computation views=true}
@fig:avg-problem-five shows a tiny sample. Each bead stands for 10 kg/mol.

::: figure fig:avg-problem-five {fig=m1-03-problem-five-chains width=0.9}
Five chains. The beads can be counted.
:::

1. Write the picture as a list of molar masses.
2. Compute $M_\mathrm{n}$, $M_\mathrm{w}$ and $\text{Đ}$.
3. The longest chain gets lost. Compute all three again. Which number has changed most?
4. You put a finger on one bead without looking. How likely is it that the bead sits in the longest chain?
:::

::: exercise exr:avg-which-average (Which average?) {level=1 kind=context}
Four people have a number for the same sample. Which average does each of them have? Say what the signal grew with.

1. Ana titrates the acid groups. Each chain of her polymer has one of them, at one end.
2. Ben sends a laser through a thin solution and measures the light that goes off to the side.
3. Chi lets the solution push against a wall and reads the height of a column.
4. Dan measures how long the solution needs to run through a narrow glass tube.
5. Ana, Ben and Chi have 24,000, 50,000 and 25,000 g/mol. Is one of them wrong? Between which two numbers would you look for Dan's?
:::

::: exercise exr:avg-read-the-calibration (Three peaks on old paper) {level=1 kind=data}
A laboratory sends a mixture of three narrow samples through the column of 1972. @fig:avg-problem-three-peaks is the paper of the recorder. The sample is invented. The calibration is the real one, @eq:avg-calibration.

::: figure fig:avg-problem-three-peaks {fig=m1-03-problem-three-peaks width=0.95}
Three peaks. One count is 5 mL.
:::

1. Read the three counts. Which peak has the longest chains?
2. Compute the three molar masses.
3. How many millilitres lie between the first peak and the last?
4. A fourth sample leaves at count 29. What do you write into the report?
:::

::: exercise exr:avg-two-bottles (Two bottles into one) {level=1 kind=computation}
Bottle A has $M_\mathrm{n} = 20{,}000$ and $M_\mathrm{w} = 40{,}000$ g/mol. Bottle B has 60,000 and 120,000 g/mol. Somebody melts together 1 part of A and 3 parts of B, by mass. The numbers are invented.

1. What are the two averages of the mixture?
2. What is its dispersity? Compare it with the dispersities of A and B.
3. Can a mixture ever be narrower than both of its parts?
:::

## Two ideas at once

::: exercise exr:avg-three-crowds (Judge three drawings) {level=2 kind=data views=true}
@fig:avg-problem-three-crowds shows three crowds of six chains. All beads are alike, and each stands for 5 kg/mol.

::: figure fig:avg-problem-three-crowds {fig=m1-03-problem-three-crowds width=1}
Three crowds. Count the chains, and then count the beads.
:::

1. Which crowds can an osmometer tell apart?
2. Which crowds can scattered light tell apart? Compute the mass average of each.
3. A label says "$M_\mathrm{n} = 20{,}000$, $\text{Đ} = 1.02$". Which drawing belongs to it?
4. Draw a fourth crowd of six chains with the same number of beads and a dispersity that is still larger than that of all three. What is the largest one possible, if each chain has at least one bead?
:::

::: exercise exr:avg-two-peaks (Two hills) {level=2 kind=data}
A sample gives the hill of @fig:avg-problem-two-peaks. The sample is invented. The left part of the area is 30 percent of the whole.

::: figure fig:avg-problem-two-peaks {fig=m1-03-problem-two-peaks width=0.95}
One sample, one run, two tops.
:::

1. Take each hill as a sort of chain with one molar mass, the one at its top. Compute both averages and the dispersity.
2. How many percent of the *chains* are in the left hill?
3. The buyer had asked for "about 74,000 g/mol, mass average". He has got it. Why may he still complain?
4. Give two stories of how such a sample can come about.
:::

::: exercise exr:avg-lost-tail (The filter) {level=2 kind=context}
Before a solution runs into a column, it goes through a fine filter. One day the holes of the filter were too fine, and the longest coils of our bottle stayed in it. @fig:avg-problem-lost-tail shows the two curves. The loss is invented: all chains above 145,000 g/mol are gone, and these are 6.3 percent of the mass.

::: figure fig:avg-problem-lost-tail {fig=m1-03-problem-lost-tail width=0.95}
The measured curve of SRM 1475, and the same curve after a bad filter. The loss is invented, and the rest is measured.
:::

1. Use the table of eight strips (@fig:avg-eight-strips) without its last line. What are the two averages now? (Divide by the mass that is left.)
2. Which average has suffered more, and why?
3. The number average has fallen too, although almost no *chain* is missing. How can that be?
4. The trace looks normal. How could the laboratory have noticed the loss?
:::

::: exercise exr:avg-only-two-lengths (Only two lengths) {level=2 kind=derivation}
A sample has as many chains of the molar mass $M$ as of $kM$, with $k > 1$.

1. Show that $\text{Đ} = 2(1 + k^2)/(1 + k)^2$.
2. What is $\text{Đ}$ for $k = 2$, 10 and 100? Which value does it come near when $k$ grows without end?
3. Use @eq:avg-scatter to explain in words why it cannot go beyond this value.
4. Now let the two sorts have equal *masses*. Show that $\text{Đ} = (1 + k)^2/(4k)$. Does this one have an end?
:::

::: exercise exr:avg-branched (A bush in the column) {level=2 kind=context}
Two samples of polyethylene leave the column at the same count. The calibration was made with straight chains, and it gives 60,000 g/mol for both. Light, sent through each solution, gives 61,000 g/mol for sample P and 95,000 g/mol for sample Q.

1. Which sample is made of straight chains? How do you know?
2. What must be true of the chains of the other one?
3. Look again at the count of the ends in @sec:avg-two-ends. What would the line on the methyl groups say for sample Q, compared with P?
4. A report says: "Q has 60,000 g/mol, by gel." Rewrite this sentence so that it is honest.
:::

::: exercise exr:avg-osmometer-stop (Where the pushing ends) {level=2 kind=estimation}
You have an osmometer in which you can read the height of the column to 1 mm of water. One millimetre presses with 9.8 Pa. Your solution has 5 g/L, at 298 K. Use @eq:avg-osmosis, although it is only right for the thinnest solutions.

1. For which molar mass is the column just 1 mm high?
2. You want a number that is good to 5 percent. Up to which molar mass can you go?
3. What sets the limit on the other side, for short chains?
4. Brown and Verdier went up to 355,000 g/mol. Name two things that they could do better than you.
:::

::: exercise exr:avg-srm-706 (Two careful numbers) {level=2 kind=data}
The certificate of the polystyrene SRM 706 has $M_\mathrm{w} = 257{,}800$ g/mol by light, with a standard deviation of the mean of 930, and $M_\mathrm{w} = 288{,}100$ g/mol by the centrifuge, with 9600 [@nbs706]. The osmotic pressure gave $M_\mathrm{n} = 136{,}500$ g/mol.

1. How far apart are the two mass averages, in percent of the smaller one?
2. How many combined standard deviations is this?
3. Between which two values does the dispersity lie, if you take the numbers as they are?
4. The certificate says that the true number average is not likely to be larger than 136,500. What does this do to your answer in 3?
5. One styrene unit has 104.15 g/mol. How many units has the mean chain, when each chain has a voice, and when each gram has one (by light)?
:::

## Longer ways

::: exercise exr:avg-never-smaller (Never the smaller one) {level=3 kind=derivation}
The text showed with a scatter that $M_\mathrm{w}$ is never below $M_\mathrm{n}$. Prove it again without the word "scatter".

1. Write $M_\mathrm{w} \ge M_\mathrm{n}$ without fractions, as a statement on the sums $\sum N_i$, $\sum N_i M_i$ and $\sum N_i M_i^2$.
2. Show that the difference of the two sides is $\tfrac12 \sum_i\sum_j N_i N_j (M_i - M_j)^2$.
3. When is it zero?
4. The next average in this family is $M_z = \sum N_i M_i^3 / \sum N_i M_i^2$. Why does your proof show at once that $M_z \ge M_\mathrm{w}$?
:::

::: exercise exr:avg-one-granule (Count the chains) {level=3 kind=estimation}
A pellet of the polystyrene SRM 706 weighs about 80 mg. Its number average is 136,500 g/mol, and one unit has 104.15 g/mol.

1. Guess: if you take all chains of one pellet, stretch them and lay them end to end, how far do they go? Round a town? Round the Earth? To the Moon?
2. How many chains are in the pellet?
3. Each unit adds two carbon atoms to the chain, and each of them adds 0.127 nm. How long is the mean chain when it is stretched?
4. How long is the whole line? Compare it with the way to the Sun, $1.5 \times 10^{11}$ m.
5. Which average did you need, and why would the other one give the wrong line?
:::

::: exercise exr:avg-eight-or-56 (Where does the ten percent come from?) {level=3 kind=data}
Eight strips gave $M_\mathrm{w} = 55{,}300$ g/mol, and 56 strips gave 50,000.

1. One strip of the eight must be guilty. Which one do you suspect? Say why before you compute.
2. Cut this strip at $\log M = 5.349$, where 97.3 percent of the mass lies below. What does the mass average become?
3. Now use all lines of the table (@sec:avg-real-curve) for this strip. How much of the difference is explained?
4. You may cut the curve into only eight strips. Where would you put narrow strips for a good $M_\mathrm{w}$, and where for a good $M_\mathrm{n}$?
:::

::: exercise exr:avg-smallest-share (How much dirt does one notice?) {level=3 kind=computation}
The certificate gives $M_\mathrm{n} = 18{,}310 \pm 360$ and $M_\mathrm{w} = 53{,}070 \pm 620$ g/mol. The number after ± is a standard deviation of the mean. A laboratory calls a change "seen" when it is larger than two of them.

1. Which share of the mass must be chains of 1000 g/mol, so that the number average shows it?
2. Would the mass average show the same share?
3. Which share must be chains of 1,000,000 g/mol, so that the mass average shows it?
4. Which of the two dirts is easier to see, each with its best average?
:::

::: exercise exr:avg-only-two-numbers (A thin certificate) {level=3 kind=context}
A supplier sends a sheet for a polymer. It has two numbers: "$M_\mathrm{w} = 210{,}000$ g/mol" and "$[\eta] = 98$ mL/g". Nothing else. The sheet is invented.

1. What do you know about the number average? What can you say with certainty?
2. Two buyers read the sheet. One makes bottles that must not break when they fall. The other makes packages for food, and he is afraid of small molecules that wander into the food. For whom is the sheet nearly enough? For whom is it nearly worthless?
3. Write an e-mail of at most five questions to the supplier. For each question say what you will do with the answer.
:::

::: exercise exr:avg-check-a-column (Monday morning) {level=3 kind=data}
A laboratory sends the same bottle, SRM 1475, through its column every Monday. For a year both averages came out the same, 16,800 and 50,000 g/mol with 56 strips. This Monday the whole trace has moved to the right by one millilitre, that is 0.2 counts (@fig:avg-problem-column). Nobody has changed the calibration in the computer. The story is invented, with the real curve and the real calibration.

::: figure fig:avg-problem-column {fig=m1-03-problem-check-a-column width=0.95}
The trace of the bottle on two Mondays, computed from the certificate and from the calibration of 1972.
:::

1. The computer reads each chain at the wrong count. By which factor does the molar mass change near count 36? Use @eq:avg-calibration.
2. Estimate both averages of this Monday. What happens to the dispersity?
3. On another Monday the mass average is right, and the number average is 8 percent too high. Has the column moved again? What do you look at first?
4. Why is it wise to use a sample with a broad curve for this test, and not a narrow one?
:::
