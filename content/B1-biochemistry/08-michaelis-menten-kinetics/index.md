---
title: Michaelis-Menten Kinetics
---

You have a jar of sugar water and a pinch of an enzyme that splits sugar. You put in ten times more sugar, and the enzyme works only a little faster. You put in a hundred times more, and nothing changes. The pocket is there, and the sugar is there. *What is the enzyme waiting for?*

In 1913 a paper came out in Berlin with a table that answers this [@johnson2011]. Leonor Michaelis and Maud Menten had made five sugar solutions, from weak to syrupy. Each got the same amount of the enzyme *invertase* from yeast. Then they took samples, minute after minute, and wrote down how much sugar had been split (@fig:mmk-opening).

::: figure fig:mmk-opening {fig=b1-08-opening-five-runs width=0.97}
Five runs of 1913, measured at 25 °C. Up goes the sugar that has been split, and each colour is one amount of sugar at the start. Dots of three runs lie close together during the first hour.
:::

Look at the left end. The two weakest solutions start slowly. The other three start nearly together, although the strongest has four times the sugar of the middle one. Then look further to the right. The lines bend, the weak ones first.

So the table holds two riddles. Why do the starts stop growing? And why does each line bend? One law answers the first riddle and half of the second. It has two numbers in it, and nearly every paper about an enzyme prints them. This chapter is about what these two numbers *say*, how you get them out of a table, and how sure you may be.

You may have met the law before. @sec:cat-busy built it with a barber's shop of one chair, and @der:hel-briggs-haldane made it step by step. If you have not, stay here. The first section has all of it that you need.

::: figure fig:mmk-three-views {fig=b1-08-three-views-invertase width=1}
The experiment of 1913 in three views. What one reads: the plane of the light turns less and less while sugar is split, and in the end it turns the other way. What the molecules do: sucrose sits down in a pocket and leaves in two parts. What one writes: a law with two numbers.
:::

## Goals

After this chapter you can:

- say in words what each part of the law of Michaelis and Menten means, and read a rate from it without a calculator;
- find the two numbers from a table, and say how sure you are of each;
- say what it means that an enzyme acts ten times in a second, or a hundred thousand times;
- compare two substrates of one enzyme by the right number;
- see in the data which of four things has gone wrong when the law fails.

## Are you ready?

1. Reaction *a* gets twice as fast when you double the substrate. Reaction *b* does not get faster at all. What is the order of each?
2. An enzyme and its substrate are written E + S ⇌ ES → E + P. Which of the four things is made and used up all the time?
3. You draw a line through seven dots. How do you find out by a sum which of two lines fits better?
4. A pocket holds its guest too well. Does this make the enzyme faster?

In question 1 *a* has order one and *b* has order zero in the substrate. In question 2 it is ES, the enzyme with its pocket full. In question 3 you square the distance of each dot from the line and add the squares. The better line has the smaller sum (@eq:fit-sum-of-squares). In question 4 it does not, because a deep hole makes the hill higher. That was a point of Chapter 7 of this volume. If question 3 was hard, read @sec:fit-by-machine before you do the lab with the table of 1913.

## Predict

An enzyme is half full. Now you change the substrate from half of this amount to twice this amount, that is, four times more. By what factor does the rate rise? Choose one: 4, 2 or 1.3. Write down your choice and one reason. The answer is in @sec:why-more-stops-helping.
