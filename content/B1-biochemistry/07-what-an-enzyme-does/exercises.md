---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it. In an estimate, a factor of three either way is a good result. $RT$ is \qty{2.479}{kJ/mol} at 25 °C and \qty{2.579}{kJ/mol} at 37 °C. Numbers without a source are invented for this page or are those of this chapter. All of this is work on paper.

## First steps

::: exercise exr:enz-profile-from-table {level=1 kind=computation views=true}
The free energies of one reaction, in kJ/mol, with S as zero:

| S | top without enzyme | ES | top with enzyme | EP | P |
| --- | --- | --- | --- | --- | --- |
| 0 | 95 | −15 | 45 | −22 | −12 |

- *(a)* Draw the way with the enzyme into @fig:enz-problem-profile.
- *(b)* How high is the hill without the enzyme? How high is it for an enzyme that is full of S? By what factor is the full enzyme faster at 25 °C?
- *(c)* Turn the page around and look at the same drawing from the side of P. How high is the hill from P to S without the enzyme, and with it, if you begin at the *free* P?
- *(d)* By how much did the enzyme lower the top for one who comes from the free S, and for one who comes from the free P?
:::

::: figure fig:enz-problem-profile {fig=b1-07-problem-profile width=0.95}
For @exr:enz-profile-from-table. The way without the enzyme is drawn. The places for ES, the new top and EP are marked and empty.
:::

::: exercise exr:enz-factor-energy {level=1 kind=computation}
- *(a)* An enzyme makes a reaction $10^8$ times faster. How many kJ/mol is this at 25 °C, and how many at 37 °C?
- *(b)* Another enzyme lowers a hill by \qty{23}{kJ/mol} at 25 °C. What is its factor?
- *(c)* A hydrogen bond in the pocket is worth \qty{12}{kJ/mol} at the top and nothing in the valley. How many times slower is the enzyme without it, at 25 °C?
:::

::: exercise exr:enz-which-hand {level=1 kind=context views=true}
@fig:enz-problem-hands shows a pocket from above, with three places: one for $\ce{COO-}$, one for $\ce{CH3}$ and one for $\ce{NH3+}$. A molecule of alanine must lie in it with its H up, towards you. Beside the pocket are two drawings of alanine.

- *(a)* Which of the two fits as it lies there?
- *(b)* The other one has its H on the far side. Turn it over in your mind so that the H comes to you. Does it fit now?
- *(c)* How many of the three places can the wrong hand reach at once?
- *(d)* Look at the pocket from *below*, through its floor. In which direction do you now read the three places?
:::

::: figure fig:enz-problem-hands {fig=b1-07-problem-hands width=0.95}
For @exr:enz-which-hand. Left, the pocket from above. Right, two drawings of alanine at pH 7.4. A wedge comes towards you, and a dashed bond goes away from you.
:::

::: exercise exr:enz-find-triad {level=1 kind=data views=true}
@fig:enz-problem-find-triad is a map of a pocket. It shows the end atoms of six side chains, with their places in Å. All of them lie in one plane.

- *(a)* Find three side chains that can be a catalytic triad. Measure the two distances.
- *(b)* Two other side chains are also close to each other. Why are they no triad?
- *(c)* The triad has the numbers 41, 88 and 130. Do the numbers help you to find it?
- *(d)* The C=O of the substrate lies to the left of the serine. Draw the row again as you see it from *there*, looking along the row. Which of the three groups is nearest to you, and which is hidden behind the others?
:::

::: figure fig:enz-problem-find-triad {fig=b1-07-problem-find-triad width=0.95}
For @exr:enz-find-triad. One square is \qty{1}{Å} wide. The pocket is invented for this page.
:::

## Two ideas at once

::: exercise exr:enz-cold-and-warm {level=2 kind=computation}
An enzyme in fresh juice slowly spoils its taste. Its hill is \qty{60}{kJ/mol}, and it stays folded below 30 °C.

- *(a)* How many times faster does it work at 20 °C than at 10 °C?
- *(b)* How many times faster than in a fridge at 4 °C?
- *(c)* At 20 °C the taste is gone after two days. How long does it last in the fridge?
- *(d)* A friend says: "The cold destroys the enzyme." How could a laboratory show whether this is true?
:::

::: exercise exr:enz-apple-data {level=2 kind=data}
Somebody did the lab of this chapter in a thought and gave each slice a number for its colour, from 0 for white to 10 for dark brown (@fig:enz-problem-apple-data).

- *(a)* Which plate does not fit the sentence "warm water stops the enzyme"?
- *(b)* Compare the first ten minutes of plates A and E. By what factor is E faster?
- *(c)* Give two explanations for plate E that do not contradict each other.
- *(d)* All curves become flat. Name two possible reasons.
- *(e)* Which one plate more would you add to decide between your explanations in (c)?
:::

::: figure fig:enz-problem-apple-data {fig=b1-07-problem-apple-data width=0.95}
For @exr:enz-apple-data. A plain, B vinegar, C salt, D oil, E ten minutes in warm water. The numbers are invented for this page. Nobody has measured them.
:::

::: exercise exr:enz-both-rates {level=2 kind=computation}
S turns into P with $k_\mathrm{f} = \qty{3.0e-7}{1/s}$ and back with $k_\mathrm{r} = \qty{1.2e-6}{1/s}$. An enzyme makes it $10^7$ times faster. There is little S and much enzyme, so @thm:enz-same-equilibrium holds.

- *(a)* What are the two rate constants with the enzyme?
- *(b)* What share of P is there in the end, without the enzyme and with it?
- *(c)* The distance from the end is halved in $\ln 2/(k_\mathrm{f} + k_\mathrm{r})$. How long is this in both cases?
- *(d)* A bottle with pure P is sold. Would you put a trace of this enzyme into it?
:::

::: exercise exr:enz-bell-curve {level=2 kind=data}
@fig:enz-problem-bell shows the rate of an enzyme at eight pH values, as a share of the highest rate that is possible.

- *(a)* Read the two pH values at which the rate is one half.
- *(b)* One group must be without its proton, and another must have it. Which value belongs to which?
- *(c)* Which side chains come into question? Use the table of Chapter 3 of this volume: Asp 3.67, Glu 4.25, His 6.54, Cys 8.55, Tyr 9.84, Lys 10.40.
- *(d)* None of them fits exactly. What does this tell you about the pocket?
- *(e)* At pH 6.5 the point is at 0.94 and not at 1. Why does the curve never reach 1?
:::

::: figure fig:enz-problem-bell {fig=b1-07-problem-bell width=0.95}
For @exr:enz-bell-curve. Points computed for an enzyme invented for this page.
:::

::: exercise exr:enz-change-one-atom {level=2 kind=context views=true}
**Change one atom.** In a catalytic triad the aspartate becomes *asparagine*. One O of the $\ce{COO-}$ is now an $\ce{NH2}$.

- *(a)* Draw the row serine, histidine, aspartate with its hydrogen bonds, at pH 7.4. Draw the same row with asparagine below it.
- *(b)* What does histidine lose? Name one thing about the charge and one about the direction.
- *(c)* In which act does the loss show first?
- *(d)* The enzyme is now more than 10,000 times slower. How many kJ/mol is this at least?
- *(e)* Serine has not changed at all. Is it still a good nucleophile?
:::

::: exercise exr:enz-washing {level=2 kind=context}
A washing powder has an enzyme that cuts proteins, for spots of egg and milk. Its hill is \qty{50}{kJ/mol}, and it is half unfolded at 65 °C.

- *(a)* A clever person says: "At 90 °C it works 27 times faster than at 30 °C." Check the number. What is wrong with the sentence?
- *(b)* At which of these temperatures would you wash the spot: 20, 45 or 80 °C?
- *(c)* A person wants to wash at 20 °C to save energy. What kind of enzyme should the maker look for?
- *(d)* Why should such a powder stay away from a sweater of wool?
:::

::: exercise exr:enz-stomach {level=2 kind=context}
Pepsin works in the stomach near pH 2, and chymotrypsin works in the gut near pH 7.4.

- *(a)* Pepsin has an aspartate at its place of work. Take 3.67 for its $\mathrm{p}K_\mathrm{a}$. Which share of this group has a proton at pH 2.0, and which at pH 7.4?
- *(b)* Chymotrypsin needs a histidine without a proton. Take 6.54. Which share is ready at pH 7.4, and which at pH 2.0?
- *(c)* The food leaves the stomach and comes to the gut. What happens to the pepsin that comes with it, and why is this a good thing for the wall of the gut?
- *(d)* Pepsin is a protein and cuts proteins. Why does it not cut itself to pieces in a minute?
:::

## Longer questions

::: exercise exr:enz-prove-no-shift {level=3 kind=derivation}
@thm:enz-same-equilibrium has one top and few substrate molecules. Now do it with a pocket. The steps are $\mathrm{E} + \mathrm{S} \rightleftharpoons \mathrm{ES}$, $\mathrm{ES} \rightleftharpoons \mathrm{EP}$ and $\mathrm{EP} \rightleftharpoons \mathrm{E} + \mathrm{P}$, with the equilibrium constants $K_1$, $K_2$ and $K_3$.

- *(a)* Write $K_1$, $K_2$ and $K_3$ with concentrations. Show that $K_1 K_2 K_3 = [\ce{P}]/[\ce{S}]$ at the end, and that E has disappeared from it.
- *(b)* Without the enzyme the end is at $[\ce{P}]/[\ce{S}] = K$. Why must $K_1 K_2 K_3 = K$ hold for *every* enzyme of this reaction? Use the energy levels.
- *(c)* Somebody changes the pocket so that it holds S ten times more firmly. Which of the three constants can stay as they are, and which cannot?
- *(d)* There is as much enzyme as substrate, and a large part of S sits in the pockets. Is the ratio of all P to all S, free and bound, still $K$?
:::

::: exercise exr:enz-two-groups {level=3 kind=estimation}
How much can an enzyme win by *bringing two partners together* and by nothing else?

- *(a)* In the pocket a partner is somewhere within \qty{0.3}{nm} of the place of attack. One molecule in a ball with this radius: which concentration is it, in mol/L?
- *(b)* In the cell the same partner swims in the water at \qty{1}{mmol/L}. By what factor is it more often at the right place in the pocket?
- *(c)* How many kJ/mol is this at 25 °C? Compare with the \qty{58.6}{kJ/mol} of @ex:enz-four-hundred-years.
- *(d)* For the cut of a protein the partner is *water*, at 55 mol/L. What is left of the effect?
- *(e)* The count leaves something out that can make the effect larger. What?
:::

::: exercise exr:enz-hold-top-catalyst {level=3 kind=context}
A chemist makes a stable molecule T that looks like the top of a hill. Then a protein is found that holds T firmly: half of its pockets are full at \qty{1}{nmol/L} of T. For the substrate S the same number is \qty{1}{mmol/L}. The protein has never seen S before.

- *(a)* How many kJ/mol better does it hold T than S, at 25 °C?
- *(b)* Why may one expect that this protein is a catalyst for the reaction of S? What is the largest factor that you expect?
- *(c)* The measured factor is only 1000. Give two reasons.
- *(d)* T is not a substrate. If you add T to a solution of this protein with S, what happens to the reaction?
:::

::: exercise exr:enz-slice-of-bread {level=3 kind=estimation}
**How many?** You chew a slice of bread, and it begins to taste sweet. An enzyme in the spit cuts the starch. Assume \qty{18}{g} of starch in the slice, one cut for each sugar unit ($\ce{C6H10O5}$), and 1000 cuts in a second for one enzyme.

- *(a)* How many cuts are needed?
- *(b)* How many years would *one* enzyme molecule need?
- *(c)* How many enzyme molecules do it in ten minutes? How many micromoles are this?
- *(d)* The enzyme has \qty{56000}{g/mol}. How many milligrams are it?
- *(e)* The true work is less. Which of the assumptions is too hard?
:::
