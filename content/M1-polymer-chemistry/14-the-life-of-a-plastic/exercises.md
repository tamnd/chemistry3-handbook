---
title: Problems
---

Here $q$ is always the mean number of cuts for each chain. If the text says nothing else, the cuts fall on random places. All work here is on paper.

## First steps {#sec:lif-first-steps}

::: exercise exr:lif-two-cuts {level=1 kind=computation}
**Two cuts.** A polypropylene has $M_\mathrm{n} = \qty{60000}{g/mol}$ and Đ $= 2$. A unit has 42.08 g/mol, and it puts two carbon atoms into the backbone. Each chain gets two cuts in the mean. What are the number average, the mass average and Đ afterwards? How many units has a mean chain before and after? Which share of the bonds in the backbone is broken?
:::

::: exercise exr:lif-each-helper {level=1 kind=context}
**What each helper is for.** A black drain pipe that lies in the sun, a soft floor covering, a white window frame, a cheap flower pot and the case of a kettle. Choose for each of them the helpers from the table in @sec:lif-what-else that you expect in it, and give a reason with a few words. Which of the five would change the most, if all its helpers were taken out in one moment?
:::

::: exercise exr:lif-one-year {level=1 kind=computation}
**One year.** @fig:lif-problem-flow shows the plastic of the year 2019. Compute the missing number and the share of each of the four ways in the waste. By how much did the amount in use grow in this year? How much was burnt for each tonne that was recycled?
:::

::: figure fig:lif-problem-flow {fig=m1-14-problem-flow width=1}
The plastic of the year 2019, in million tonnes [@owidplastic2026]. One number is missing.
:::

::: exercise exr:lif-which-bond {level=1 kind=context views=true}
**Which bond does water cut?** Draw two units each of polyethylene, PET, polylactide, nylon 6 and poly(methyl methacrylate). Mark each bond that water can cut. Then draw each chain as a row of beads after one such cut. For which of them does the row get shorter? One of the five has an ester group, and still it does not get shorter. Which one is it, and what would you see on a sample of it?
:::

## Two ideas at once {#sec:lif-two-ideas}

::: exercise exr:lif-peg {level=2 kind=data}
**The peg.** @fig:lif-problem-peg shows both averages of the pegs from the first page: new, after one summer and after two. How many cuts has each chain had after the first summer, and how many after the second? How many came in the second summer only? Is Đ as you expect? Give a reason why the two summers are so different, though the sun was the same.
:::

::: figure fig:lif-problem-peg {fig=m1-14-problem-peg width=1}
Both averages of a peg of polypropylene. Simulated: 40,000 chains and cuts at random places. The program and its seed are in the repository, and the number of cuts is our choice.
:::

::: exercise exr:lif-narrow-sample {level=2 kind=computation}
**A narrow sample.** All chains of a sample have 50,000 g/mol. Compute $M_\mathrm{n}$, $M_\mathrm{w}$ and Đ for $q = 0.5$ and for $q = 2$ with @eq:lif-equal-chains. A friend measures only Đ, finds 1.28 and says: "It was a bad sample from the start." What else could it be, and which measurement decides?
:::

::: exercise exr:lif-wrong-bale {level=2 kind=context views=true}
**One percent of the wrong plastic.** In a bale of PET one bottle of a hundred is of PVC. Tell what goes wrong in the melt: what the worker sees, what happens to the chains, and which bond breaks. Why is the damage larger than one percent? Compare the number of PET chains in a kilogram, with 28,200 g/mol, with the number of chlorine atoms in 10 g of PVC (one for each 62.5 g/mol).
:::

::: exercise exr:lif-fifth-round {level=2 kind=data}
**A fifth round.** Nobody has measured it. Take the five number averages of @lab:lif-four-rounds and guess the sixth in two ways: (a) by a straight line through $1/M_\mathrm{n}$ against the rounds, (b) by letting the last step happen once more. Then compute the limiting viscosity number for both, from 0.52 dL/g after round 4 and with the exponent 0.7. How far apart are your two guesses? Which one would you give to a factory, and with which warning?
:::

::: exercise exr:lif-guard-left {level=2 kind=computation}
**How much guard is left?** A pipe has 0.20 percent of an antioxidant. Suppose that half of what is there is used up every three years. How much is left after ten years? When is only one hundredth of it left? The maker doubles the amount. How much longer does the pipe last, if it lasts until the guard has fallen to 0.01 percent? What do you tell him?
:::

## Longer ones {#sec:lif-longer}

::: exercise exr:lif-straight-line {level=3 kind=derivation}
**A straight line for the cuts.** A unit has the mass $M_0$ and holds one link that can be cut. In a short time each link is cut with the same small chance $s$, wherever it is. Show that
$$ \frac{1}{M_\mathrm{n}'} = \frac{1}{M_\mathrm{n}} + \frac{s}{M_0} . $$
Why is this better than @eq:lif-cuts, if you want to compare two samples of different length? Test it with the PET of @lab:lif-four-rounds (two links in 192.2 g/mol): which share of the links has been cut after each round? Is it the same in each round?
:::

::: exercise exr:lif-back-to-flory {level=3 kind=derivation}
**Back to the curve of Flory.** Take one endless chain, and cut each of its bonds with the chance $s$. Show that the share of the pieces with $n$ units is $(1-s)^{n-1}s$. Compare this with the curve of Flory from Chapter 5, and say what stands for $p$. Then take a sample that has this curve already, with $p$, and cut it again with the chance $s$. Show that it has the curve again, and find the new $p$. What is Đ of it, if the chains are long?
:::

::: exercise exr:lif-my-week {level=3 kind=estimation}
**The plastic of one week.** Look at the plastic that leaves your household in one week. Touch only clean and closed things. Leave everything that is sharp or broken, and each pack of a cleaner or a medicine, where it is, and only write it down. Guess the mass of each, or weigh it on a kitchen scale. Make a table: thing, number in the triangle, mass, days in use, and the way that it probably takes in your town. Compute your plastic for one year. The world makes about 460 million tonnes in a year for about 8 billion people. Which part of your share do you *not* see in the bin, and where is it?
:::

::: exercise exr:lif-four-plastics {level=3 kind=context}
**One way for each.** A bale of bottles of PET, a load of old carpets of nylon 6, a mountain of tyres, and mixed bags and films of polyethylene with food on them. Propose for each the way that the chemistry allows best. Give a reason from at least two chapters of this volume for each, and name one thing that you do not know and that could change your answer.
:::

::: exercise exr:lif-make-or-melt {level=3 kind=computation}
**Take apart or melt?** When ethene gas becomes solid polyethylene, 25.4 kcal of heat are given off for each mole of units (28.05 g) [@roberts1950heats]. How many kJ is that for one gram? So how much heat must one at least put in to turn a gram of polyethylene back into ethene? To warm it from 25 to 130 °C one needs about 2.2 J for each gram and degree, which is the mean of the measured values that we continue [@nbs1475], and to melt the crystals roughly 200 J for each gram. Compare the two. What does this say about the first two ways of @law:lif-three-ways? What does it *not* say?
:::

::: exercise exr:lif-count-the-chains {level=3 kind=estimation}
**Count the chains.** How many chains of plastic does the world make in one year? Take 460 million tonnes and a number average that you find sensible. How many is that for each person on each day? Now let the sun give each of these chains one cut. How many chains are there, and how much heavier is the plastic?
:::
