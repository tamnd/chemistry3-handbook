---
title: A Clock with No Winding
---

A hundred atoms of one kind lie in a jar. One of them will go next. Which one? You may know all that can be known about each of them, its mass, its place, its whole past, and you still cannot say. Yet the same jar, with more atoms in it, keeps better time than a pocket watch. *How can both be true?*

::: figure fig:clk-opening {fig=p10-03-opening-jar-of-atoms width=1}
A jar with a hundred places. One of them has become empty, and nothing announced it. The watch beside the jar has a spring that somebody must wind. The jar has none.
:::

Nothing in the jar moves the hands. No atom gets a signal from its neighbours, and none of them counts the days. The whole clock comes out of one rule: *each atom has the same chance in each second, whatever its age.* In this chapter you get a law out of this rule, and out of the law a half-life, a count of decays for each second, and the way in which a whole family of atoms fills and empties.

::: figure fig:clk-three-views {fig=p10-03-three-views-fading width=1}
Three views of one sample that fades. Left, what a counter tells: the clicks become rare. In the middle, full and empty places. Right, the law in one line.
:::

S13 has shown you the first steps of this, with the half-life as a rule: half, and half again. Here you see where the rule comes from. You need nothing from the other chapters of this volume. A nuclide is a kind of atom with a certain number of protons and of neutrons, and we write it as radon-222 or ²²²Rn, and in some figures as Rn-222.

Everything in this chapter happens on paper, with a pencil and at most five dice. No radioactive material is used, and nobody needs to look for any.

## Goals

After this chapter you can:

- get the law of decay from one chance;
- go from half-life to decay constant to mean life, and back;
- turn grams into decays per second, and decays per second into grams;
- follow a mother and a daughter, and say when there is most of the daughter;
- say when a long chain keeps step, and after how long.

## Are you ready?

1. What is $\ln 2$, and what is $\mathrm{e}^{-0.693}$?
2. A becomes B, and B becomes C. When does the amount of B stop growing?
3. A reaction of order one has the half-life 10 minutes. What share is left after 30 minutes?
4. How many atoms are in 137 g of a nuclide whose molar mass is 137 g/mol?

In question 1 it is 0.693, and the second number is 0.500, because the exponential undoes the logarithm (@sec:are-log). In question 2 it stops when B is lost as fast as it is made (@sec:req-top). In question 3 it is an eighth, 12.5 percent (@def:fas-half-life). In question 4 it is one mole, $6.022\times 10^{23}$ atoms (@def:mol-mole). If question 2 was hard, read F1, @sec:req-top, before you come to Section 5.

## Predict

You throw a hundred dice, take away each one that shows a 1, and throw the rest again. After how many throws is about half of them gone: after 3, after 4 or after 6? Write down your guess and a reason. The answer is in @sec:clk-heap-of-dice.
