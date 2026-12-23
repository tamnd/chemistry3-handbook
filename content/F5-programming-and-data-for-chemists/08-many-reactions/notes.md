---
title: Notes
---

## History

::: note {for=history}
Our source for the three steps of A, B and C is an example in the library SUNDIALS [@sundialsroberts2026]. It says that they come from chemical kinetics and that they are stiff, and it prints a table with the result up to 40,000 million seconds. As far as we know the steps are named after H. H. Robertson and were first printed in a book of 1966. We did not find this book open. So we have not read it, and we have not checked its story.

The word *stiff* is older than this list. The volume on mathematics tells where it comes from (@sec:num-still-rules).

Lists of steps for the air have grown with the computers. The list of 24 steps in this chapter is a small piece, chosen for learning. The list behind the paper of 2003 has thousands of steps, and the paper is about the rules by which people write it [@saunders2003].
:::

## For teachers

::: note {for=teachers}
Begin with @fig:mny-opening, and cover the words. Ask what happens in the glass on the left. Many answers will be about the glass. Write them down, and come back to them after @sec:mny-longest. This is the main idea of the chapter (@mis:mny-wild).

You can play a stiff network with a class and no computer. Two pupils are A and C, and one is B. A gives B a coin now and then, and B must pass each coin on at once. Ask somebody to film it with one picture in ten seconds. B is always empty in the film. Did B do nothing?

@fig:mny-jump-over is a good exercise for the board. Let the class choose $\lambda h$, and let them multiply. Anything between 1 and 2 rings and dies out, 2 rings for ever, and more than 2 grows.

@lab:mny-robertson works with a pencil too, and it is not yet tested by a person. A class without programming can leave out all listings, and read @sec:mny-left-side, @sec:mny-longest, @sec:mny-from-the-end and @sec:mny-air-blind.
:::

## Where the numbers come from

- *Outputs.* All outputs come from runs of the files in `examples/F5`, with Go 1.26.5 on Linux. The network is `examples/F5/network`.
- *A second time.* The runs, the speeds, the day of the air and the numbers of the problems were computed once more with a second program in another language. Its method is of order five, and it gives all values that the text calls right. At 40 s it gives 0.715827 for A, and the table of SUNDIALS has 0.715802, from a run with a kinder tolerance.
- *The three steps.* A, B and C and their constants are from the example in SUNDIALS [@sundialsroberts2026]. No substance is known to us that does this.
- *The air.* The constants of 19 steps are recommended values at 298 K [@atkinson2004; @atkinson2006]. Four of them depend on the pressure, and we computed them for 1 bar. The light of five steps and the shares of the traces are from the paper of 2003 [@saunders2003]. The share of water, 1 percent, is our choice. For each step the page and the row are in the folder `data/F5/clean-air-24`.
- *What the list leaves out.* Sulfur, chlorine, all larger molecules with carbon, nitrate at night, the loss of ozone with HO, the loss of HO with $\ce{HO2}$, rain, wind and the ground. Do not use it for the real air. No curve of the day was compared with a measurement.
- *Uncertainty.* The two evaluations give an uncertainty for each constant, and the largest one is a factor of 2. The paper of 2003 gives none for the light in its table. The curves of the day carry no uncertainty, because we did not compute one.
- *What we did not open.* The book of 1966 with the first print of the three steps. No number of this chapter rests on it.
- *Wrong ideas.* We found no study about the three wrong ideas of this chapter, and we did not make one.
- *Invented.* The four-step list, the three tanks, the list that swings, the lists with faults, the chip, and all friends.

## Where it goes

In the next chapter time is gone, and the program asks only where a mixture comes to rest. How to find a mechanism, and where its constants come from, is the subject of the volume on kinetics. There you also find when a steady state is fair (@law:nev-steady-state-fair). The question of a second program, which goes from particle to particle and lets chance decide, belongs to the volume on computing.

## Talk about it

1. A program shows a calm curve, and it is wrong. Another one shows a storm, and it is wrong too. Which one would you rather have?
2. A list of thousands of steps describes the air better than one with 24. Which of the two would you show to a class, and why?
3. Who should answer for a curve in a report on the climate: the people who measured the constants, the ones who wrote the list, or the one who chose the tolerance?
