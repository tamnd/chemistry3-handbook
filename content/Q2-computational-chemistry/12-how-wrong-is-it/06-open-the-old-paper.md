---
title: Open the old paper
---

Until now the judge was right, apart from his error bar. In this section he is wrong four times. You see how each error was found, and you learn a rule that keeps you honest when you doubt a measurement.

## One line of a table {#sec:err-one-line}

Do you remember the opening of this chapter? The line with the short name HFP was read as one molecule and belonged to another one. Here is what the repair did.

::: example ex:err-one-line (How large was the step?)
*The old entry was −3.76 kcal/mol. Version 0.52 of the file has 2.93 ± 0.60 kcal/mol as the measured value. What does the change do to the verdict on a program?*

*The step:* $2.93 - (-3.76) = 6.69$ kcal/mol, and times 4.184 that is 28.0 kJ/mol.

*The verdict.* The program of the file gives 2.31 kcal/mol. Before the repair its error was $2.31 + 3.76 = 6.07$ kcal/mol, 25.4 kJ/mol. After it, the error is $2.31 - 2.93 = -0.62$ kcal/mol, −2.6 kJ/mol. The program had been right all the time.

*Compare.* One such line moves the mean absolute error of 643 molecules by only $(25.4 - 2.6)/643 = 0.04$ kJ/mol. Nobody sees that in the mean. In the worst case everybody sees it.
:::

::: figure fig:err-old-new {fig=q2-12-old-paper-new-paper width=1}
The way of one number from an old paper into the tables. At one place a short name was read in the wrong way. At another place two sources do not agree to this day.
:::

The story has a loose end, and we will not hide it. The paper that tells of the repair says that the entry was changed "from −3.76 kcal/mol to 2.31 kcal/mol" [@mobley2014]. But in the file 2.31 is the *computed* value, and the measured one is 2.93 [@freesolvfile2017]. Did two columns change places in the sentence? Was the value changed twice? The answer stands in the old review that the file names. Its publisher does not let our tools in, so we have not read it. The question is open, and you could be the one who closes it.

Three things can be learned here. The error was found because *somebody opened the old paper*. It had survived because each table copied from the one before. And the line was a point far from the others, so it could have been found by looking at the worst case.

## A wrong name, and one molecule twice {#sec:err-wrong-name}

The same paper tells more of such stories [@mobley2014]. One entry had the name pentan-2-one, and the molecule was pentan-3-one. The $\ce{C=O}$ group had moved by one carbon atom. The two measured energies differ by only 0.4 kJ/mol, so no graph would have shown it. The names in the source did.

When several old lists were joined, some molecules came in twice, under slightly different names. In one such pair the two entries even had different values. A program that sorts by name sees two molecules. A program that sorts by *structure* sees one.

::: figure fig:err-twice {fig=q2-12-twice-in-one-list width=1}
One molecule under two names in one list. The drawing uses propan-2-ol, which is also called isopropanol, and invented numbers. If the structure stands beside the name, the double line is found at once.
:::

So a table needs more than a name and a number. It needs a structure, a source and a note on every change. The file that we use has all three, and that is why we could tell these stories at all.

## The calculation was right first {#sec:err-hydrogen}

The best story of this kind is about the smallest molecule. How much energy does it take to pull $\ce{H2}$ apart?

In 1960 theory and measurement agreed, and people were happy. The measured value was 36 113 cm⁻¹. Then Kołos and Wolniewicz made their calculation better. They added small effects that had been left out, and the agreement went away. Their value was 36 117.4 cm⁻¹ [@doran2026].

A gap of 4 cm⁻¹ is only 0.05 kJ/mol. But the uncertainty of the measurement was below 1 cm⁻¹. And there was a second point, the one that made it serious. The calculation used the variation principle (@law:gue-variational). Its energy for $\ce{H2}$ can be too high and never too low. So its energy for pulling the atoms apart is a *lower* bound: the true one is as large or larger [@mata2017; @pachucki2016]. The measurement was below the bound.

::: figure fig:err-moved {fig=q2-12-energy-that-moved width=1}
The energy for taking $\ce{H2}$ apart, from the lowest level, as wavenumber. Measured and computed values from 1960 to today. The arrow shows on which side of the computed value of 1968 the truth had to lie.
:::

Who was wrong? People built a larger spectrograph and measured again. The new value agreed with the calculation. In 2009 another way of measuring gave 36 118.0696 cm⁻¹ [@liu2009]. Today the number is 36 118.0696646 cm⁻¹, with an uncertainty in the last two digits [@doran2026]. The calculation of 1968 was off by 0.7 cm⁻¹ and the old measurement by 5.

There is a small joke at the end. While we wrote this section, we wanted the old measured value with its uncertainty. One paper gives 36 113.6 ± 0.6 cm⁻¹ [@mata2017] and the other 36 113.0 ± 0.3 cm⁻¹ [@doran2026]. Both name the same work of Herzberg and Monfils. Even in the story about careful judges, the number changed on its way.

## The same test for numbers that please you {#sec:err-same-test}

Now you know four judges who were wrong. That is dangerous knowledge. The next time your program disagrees with a table, a voice will say, "Perhaps the table is wrong." It is a pleasant voice. How do you keep it honest?

::: law law:err-same-test (Doubt on both sides) {lean="none: a rule for work and not a statement of mathematics"}
Before you look at the gap, write down what would make you open the old paper. Then use the same test for all lines of the table, also for those that agree with you.
:::

If you check only the lines that disagree, you will find real errors and repair them, and each repair will make your method look better. The errors that happen to help you stay in the table. After some rounds the table has become your friend. You met the same trap in F3, where somebody threw away a reading because it did not fit (@pit:odd-silent-repair).

::: figure fig:err-both-sides {fig=q2-12-doubt-on-both-sides width=1}
Two ways to check a table. On the left only the points far from the line are opened, and on the right every tenth line as well.
:::

What are good reasons to doubt a measurement?

- *Several different methods agree with each other* and not with the table. They must be different in kind. Three programs with the same weakness are one witness.
- *The neighbours do not fit.* One member of a series steps out of line, and its chemistry gives no reason.
- *A law is broken.* The $\ce{H2}$ value was below a bound that no calculation of that kind can break.
- *The source is weak.* There is no uncertainty, no method, or only a copy of a copy.

And what is not a good reason? That the number is not the one you had hoped for.

## The error bar of alanine {#sec:err-alanine-bar}

*This is part three of the study that runs through this volume.*

In the gas alanine has several shapes, and we want the energy of each one above the lowest. We have a method that we can afford for all of them. We also have a better one, which is slow, for a few. So the better one is the judge, and we do what we did with the 74 molecules.

The work has four steps. Compute the gaps of the few shapes with both methods, for the same structures (@law:err-same-thing). Subtract, and you have a short list of errors of *gaps*, in which the shared part of each error is gone already. Take the mean and the scatter of this list. Then @law:err-next gives the range for the next shape, and with so few cases Student's factor makes it wide.

::: remark rem:err-to-come (A number that is still to come)
Our runs with the better method have not ended yet. When they have, this page will get the bar. Until then it has the recipe and no number, and nobody should quote our energies of the shapes with an error bar.
:::

One more thing will go on the page. The bar is the distance to a better *calculation*. The better one has an error as well, and the waves and the temperature bring theirs. So the bar holds only what we have tested, and the last page of the study must say what we have not.

::: check chk:err-doubt
1. In @fig:err-whom-check four gaps wait for a verdict. Whom do you doubt first, and what do you do next?
2. In the story of $\ce{H2}$, why could the calculation not be excused by "it is only an approximation"?
3. A colleague says, "I found three errors in the table, and now my method is the best." What do you ask him?
4. Why does a wrong name between pentan-2-one and pentan-3-one not show in a graph of the errors?
:::

::: figure fig:err-whom-check {fig=q2-12-check-whom-to-doubt width=1}
Four gaps between a program and a table. Each one has a hint.
:::
