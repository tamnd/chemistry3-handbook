---
title: Digits follow the doubt
---

Type Rayleigh's four masses into a spreadsheet and ask for the mean. The answer is 2.3000775 g. Ask for the standard deviation and divide it by two, and you get 0.000909619 g. The machine is not wrong. It has no idea what the numbers are for, so it prints as many digits as fit into the cell.

Chapter 1 had two rules for what to do now: write the uncertainty with one digit, or with two when the first is a 1 or a 2, and end the value at the same decimal place. You had to take them on trust. Let us see where they come from, and what it costs to break them.

## How many digits for the doubt? {#sec:rep-digits-of-the-doubt}

The uncertainty is the first thing to round, because the value follows it. How many of the digits 909619 mean something?

The 0.0009 came from four readings, and a standard deviation from four readings is not well known. By @eq:sca-s-of-s it is uncertain by $1/\sqrt{2 \times 3} = 0.41$ of itself. So the standard uncertainty of the mean may as well be 0.0005 g or 0.0013 g. The first digit, the 9, is only a rough guide. The five digits behind it are the arithmetic of a spreadsheet.

Then why not always take one digit? Because rounding to one digit can do harm of its own, and how much depends on the first digit. Round 0.0014 to 0.001, and almost a third of the doubt is gone. Round 0.0094 to 0.009, and you have lost one part in 24. @fig:rep-one-digit-or-two shows the change for all numbers between 1 and 10.

::: figure fig:rep-one-digit-or-two {fig=f3-07-one-digit-or-two width=0.85}
How much an uncertainty can change when you round it. The thin line is for one digit. It is worst when the first digit is a 1 or a 2. The thick line is for the rule of this book, with two digits there.
:::

With one digit an uncertainty that begins with 1 can change by a third, and one that begins with 2 by a fifth. With a second digit in these two places it never changes by more than about 14 percent. With up to 25 readings that is less than what we do not know about it anyway. This is the reason for the rule, and it is a reason of taste as much as of logic. Some laboratories always write two digits. The guide that laboratories share says "at most two significant digits" and leaves the rest to common sense [@jcgm2008, 7.2.6]. It adds that you may round an uncertainty up when it is close: 10.47 may become 11.

## Where does the value end? {#sec:rep-where-the-value-ends}

For Rayleigh's mean the uncertainty is 0.0009 g, and so the value ends at the fourth decimal: 2.3001 g. Chapter 1 called digits behind this place ink without meaning. We can now say how little they mean.

::: derivation der:rep-rounding (What rounding a value costs) {lean="none: the rule for the sum of squares and the step are derived elsewhere, and the rest is arithmetic"}
A value has the standard uncertainty $u$. You round it to steps of $d$.

1. Rounding a value does the same as a scale that rounds. By @eq:val-step it adds a doubt of $d/\sqrt{12}$.
2. We know nothing about where the value lies between two steps. So the error of the measurement and the error of rounding do not know of each other, and their squares add (@eq:sca-squares-add):
$$ u_\mathrm{total} = \sqrt{u^2 + \frac{d^2}{12}} = u\,\sqrt{1 + \frac{1}{12}\left(\frac{d}{u}\right)^2}. $$ {#eq:rep-rounding}
3. Take $d = u/10$. The term under the root is $1 + 0.01/12 = 1.00083$, and the root is 1.0004. The doubt has grown by 0.04 percent.
4. Take $d = u$. The root is 1.041, so the doubt has grown by 4 percent.
5. Take $d = 10\,u$. The root is 3.06. Now the rounding is a larger error than the whole measurement.
:::

For Rayleigh's mean, $d = 0.0001$ g and $u = 0.00091$ g, so the case is close to step 3. Nothing is lost at the fourth decimal. A fifth one would save five parts in ten thousand of an uncertainty that is itself unknown by 41 percent. @fig:rep-cost-of-rounding has the whole curve.

::: figure fig:rep-cost-of-rounding {fig=f3-07-cost-of-rounding width=0.85}
How the doubt grows when a value is rounded to steps of $d$. Up to a step as large as $u$ almost nothing happens. Beyond it the rounding takes over. The dots are for Rayleigh's mean with two, three, four and five decimals. The axis of $d/u$ is logarithmic.
:::

Look where the curve starts to climb. With three decimals, 2.300 g, the doubt would grow by only 5 percent. So the rule keeps one digit more than you need for one reading of the result. That is a small reserve for the next person, who will compute with your number and round again. A digit too many does little harm. What does harm is a digit too few, and one that nobody can judge because the uncertainty is missing.

What did Rayleigh do himself? In the paper of 1894 the mean stands as 2.30008 g [@rayleigh1894, page 106 of the Scientific Papers]. In the next paper, one year later, he and William Ramsay put it into a list with others, and there it is 2.3001 g [@rayleighramsay1895, pages 130 and 132 of the Scientific Papers]. Neither page gives an uncertainty.

## Which digits can you believe? {#sec:rep-digits-in-grey}

Here is a question that looks simple. We write 2.3001 g. Is the last digit, the 1, right?

Most probably not. Our picture of what we know is a bell with its middle at the mean and with the width 0.0009 g. How often would the true value, rounded to four decimals, be 2.3001? The answer is 4 times in 100. The digit before it does a little worse than a coin toss: the true value rounds to 2.300 in 42 of 100 cases. The 2.30 is safe. @fig:rep-digits-in-grey prints each digit as dark as its chance.

::: figure fig:rep-digits-in-grey {fig=f3-07-digits-in-grey interactive=digits-in-grey width=1}
The mean of the four weighings as a spreadsheet prints it, and how far to believe it. The number under a digit is the chance that the true value and the mean are equal when both are rounded at this place. It is computed for a bell with $u = 0.0009$ g.
:::

So why do we write a digit that is wrong 96 times in 100? Because the digits of a result are not a list of safe ones. They say where the middle of a range lies. If you cut the 1 because it is not certain, and then the third zero because it is only a coin toss, you arrive at 2.30 g. That moves nothing here, by luck. With 2.3047 ± 0.0009 g it would move the middle by five uncertainties. The doubt belongs into the uncertainty, and the value stays where the readings put it (@fig:rep-cut-to-the-safe-digits).

::: figure fig:rep-cut-to-the-safe-digits {fig=f3-07-cut-to-the-safe-digits width=0.85}
Two values with the same standard uncertainty of 0.0009 g, and the place where a cut to 2.30 g puts them. The first moves by a tenth of its bar. The second moves by five bars. Only the first value is from Rayleigh.
:::

::: example ex:rep-three-ends (Three ends for one mean)
Write the mean 2.3000775 g with the scatter of one weighing, with the standard uncertainty of the mean, and with the wide range of the third chemist. The machine gives 0.0018192, 0.00090962 and 0.0028944 g for them.

The first begins with a 1 and the third with a 2, so both keep two digits. The second begins with a 9 and keeps one. All three end at the fourth decimal:
$$ \qty{0.0018}{g}, \qquad \qty{0.0009}{g}, \qquad \qty{0.0029}{g}, \qquad \text{and the value is } \qty{2.3001}{g}. $$
In the short form of Chapter 1 the second one is 2.3001(9) g. The bracket holds the uncertainty in units of the last digit. By how much did rounding move the value? By 0.00002 g, a fortieth of its uncertainty.
:::

## The rule from school {#sec:rep-school-rule}

You may have learned another rule, one without any uncertainty. It counts digits.

::: definition def:rep-significant-digits (Significant digits) {lean="none: a definition of a word, with nothing to prove"}
The **significant digits** of a number are all its digits from the first one that is not zero to the last one written.
:::

So 0.0775 has three, and 2.3001 has five. The zeros in front only say where the point is, and they go away when you change the unit. Zeros at the end count, because somebody wrote them for a reason: 2.30 g claims more than 2.3 g. With a whole number such as 2300 you cannot tell, and then a power of ten helps. $2.30 \times 10^3$ has three.

The rule from school says: a product or a quotient gets as many significant digits as the factor with the fewest. It is a quick way to follow the doubt when nobody has written the doubt down. It takes the last digit of each number as the uncertain one. How good is it?

::: example ex:rep-school-rule (A tile and the rule from school)
A tile is 9.9 cm wide and 10.1 cm long, and each length has the standard uncertainty 0.1 cm. How large is its area?

*By the rule.* The width has two significant digits and the length three. The product 99.99 gets two:
$$ \qty{1.0}{} \times 10^2\ \mathrm{cm^2}. $$
*With the doubt.* Both lengths are uncertain by 1 percent. An error of the width by 1 percent changes the area by 1 percent, and the same holds for the length. The two errors do not know of each other, so their squares add, and the area is uncertain by $\sqrt{1.01^2 + 0.99^2} = 1.41$ percent. That gives
$$ \qty{100.0}{cm^2} \pm \qty{1.4}{cm^2}. $$
The last digit of $1.0 \times 10^2$ is worth 10 cm². So the rule rounds to a step that is seven times the uncertainty. If the lengths had been 9.8 and 10.4 cm, the area would be 101.9 cm², and the rule would move it by more than one uncertainty.
:::

Why did it go so wrong? The rule counts digits, and "two significant digits" is a loose promise. For 9.9 one step of the last digit is 1 percent of the number. For 1.1 it is 9 percent. Both have two digits. So the rule can be off by a factor of ten, and it is worst for numbers that lie on both sides of a power of ten, such as 9.9 and 10.1 (@fig:rep-school-rule-fails).

::: figure fig:rep-school-rule-fails {fig=f3-07-school-rule-fails width=1}
(a) One step of the last digit, as a part of the number, for all numbers with two significant digits. (b) The area of the tile with its uncertainty, and the marks on which the rule from school can put it. Up to 100 the marks are 1 cm² apart, and the next one is at 110.
:::

Use the rule from school when you have nothing better, for a bill or a quick check. Write one more digit than it allows, if you compute on. As soon as you know the uncertainties, you do not need it.

::: check chk:digits-follow-the-doubt
1. Write these results as they should be reported: 4.18369 J with a standard uncertainty of 0.0467 J, 1013.27 hPa with 1.38 hPa, and 0.0061492 mol with 0.0000271 mol.
2. A colleague writes 25.4 ± 0.03 mL. What is wrong, and what can you not repair?
3. How many significant digits do 0.00820, 1.0040 and 600 have?
4. The readings of a scale would scatter by 0.5 g, if its display had no steps. It has steps of 1 g. How large is the doubt of one reading, and how much of it is the fault of the display?
:::

Rayleigh's mean now has the right number of digits, whichever uncertainty you put behind it. But three different ones still stand after the same sign. What does a ± mean?
