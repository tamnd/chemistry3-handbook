---
title: The Atom on the Balance
---

Until now you knew the masses of the atoms, and the balance told you about the sample. Turn it round. You know exactly what is in the sample. What does the balance tell you now?

## A balance that counts {#sec:grv-counter}

In 1905 Richards and Wells dissolved a weighed piece of the purest silver they could make, 7.24427 g. They brought all of it into silver chloride, washed it, dried it, melted it and weighed it again. The solid had 9.62508 g (@fig:grv-balance-counter).

::: figure fig:grv-balance-counter {fig=a1-09-balance-as-counter width=1}
Silver goes in and silver chloride comes out. Each silver atom has taken one chlorine atom, so the ratio of the two masses is a ratio of two atoms.
:::

The silver has not become more. The rest is chlorine, 2.38081 g of it. And now the thought that makes this experiment great: for each silver atom there is *one* chlorine atom. Nobody knows how many atoms there are, and nobody has to. The number is the same on both sides, and it falls out. So
$$ \frac{m(\ce{AgCl})}{m(\ce{Ag})} = \frac{M(\ce{Ag}) + M(\ce{Cl})}{M(\ce{Ag})} = 1 + \frac{M(\ce{Cl})}{M(\ce{Ag})} . $$ {#eq:grv-ratio}
A balance on a table compares a chlorine atom with a silver atom.

They did it ten times, by two different ways. In seven runs the solid was caught in a filter crucible. In three it never left the dish in which it was made, so nothing could be lost on the way. From 100 g of silver came, on average, 132.8667 g of silver chloride (@fig:grv-richards).

::: figure fig:grv-richards {fig=a1-09-richards-ratios width=1}
The ten runs of 1905 [@richards1905, page 65]. The whole axis is 0.012 g wide, on top of 132.86. The two ways agree.
:::

The scatter of the ten is 0.0024 g in 132.87 g. That is two parts in a hundred thousand. In @lab:grv-silver-of-1905 you compute with these numbers yourself.

::: example ex:grv-chlorine (The chlorine atom from two weighings)
The mean of the ten runs is 1.328667 g of chloride for 1 g of silver. Today silver has the molar mass 107.8682 g/mol. What does chlorine have?

With @eq:grv-ratio
$$ M(\ce{Cl}) = \qty{0.328667}{} \times \qty{107.8682}{g/mol} = \qty{35.4527}{g/mol} . $$
The standard uncertainty of the mean of ten is $0.0024/\sqrt{10} = 0.0008$ g in the ratio for 100 g of silver. For chlorine this is $0.000008 \times 107.87 = 0.0008$ g/mol.

*Look back.* The table of today has 35.45, and so says a balance of 1905.
:::

## Consistent and wrong {#sec:grv-stas}

Before Richards there was Stas, and in 1905 people called his work classical. He had got 132.848 g of chloride from 100 g of silver. His runs lay close together, all within 0.006 percent [@richards1905, page 6]. All of them were too low.

::: figure fig:grv-atomic-mass {fig=a1-09-atomic-mass-in-time width=1}
The molar mass of silver in the tables. The bars are the uncertainties that the tables give, and after 1961 they are smaller than the points. For 1905 there is no bar, because the book only says which value was in use.
:::

The difference is small, 0.019 in 132.85. But it is more than twice as wide as all of his scatter. Richards and Wells had an idea where it came from. If there was 0.015 percent of something else in his silver, the numbers fit. They could not prove it.

In another experiment they caught a mistake in the act. Stas had dropped *solid* salt into his silver solution. They did the same, and the precipitate closed round some of the salt and held it. After two hours of shaking and a day of rest, 0.014 percent of the salt was still missing, and it took seven days to get it out. Why had Stas not noticed? His results were consistent "simply because he used exactly the same method in each analysis" [@richards1905, page 34]. The same method makes the same mistake.

You have met this in Chapter 3 of this volume. Repeating shows the scatter. It never shows a lean to one side. What shows it is a *second way*, and that is why the three runs in the dish are worth more than three more runs with the filter.

And Richards and Wells knew their own limit too. They compute a "probable error" of 0.0005 and write in the same place that it gives no clue to constant errors. They were right to be careful. Their *ratio* has lived until today. But a ratio is only one rung of a ladder. To get chlorine itself, somebody had to know silver. In 1905 the tables had 107.930 for silver. The two authors thought that 107.920 was nearer to the truth, and with it they wrote 35.470 for chlorine. Today's silver is lighter (@fig:grv-atomic-mass), and the same ratio gives 35.453. The scale moved, and the measurement stayed.

In 1961 the value of chlorine in the international table was 35.453. It stood on silver, and on ratios like these from many hands [@ciaaw2026]. Today a mass spectrometer counts the isotopes, and it has found something that the balance could not tell: chlorine is not the same everywhere. So the table of today gives 35.45 and leaves the last digit out.

## No calibration line {#sec:grv-no-line}

Compare two chains (@fig:grv-no-line). An instrument for light gives a number without a meaning. Before it says anything about a sample, somebody has to make five solutions with a known concentration, and draw a line through them. Each of these solutions was made with a balance and a flask.

Gravimetry has nothing of this. The mass on the pan goes through @eq:grv-mass, and the factor comes from the formula and the table of the atoms. Only the balance needs a standard, and that is a piece of metal. A method that stands on its own feet in this way is a [primary method]{.idx}. The other methods need something to stand on, and it is often one of these.

::: figure fig:grv-no-line {fig=a1-09-no-calibration-line width=1}
Two chains to a concentration. The upper one stands on known solutions, and somebody has to make them. The lower one stands on a balance and a formula.
:::

So when is the oldest method the best one? The answer has three parts.

*It is the best* when much depends on one number, and there is enough of the analyte, and nobody is in a hurry. Such numbers are the content of a reference material, or the check of a new method. A good laboratory gets one part in a thousand [@harveyac21grav, Section 8.2].

*It is a bad choice* for traces, because there is nothing to weigh. It is a bad choice for a hundred samples a day, and for a mixture in which several things fall with the same partner.

*And it is not chosen for its age.* Nobody weighs barium sulfate today out of respect. A chemist weighs it when it answers the question of Chapter 1: how good must the result be, and who needs it?

::: check chk:grv-ratio-to-mass
@fig:grv-check-ratio has a straight line. It gives the molar mass of chlorine for each ratio of silver chloride to silver, computed with the silver of today.

1. Read the value for a ratio of 132.850 g from 100 g.
2. Somebody loses 0.1 percent of the solid on the filter and does not notice it. The true ratio is 132.867. Which value of chlorine does he find?
3. How large is the error in percent of the chlorine? Why is it larger than 0.1 percent?
:::

::: figure fig:grv-check-ratio {fig=a1-09-check-ratio-to-mass width=1}
For the check. The molar mass of chlorine against the mass of silver chloride from 100 g of silver.
:::
