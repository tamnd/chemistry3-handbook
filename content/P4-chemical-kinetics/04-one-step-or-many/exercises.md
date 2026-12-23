---
title: Problems
---

One star is a first step. Two stars need two ideas, or a table. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. Numbers without a source are made up.

## First steps

::: exercise exr:ste-six-lines {level=1 kind=context views=true}
Take each line first as it stands, and ask if it can be one step.

- *(a)* $\ce{O3 -> O2 + O}$
- *(b)* $\ce{O + O3 -> 2O2}$
- *(c)* $\ce{2H2 + O2 -> 2H2O}$
- *(d)* $\ce{H + Br2 -> HBr + Br}$
- *(e)* $\ce{2Br + M -> Br2 + M}$, where M is any other molecule
- *(f)* $\ce{4NH3 + 5O2 -> 4NO + 6H2O}$

Say the molecularity and the rate law of each line that can be a step. Then change the view: draw the particles of one event for *(b)* and for *(e)*, before and after.
:::

::: exercise exr:ste-add-three {level=1 kind=computation}
Take these three steps as given: $\ce{2NO -> N2O2}$, then $\ce{N2O2 + H2 -> N2O + H2O}$, then $\ce{N2O + H2 -> N2 + H2O}$. What is the sum? Which substances are hidden, and is one of them a catalyst? The third step is made ten times as fast. What changes in the sum?
:::

::: exercise exr:ste-one-row {level=1 kind=derivation}
<!-- chb:allow Q002 A, B, C and I are letters for substances here and not boron, carbon and iodine -->
A list has the steps $\ce{A + B -> I}$ with $k_1$, its way back with $k_{-1}$, and $\ce{I + B -> C}$ with $k_2$. Make the table of steps. Write the rate equation of B. Why does B stand in two different terms with a minus sign?
:::

::: exercise exr:ste-three-at-low-pressure {level=1 kind=estimation}
On a high mountain, or in a vessel with a pump, the pressure is lower. How often is a third molecule near when two meet, at 10 kPa and 25 °C? At which pressure would a third one be there every second time, if the formula still held? Would you trust the formula there?
:::

## Two ideas at once

::: exercise exr:ste-ozone {level=2 kind=derivation}
@fig:ste-problem-ozone shows a list for ozone that falls apart by itself: $\ce{O3 <=> O2 + O}$ with $k_1$ and $k_{-1}$, and $\ce{O + O3 -> 2O2}$ with $k_2$. Make the table. Write the three rate equations. How often does each step run for $\ce{2O3 -> 3O2}$? Which sum never changes?
:::

::: figure fig:ste-problem-ozone {fig=p4-04-problem-ozone-steps width=1}
For @exr:ste-ozone. Two steps in their frames, the first with its way back.
:::

::: exercise exr:ste-wrong-constant {level=2 kind=computation views=true}
Three groups measured the constants of a ring, each group one side, in 1/s: $k_\mathrm{AB}$ = 2.0 and $k_\mathrm{BA}$ = 0.50; $k_\mathrm{BC}$ = 0.60 and $k_\mathrm{CB}$ = 1.2; $k_\mathrm{CA}$ = 0.40 and $k_\mathrm{AC}$ = 0.10. A fourth group finds $1 : 4 : 2$ for A, B and C at rest. Show that one constant at least must be wrong. Which group should measure again? Draw the ring at rest with the amounts of the fourth group and an arrow for each of the six streams, as wide as the stream. What does your drawing show at one look?
:::

::: exercise exr:ste-sums-that-stay {level=2 kind=derivation}
A helper E takes hold of S and lets it go, or turns it into P: $\ce{E + S <=> ES}$ and $\ce{ES -> E + P}$. Make the table with three columns. Find two sums of rows that are zero in every column, and say in words what each of them counts. Why is there no third one?
:::

::: exercise exr:ste-backward-1899 {level=2 kind=data}
At 683 K Bodenstein has 0.0659 for the forward constant of hydrogen and iodine, and 21.00 percent of the HI are split at the balance [@bodenstein1899]. Which constant do you expect for the way back? He found 0.00137. Then take pure HI with the concentration 1 of his units. In what time would half of it be gone if nothing came back? Does this moment ever come?
:::

::: exercise exr:ste-dead-twice {level=2 kind=context}
@fig:ste-problem-kill-two has four lists for $\ce{2A + B -> P}$. Check first that each of them adds up. Which of them are alive if the measured law is $r = k\,[\mathrm{A}][\mathrm{B}]$? Which are alive if it is $r = k\,[\mathrm{A}]^2[\mathrm{B}]$?
:::

::: figure fig:ste-problem-kill-two {fig=p4-04-problem-kill-two width=1}
For @exr:ste-dead-twice. Four lists for one equation. "Fast" with two arrows means that the step stays at its balance.
:::

::: exercise exr:ste-lost-atom {level=2 kind=context views=true}
<!-- chb:allow Q002 the third step has lost an atom, and the reader has to find it -->
Somebody gives you this list for burning hydrogen: $\ce{H + O2 -> OH + O}$, then $\ce{O + H2 -> OH + H}$, then $\ce{OH + H2 -> H2O}$. One atom gets lost. Find it with a table for the atoms: a column for each step, and a row for H and one for O. Repair the list, and draw the particles of the repaired step. Now let the first two steps run once and the third one twice. How many H atoms were there before, and how many are there after?
:::

## A long evening

::: exercise exr:ste-both-ways {level=3 kind=derivation}
A reaction $\ce{A <=> B}$ starts with 1.00 mmol/L of A and no B. At the start B grows by 0.12 mmol/L in a minute, and at the end there are 0.80 mmol/L of B. Find both constants. Show from the rate equation that the distance from the end falls like $e^{-(k_1+k_{-1})t}$. What is its half-life? Now begin with pure B, 1.00 mmol/L. What are the first slope and the half-life of the distance? A friend sees the half-life, writes $k = \ln 2/t_{1/2}$ and calls it the forward constant. How large is the error?
:::

::: exercise exr:ste-three-lists {level=3 kind=derivation}
For $\ce{2NO + O2 -> 2NO2}$ the law is $r = k\,[\ce{NO}]^2[\ce{O2}]$ (P2, @sec:fas-two-mechanisms). Here are three lists.

- *(1)* One step: $\ce{2NO + O2 -> 2NO2}$.
- *(2)* $\ce{2NO <=> N2O2}$, then $\ce{N2O2 + O2 -> 2NO2}$.
- *(3)* $\ce{NO + O2 <=> NO3}$, then $\ce{NO3 + NO -> 2NO2}$.

Say for lists 2 and 3 that the hidden substance is made as fast as it is used, and do not leave a term out. Find the rate of each list. Show that all three give the measured law when the hidden substance falls apart much more often than it reacts. In which mixtures would the lists give different orders? Plan two runs that could tell list 2 from list 3.
:::

::: exercise exr:ste-one-way-helper {level=3 kind=context}
A ring has the constants of @ex:ste-ring. A company sells a powder that makes $k_\mathrm{AB}$ ten times as large and changes nothing else. Compute the amounts that no longer change (they add up to 1). How large is the net stream from A to B, from B to C and from C to A? Why is this impossible at one temperature with nothing coming from outside? What must an honest powder do to $k_\mathrm{BA}$, and what are the amounts then?
:::

::: exercise exr:ste-numbers-of-1899 {level=3 kind=data}
Take the table of @lab:ste-the-iodide-of-1899. Fit a line to $\ln k$ of the way back against $1/T$, and find its slope in kJ/mol with an uncertainty. Do the same for $\ln K$, and for the logarithm of the ratio of the two measured constants. Which two of your numbers must be equal if detailed balance holds? By how many uncertainties do they differ? What do you conclude, and what not?
:::

::: exercise exr:ste-what-next {level=3 kind=context}
You have one year and a good laboratory with people who know how to work with these gases. The question is if $\ce{H2}$ and $\ce{I2}$ react in one step, through free atoms, or through something in between. Write down three experiments or calculations that could still tell you something. For each one say what each story predicts, and what result would make you give up your favourite. Which of the three would you do first?
:::
