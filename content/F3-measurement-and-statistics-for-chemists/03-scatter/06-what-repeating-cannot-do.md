---
title: What repeating cannot do
---

A group of statisticians in Belgium wanted real data for schools. They borrowed 2000 new coins of one euro, and two assistants weighed them one by one, to a thousandth of a gram [@shkedy2006]. Volume P1 used these coins in its Chapter 2 to count by weighing.

Many small causes act when a coin is pressed, so the statisticians expected a bell. Their tests said no. So they asked the assistants how the coins had come, and the answer surprised them. The national bank had handed over eight packages of 250 coins, and the assistants had weighed one package after the other. The list had the coins in this order, and until then the statisticians had not known it.

## Eight packages that do not agree {#sec:sca-eight-packages}

All 2000 coins together have a mean of 7.5212 g and a standard deviation of 0.0344 g. Each package is a sample of 250 coins. So the eight means in @fig:sca-eight-packages should scatter, but only a little, and we can say how much.

::: example ex:sca-euro (Eight means of 250 coins)
How far apart may the means of eight packages lie?

By @eq:sca-mean-of-many the mean of 250 coins scatters by
$$ \frac{s}{\sqrt{N}} = \frac{\qty{0.0344}{g}}{\sqrt{250}} = \qty{0.0022}{g}. $$
The means of the packages are 7.5197, 7.5232, 7.5095, 7.5311, 7.5314, 7.5152, 7.5230 and 7.5167 g. Their standard deviation is \qty{0.0076}{g}. That is
$$ \frac{\qty{0.0076}{g}}{\qty{0.0022}{g}} = \qty{3.5}{} $$
times what the law foretells. Is this bad luck? A standard deviation from eight values is uncertain by $1/\sqrt{14}$, or 27 percent. A factor of 3.5 is far outside of that.
:::

::: figure fig:sca-eight-packages {fig=f3-03-eight-packages width=0.8}
The mean mass of the coins in each of the eight packages. Each bar reaches from $s/\sqrt{250}$ below the mean to $s/\sqrt{250}$ above it. The dashed line is the mean of all 2000 coins. If the law held, five or six of the eight bars would touch it. Data: [@shkedy2006].
:::

Look how short the bars are. Packages 4 and 5 are too heavy and package 3 is too light, and more coins of the same package would only make this more certain.

## The condition that failed {#sec:sca-condition-that-failed}

The law was derived in four lines, so we can go back and look for the line that broke. It is step 4 of @der:sca-sum. There the product $e_1 e_2$ had the mean zero, because one reading does not know of the other. Two coins from package 4 do know of each other, in this sense: both come from a heavy package. If the first is above the mean of all coins, the second is more likely above it too. The product is positive more often than negative, and it stays in the sum.

Why do the packages differ? The numbers do not say, and the paper names no cause. The coins of one package may come from the same strip of metal or from the same hour of one machine. But they were also weighed one after the other, within one hour, and a balance can drift. The assistants made sure that the scale showed 0.000 g before each coin, so its zero did not move. Its reading at 7.5 g can still have moved, by three parts in a thousand between packages 3 and 5. This would be much for a good balance, and the list cannot exclude it, because the coins and the balance leave the same trace there. To separate them, the assistants would have had to weigh in a mixed order, and that is a thing to plan before the first weighing.

We can still say how large the shared part is. Give each package a push $g$ of its own, which is the same for all its coins. Then the error of a package mean is $g$ plus the mean of 250 single errors. These two do not know of each other, so their squares add:
$$ s_\mathrm{means}^2 = s_g^2 + \frac{s^2}{N}. $$ {#eq:sca-shared-part}
With the numbers of the example,
$$ s_g = \sqrt{(\qty{0.0076}{g})^2 - (\qty{0.0022}{g})^2} = \qty{0.0073}{g}. $$
For one coin this is small, a fifth of its scatter. For the mean of 250 coins it is nearly everything (@fig:sca-small-push-large-share).

::: figure fig:sca-small-push-large-share {fig=f3-03-small-push-large-share width=1}
The push of the package, the square in the lower left corner, in the square of one coin and in the square of a mean of 250 coins. The push is equal in both. What shrinks is the rest. The sides are scatters, and the areas are their squares. Computed from the sums that we made of the list of [@shkedy2006].
:::

And now let $N$ grow in @eq:sca-shared-part. The second term goes to zero, and the first does not move. A package with a million coins would still be off by 0.007 g, typically. Repeating has a floor, and the floor is what the readings share.

::: simulation sim:sca-scatter (Packages by the thousand) {sim=scatter}
The program makes a thousand packages, and it calls each one a person with $N$ readings. One reading scatters by 1, and the true value is 0. So here you know what each mean should be, and the program counts how often the bar of $s/\sqrt{N}$ round the mean reaches it.

- Start with `-n 250`, where the packages share nothing. How many of 100 bars reach the true value? Now give each package a push as large as that of the euro coins. It is 0.0073/0.0344, or 0.21 of the scatter of one coin, so add `-push 0.21`. How many bars are left? Guess before you run it.
- Take four times as many coins with `-n 1000 -push 0.21`. Do the bars reach the true value more often now, or less often?
- Go down to `-n 4` and keep the push. Could you find it from the scatter of eight means?
:::

## Where the gap opens {#sec:sca-where-the-gap-opens}

Could you have seen this in a small sample? @fig:sca-foretold-and-found looks at groups of all sizes, taken in the order of the list. The means of two coins scatter nearly as foretold. At 25 the scatter is already 1.8 times too large with this cut, and at 250 it is 3.5 times. When the readings are few, their own scatter hides the push that they share. It comes out only when you average, and then you are sure of your mean and wrong. (The packages explain only a part of the 1.8. Something else is in the list too, and @lab:sca-euro goes after it.)

::: figure fig:sca-foretold-and-found {fig=f3-03-foretold-and-found width=0.85}
The scatter of the mean of $N$ coins. The line is $s/\sqrt{N}$. Full dots: groups of neighbours in the list. Open dots: the same 2000 masses after a computer has shuffled them, with a fixed start of the random numbers. Both axes are logarithmic. Data: [@shkedy2006].
:::

The open dots are a test of the explanation. They use the same 2000 numbers. Only the order is new, so that each group has coins from all packages and no group shares more than another. The law holds again. (The last two open dots are a little low, but they rest on only 16 and 8 groups.) So the coins were never strange, and the arithmetic was right. What was wrong was to treat neighbours as strangers.

## A push that all readings share {#sec:sca-shared-push}

With eight packages you can see that they disagree. What if there is only one?

Take ten titrations with one bottle of standard solution, and suppose that this solution is 1 percent weaker than its label says. Each titration has its own small errors, and they scatter. The weak solution is in all ten. Write $b$ for a push that is the same for all readings. Then the mean is
$$ \frac{1}{N} \sum_{i=1}^{N} (x_i + b) = \bar{x} + b. $$ {#eq:sca-shared-push}
The whole push is still there, and not a tenth of it. The distances from the mean do not contain $b$ at all, so $s$ is the same as before. @fig:sca-shared-push shows both. The lower row looks as good as the upper one, and nothing in the ten readings gives it away.

::: figure fig:sca-shared-push {fig=f3-03-shared-push width=0.9}
Ten readings without a common push (top) and with one (bottom). The dashed line is the true value. The push moves each reading and the mean by the same distance, and it leaves the scatter as it was. The numbers are made up for this drawing.
:::

This is the second half of the law of @sec:the-mean-of-many: repeating does nothing against an error that is the same each time. So what does help? Change what the readings share. Use a second bottle of standard from another supplier, another balance, another day or another person. If the results move by more than their scatter allows, you have found a push.

Even without knowing the cause you can plan for it. You may weigh 80 coins and want the mean of all 2000. If the 80 come from one package, the mean is uncertain by
$$ \sqrt{(\qty{0.0073}{g})^2 + \frac{(\qty{0.0344}{g})^2}{80}} = \qty{0.0083}{g}. $$
Take ten from each of the eight packages instead. Then all eight pushes are in your mean, each with the same share as in the mean of all 2000, so they cannot move one away from the other. Only the single coins still scatter:
$$ \frac{\qty{0.0344}{g}}{\sqrt{80}} = \qty{0.0038}{g}. $$
The work is the same, and the mean is more than twice as good (@fig:sca-eighty-coins).

::: figure fig:sca-eighty-coins {fig=f3-03-eighty-coins width=0.85}
Two ways to take 80 of the 2000 coins, and the uncertainty of the mean that each way gives. Top: all from one package. Bottom: ten from each of the eight. The two values are computed from the scatter that we found for the coins. Data: [@shkedy2006].
:::

Ask a wider question, and part of the push is back. For all the coins that the mint makes, your eight packages are only a sample of many, and the mean of their pushes is uncertain too:
$$ \sqrt{\frac{(\qty{0.0073}{g})^2}{8} + \frac{(\qty{0.0344}{g})^2}{80}} = \qty{0.0046}{g}. $$
A chemist who takes soil from a field or water from a lake has the same choice, and Chapter 11 is about it.

::: check chk:what-repeating-cannot-do
1. A thermometer reads 0.4 °C too high. You read it 100 times, and $s = 0.2$ °C. How far is the mean from the true temperature, roughly?
2. Someone checks a titration with ten repeats on one afternoon and finds $s/\sqrt{N} = 0.01$ mL. Name two errors that this number cannot contain.
3. Why do the open dots in @fig:sca-foretold-and-found follow the line, although the 2000 masses are the same?
4. Four bakers each weigh 50 of their own rolls. The four means scatter much more than $s/\sqrt{50}$. What have you learned?
:::

Scatter is the part of the error that shows itself. It makes a crowd, and the crowd can be measured. The other part, the push that sits in all readings, makes no crowd and gives no sign. By the way, the hundred results of the rod have something of this kind in them, and we have walked past it. Chapter 4 goes back and finds it.
