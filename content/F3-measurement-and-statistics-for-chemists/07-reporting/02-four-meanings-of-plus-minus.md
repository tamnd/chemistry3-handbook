---
title: Four meanings of plus-minus
---

A measuring flask says "100 mL ± 0.10 mL". A paper says "5.3 ± 0.3 mmol/L". The certificate of a reference material says "2.4 ± 0.4 mg/kg". The sign is the same in all three. The number behind it answers a different question each time, and if you treat them alike, your result will be wrong by a factor that you cannot see.

## One sign and four questions {#sec:rep-one-sign}

Most of the ± that you meet in chemistry belong to one of the four kinds in @fig:rep-four-meanings.

*How far does one reading lie from the mean?* This is the standard deviation $s$. It describes a method or a crowd of samples. More readings do not make it smaller.

*How well is the mean known?* This is the standard uncertainty $u$. For a plain mean it is $s/\sqrt{N}$, and it shrinks when you go on measuring. In other cases it comes from the budget of Chapter 5.

*Where does the value lie, if I want to be right most of the time?* Then somebody has taken $u$ and made it wider on purpose, by a factor of two or so.

*What does the maker promise?* The volume of the flask lies between 99.90 and 100.10 mL, or it should not have left the factory. This is a limit. Nothing is said about where in between.

::: figure fig:rep-four-meanings {fig=f3-07-four-meanings width=1}
Four pictures behind the same sign. The width that the ± gives is coloured. (a) The scatter of single readings. (b) The mean of four of them, and its standard uncertainty. (c) The same mean with a range that is twice as wide. (d) The limits of a maker, with any value between them as likely as another.
:::

The third kind needs a name, because it is the one on most certificates.

::: definition def:rep-coverage (Expanded uncertainty) {lean="none: a definition, with nothing to prove"}
Multiply a standard uncertainty $u$ by a number $k$ that you choose, and you get the [expanded uncertainty]{.idx}
$$ U = k\,u. $$ {#eq:rep-coverage}
The number $k$ is the **coverage factor**. It lies mostly between 2 and 3.
:::

Where does the 2 come from? If the errors follow the bell and $u$ is well known, the range $x \pm 2u$ holds the true value in about 95 of 100 cases (@mod:sca-bell). The guide says the same, and adds that $k = 3$ gives about 99 [@jcgm2008, 6.3.3]. Both numbers fail when $u$ comes from three or four readings. The next section repairs that.

A capital $U$ tells you nothing new about the measurement. It has the same information as $u$, stretched. So why use it? Because of who reads it. A chemist who computes on needs $u$, since squares of standard uncertainties add. A customer who asks "is there less than 0.5 in it?" is served by a range that holds in most cases. For the customer, $U$ is the more honest number.

## Back to one standard uncertainty {#sec:rep-back-to-u}

To compute with the numbers of others, bring them all to the same kind first. That kind is $u$, and @fig:rep-back-to-u shows the way for the three lines above.

::: example ex:rep-back-to-u (Three numbers from three places)
Find the standard uncertainty behind each of the three lines at the beginning of this section.

1. *The flask, 100 mL ± 0.10 mL.* It is a limit of $a = 0.10$ mL to each side. If any value between the limits is equally likely, then the flask is like a scale with a step as wide as the whole range, $d = 2a$, and @eq:val-step gives
$$ u = \frac{2a}{\sqrt{12}} = \frac{a}{\sqrt{3}} = \qty{0.058}{mL}. $$
A maker who aims at the middle produces more flasks near it than at the edge. If you believe that, a triangle is the better picture, and it gives $a/\sqrt{6} = 0.041$ mL. @fig:rep-flat-or-triangle has the two shapes. There is no proof for either choice. Say which one you took.
2. *The certificate, 2.4 ± 0.4 mg/kg.* On its next page it says "expanded uncertainty, $k = 2$". So $u = 0.4/2 = 0.2$ mg/kg.
3. *The paper, 5.3 ± 0.3 mmol/L.* Below the table stands "mean ± standard deviation, $N = 9$". So 0.3 is the scatter of single results, and the mean has $u = 0.3/\sqrt{9} = 0.1$ mmol/L.

Not one of the three numbers could be used as it stood.
:::

::: figure fig:rep-flat-or-triangle {fig=f3-07-flat-or-triangle width=1}
Two beliefs about the same flask of 100 mL ± 0.10 mL, over a scale in mL. (a) Each volume between the limits is equally likely, and one standard uncertainty is 0.058 mL. (b) Most flasks lie near the middle, and it is 0.041 mL. The coloured part goes one standard uncertainty to each side.
:::

::: figure fig:rep-back-to-u {fig=f3-07-back-to-u width=1}
Three places, three ways back to a standard uncertainty. The words that you need stand beside the number, on the next page or below the table. The flask, the certificate and the table are drawn by us.
:::

In each case the way back needs a word or two that did not stand beside the ±. For the paper you even need two things, the kind and the number of readings. What if they are missing? @fig:rep-same-number takes one line, 10.0 ± 0.6, and reads it in four ways. The largest answer is three times the smallest.

::: figure fig:rep-same-number {fig=f3-07-same-number width=0.85}
What "10.0 ± 0.6" can mean. Each bar is the standard uncertainty of the mean that follows from one reading of the sign. For the first bar the number of readings is 9.
:::

You cannot find out from the number which reading is right. A look at the size can help: if a method with a good balance has "± 5 percent", it is hardly the uncertainty of a mean. But this is guessing. You can write to the authors, and if they do not answer, say in your own report which meaning you took and what the other one would change.

## What to write yourself {#sec:rep-what-to-write}

It takes one half of a sentence to spare your reader all this. The guide has a surprising piece of advice here. It says that the ± should be avoided whenever possible for a standard uncertainty, because so many readers take it for a wide range that is nearly certain [@jcgm2008, 7.2.2]. It prefers the bracket, or a line such as "$m = 2.3001$ g with $u = 0.0009$ g".

The sign will not go away, and in this book we use it as well. But we never let it stand without its meaning. Here is a form for each of the three chemists of the opening:

1. "The weighings scatter with a standard deviation of 0.0018 g ($N = 4$)."
2. "The mean is 2.3001(9) g, where the bracket gives the standard uncertainty from four weighings."
3. "The mean is 2.3001 ± 0.0029 g. The range is meant to hold the mean of endless weighings in 95 of 100 such cases ($N = 4$, $k = 3.18$)."

Read them one after the other. The quarrel is gone. Nobody would think that the second chemist worked better than the first. Each line says what was done, and from each you can compute the other two (@fig:rep-three-lines-one-story).

::: figure fig:rep-three-lines-one-story {fig=f3-07-three-lines-one-story width=1}
The three numbers behind the ± as lengths, all to one scale, and the steps between them. With $N = 4$ each step goes in both directions.
:::

If a report has room for only one number, take the standard uncertainty and give $N$. All else follows from these two.

::: check chk:four-meanings
1. The guide has this example for a mass: "(100.02147 ± 0.00079) g", with $k = 2.26$ [@jcgm2008, 7.2.4]. How large is the standard uncertainty?
2. A thermometer is sold with "± 0.5 °C". Which of the four kinds is this, and which $u$ do you take?
3. You weigh 25 tablets. A friend asks, "How much do the tablets differ?" A second one asks, "How heavy is a tablet on average?" Which number goes behind the ± in each answer?
4. A table gives 12 ± 3 mg/L and says nothing more. Between which values can the standard uncertainty lie, if the 3 is one of the four kinds and there were at most 9 readings?
:::

Each time that a range was to hold "95 of 100", we needed a well-known $u$. Rayleigh had four weighings. What is a $k$ of 2 worth then?
