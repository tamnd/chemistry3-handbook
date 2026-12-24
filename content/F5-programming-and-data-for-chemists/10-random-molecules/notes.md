---
title: Notes
---

## History

::: note {for=history}
The rule of @law:rnd-metropolis was printed in 1953 in a paper by Nicholas Metropolis, Arianna and Marshall Rosenbluth, and Augusta and Edward Teller. Its abstract speaks of a general method for fast computing machines, and of hard discs in a plane as the first example [@metropolis1953]. We read only the abstract. Which of the five had which part in the work, it does not say.

The rule "multiply, add, keep the rest" is the family of the old random numbers in Unix, and these were known for their weak points. The dice that we use have the same kind of wheel, with $2^{128}$ places, and a step that stirs the digits [@goblogchacha2024].
:::

## For teachers

::: note {for=teachers}
The chapter needs no computer. The wheel with 16 places is enough for all that is done by hand, and every output stands on the page. A class of thirty can play @lab:rnd-thirty-cards at ten tables in one lesson and has a hundred games at the end. The lab is not yet tested by a person.

The main difficulty is one word: the law does not say *when*, it says *how likely*. Let the class guess the number of cards after the first throw, and write all results on the board before anybody names the mean. Ask then: who has made a mistake? The answer is: nobody.

A second difficulty is the refused move in @sec:rnd-metropolis. Learners who write the program themselves nearly always count only the moves that were kept. Do not correct it at once. The share of one half for every gap is a better teacher (@exr:rnd-refused-move).

For a short lesson take @sec:rnd-wheel, @sec:rnd-one-step and the lab. @sec:rnd-balance is for learners who know the law of Boltzmann or will meet it soon.
:::

## Where the numbers come from

- *Outputs.* All outputs come from the programs in `examples/F5/cmd/10-rule` to `10-levels`, with Go 1.26.5 on Linux and the seed 10. A second program in Python has the same dice, written anew from their rule, and it gave the same numbers.
- *Exact chances.* The chances of @ex:rnd-runs, @ex:rnd-fifteen, @ex:rnd-last-one and of the empty boxes were counted exactly and are not from random trials.
- *Copies in real cells.* The numbers for 137 genes of *E. coli* are from a paper of 2010 [@taniguchi2010]. The numbers for one gene of yeast, 4.65 ± 1.2 finished copies and a half-life of 13.5 minutes, are from a chapter on methods of 2018, which also names an older value of 26 minutes, found in another way [@trcek2018].
- *Go.* What is said about the dice of the library is from its page and from two articles by its makers [@gorand2026; @goblogrand2024; @goblogchacha2024].
- *Invented.* The cell with 30 copies and a half-life of 10 minutes, the forty marked molecules, the cells under the microscope, the film, and the eight throws of @exr:rnd-three-levels.

## Where it goes

Volume P17 lets several random reactions run in one cell, with one throw for the time and one for the kind. Volume Q5 lets the rule of Metropolis move molecules in a box. Volume P6 has the law behind the shares. In this volume Chapter 11 leaves chance and asks how a program can hold a structure.

## Talk about it

1. A weather service says "30 percent chance of rain", and it does not rain. Was the service wrong? How many days would you need to find out?
2. Two groups publish different numbers from random trials, and neither gives a seed. What can you still check?
3. In which games would you accept dice that are a rule, and in which not? What would have to be public?
