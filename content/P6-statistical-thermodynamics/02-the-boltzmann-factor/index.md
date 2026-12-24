---
title: The Boltzmann Factor
---

Ten people sit in a circle, and each of them has three squares of paper. Each minute two names are drawn from a bag. The first person gives one square to the second. Nobody is clever and nobody cheats. Each name has the same chance to be drawn, for giving and for taking.

The game goes on for a long evening. Who has how many squares at the end?

Most people say: about three each, perhaps two here and four there. The game is fair, so the result should be fair. @fig:bol-opening shows what a program found.

::: figure fig:bol-opening {fig=p6-02-opening-circle-of-ten width=1}
The same ten players at the start and after 200 draws. The names were drawn with random numbers of a program, not by people.
:::

Three players have 26 of the 30 squares. Four have nothing at all. Yet the rules were the same for everybody, up to the last draw. If you let the game go on, the rich become poor and others become rich. But the picture as a whole stays like this: some with nothing, a few with one or two, and one or two with a pile. The even start never comes back.

This is not a story about people. The players are molecules, and the squares are packets of energy. Molecules in a liquid or a gas pass energy to each other at each collision, and no collision asks who has enough. So a small part of the molecules holds a large part of the energy, at each moment, in every sample that you have ever touched. They are the ones that react, that leave the liquid, and that conduct in the chip of your phone.

::: figure fig:bol-three-views {fig=p6-02-three-views-warming width=1}
Warm water seen in three ways. Left: a thermometer shows one number. Middle: the molecules sit on a ladder of energies, many low and few high. Right: the curve that falls by the same share for each step.
:::

@fig:bol-three-views has the thermometer on the left and the ladder in the middle. The curve on the right belongs to both. In F1 you saw that this curve is an exponential (@sec:cha-exponential), and since then you have used it for the grains of Perrin, for fast molecules and for rates. Now we take it apart. Why does it fall? What if the steps of the ladder are not equal? What exactly is the $T$ in it? And when is it wrong?

## Goals

After this chapter you can:

- count every way in which a few molecules share some energy, also when their steps are not equal;
- say why a molecule that takes energy has fewer ways behind it, and get the factor $\mathrm{e}^{-\varepsilon/(kT)}$ from this;
- say what temperature is, in the language of counting;
- find the same factor a second time, from the distribution with the most ways;
- read a temperature from two numbers of molecules;
- say when the factor may not be used, and how you would notice.

## Are you ready?

1. Five marked molecules: three are in state 1 and two in state 2. How many ways are there?
2. One molecule goes from a state with 40 molecules to a state with 10. By which factor does the number of ways change?
3. What is the derivative of $\ln x$?
4. A bond has the levels 0, 1, 2 and so on, at equal distances. How do you find the distance in a spectrum?
5. A body takes in a little heat at the temperature $T$. By how much does its entropy grow?

The answers: 10 ways (@eq:thr-ways). The factor of question 2 is $40/11 = 3.6$ (@eq:thr-one-move). The derivative is $1/x$. In question 4 the light that is absorbed has just the energy of one step (@law:vib-ladder). In question 5 it is the heat divided by $T$ (@eq:why-heat-over-t). If question 2 was hard, read @sec:thr-move-one again. The whole chapter stands on it.

## Predict

Each player starts with two squares in place of three. After a long time, which number of squares do *most* players hold: none, one, two or three? Write it down, and write a reason beside it. The first section has the answer.
