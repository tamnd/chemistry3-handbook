---
title: A Witness Made of Numbers
---

All witnesses so far were instruments. The one that turned the case of hexacyclinol was a calculation. How does one question such a witness, and when does it lie?

## Ask for a forecast {#sec:wrg-forecast}

Give a computer a structure, and it can work out where the atoms stand and how the electrons are spread around them. From the electrons it gets the small magnetic field at each carbon nucleus, and from this field a shift in ppm. How it does this is a matter for volume Q2. Here you need only two facts. The computer gives a number for *each* carbon atom, and each number has an error.

How large is the error? You cannot learn this from the unknown substance. Rychnovsky first tried his method on three natural substances whose structures were known. The means of the misses were below 2 ppm, and no single miss was larger than 5 ppm [@bachrachhexacyclinol2007]. Now he had a ruler for his witness, and only then did he put the question.

- For the old structure of hexacyclinol the mean miss was 6.8 ppm, and five lines missed by more than 10 ppm.
- For the new one it was 1.8 ppm, and the largest miss was 5.8 ppm [@bachrachhexacyclinol2007].

The second suspect behaves like the three known substances. The first one does not. This is the whole argument, and it rests on the test that came *before*.

::: figure fig:wrg-band {fig=a2-13-measured-against-computed width=1}
One point for each carbon atom: across, the measured shift, and up, the computed one. A perfect witness puts all points on the line. The grey band is the largest error in a test with known substances. Which two points of suspect B leave the band? All numbers are invented for this page.
:::

## One number for a list {#sec:wrg-mean}

Two lists of 23 numbers are hard to compare by eye. So we make one number out of them. For each carbon atom take the computed shift less the measured one, and call it the deviation $d$. Then take the mean of the *sizes*, without the signs. Otherwise a miss of $+8$ and one of $-8$ would cancel, and the worst list would look perfect. For $N$ carbon atoms the mean deviation is
$$ \bar d = \frac{|d_1| + |d_2| + \dots + |d_N|}{N} . $$ {#eq:wrg-mean}

::: example ex:wrg-two-lists (Two suspects, eight carbon lines)
The deviations in ppm, invented for this page:

| Carbon atom | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Suspect A | 1.2 | −0.8 | 2.1 | −1.5 | 0.4 | −2.3 | 1.0 | −0.6 |
| Suspect B | 0.9 | −1.1 | 7.4 | −1.8 | 0.7 | −8.2 | 1.3 | −0.4 |

The sizes add to 9.9 for A and to 21.8 for B. Divided by eight, the mean deviations are 1.24 and 2.73 ppm.

So A is better, but is 2.73 bad? Look at the single lines before you answer (@fig:wrg-sticks). Six lines of B are as good as those of A. Two of them, 3 and 6, miss by more than 7 ppm. Leave these two out, and the mean deviation of B is 1.03 ppm, *better* than the 1.24 of A.
:::

::: figure fig:wrg-sticks {fig=a2-13-sticks-of-two-suspects width=1}
The eight deviations of each suspect, up for "too high" and down for "too low". The dashed lines are at 2 ppm, the error from the tests. Cover the bars of carbon atoms 3 and 6 with a finger, and say which suspect looks better. Invented for this page.
:::

This is the lesson of the page. *A mean hides its worst line.* Six good lines pay for two bad ones, and the two bad ones are the message: around the carbon atoms 3 and 6 the drawing is wrong. A wrong structure is seldom wrong everywhere. So always print the largest deviation beside the mean, as the reports on hexacyclinol do.

::: figure fig:wrg-three-views {fig=a2-13-three-views-verdict width=1}
Three views of one verdict. What the instrument shows: a list of lines. What we think is there: two suspects with the same atoms. What we write: one number for the distance of each suspect from the list.
:::

One warning belongs here. The list does not say which line belongs to which atom. If you do not know it, you sort both lists by size and pair them in that order. This makes every suspect look a little better than it is, also the wrong ones.

## From a distance to odds {#sec:wrg-odds}

Can we turn the deviations into a chance? Yes, but only with three assumptions. Read them slowly, because the next section attacks them.

::: theorem thm:wrg-odds (The odds of two suspects) {lean="none: a statement about a model of errors, derived in the proof below"}
One of two suspects, A and B, is the right one, and before the measurement both are equally likely. The deviations of the right suspect are spread like a bell curve around zero with the spread $\sigma$. The error of one line says nothing about the error of another. Then the odds of A against B are
$$ \frac{P_\mathrm{A}}{P_\mathrm{B}} = \exp\left(\frac{S_\mathrm{B} - S_\mathrm{A}}{2\sigma^2}\right), $$ {#eq:wrg-odds}
where $S$ is the sum of the squares of the deviations of a suspect.
:::

::: proof {of=thm:wrg-odds}
On the bell curve a deviation $d$ has a chance that is proportional to $\exp(-d^2/2\sigma^2)$. The errors do not know of each other, so the chances multiply, and the exponents add. For a whole list the chance is proportional to $\exp(-S/2\sigma^2)$. Divide the chance for A by the one for B, and everything that is equal cancels. What is left is @eq:wrg-odds.
:::

::: example ex:wrg-odds (A million to one)
The squares of the deviations in @ex:wrg-two-lists add to $S_\mathrm{A} = 15.55$ and $S_\mathrm{B} = 129.60$. Take $\sigma = 2$ ppm. Then
$$ \frac{\qty{129.60}{} - \qty{15.55}{}}{2 \times 2^2} = \qty{14.26}{}, \qquad \mathrm{e}^{\qty{14.26}{}} \approx \qty{1.6}{} \text{ million}. $$
The odds are 1.6 million to one for A. In percent, A has 99.99994. Almost all of it comes from the two bad lines, whose squares are 54.8 and 67.2.
:::

This is the idea behind a tool that chemists use under the name DP4 [@smithgoodman2010]. The real tool first corrects the computed list with a straight line. In place of the bell curve it uses a curve with broader ends, so that one line that is far off counts less [@dealbuquerque2024]. In a test with 69 substances DP4 picked the right suspect in 75 % of the cases, and a later version that also uses couplings did it in 96 % [@dealbuquerque2024]. Remember the 75 % when a screen shows you 99.99994.

## How wide is the error? {#sec:wrg-wider}

Where did $\sigma = 2$ ppm come from? From tests with *other* molecules. If your molecule has a strained ring, or an atom that the test molecules did not have, the error may be larger. Nobody can tell you by how much. So try it.

::: example ex:wrg-wider-error (The same lists, a more careful person)
Take $\sigma = 4$ ppm and change nothing else:
$$ \frac{\qty{129.60}{} - \qty{15.55}{}}{2 \times 4^2} = \qty{3.56}{}, \qquad \mathrm{e}^{\qty{3.56}{}} \approx 35 . $$
From 1.6 million to 35! Suspect A still leads, with 97 %. But three in a hundred is a chance that you meet in daily life.
:::

The error stands *squared* in the exponent. Twice the error makes the exponent four times smaller, and the odds collapse. In @fig:wrg-slider you can watch it.

::: figure fig:wrg-slider {fig=a2-13-error-slider width=1 interactive=odds-and-error}
How the odds of A against B fall when the error grows. Each step up on the scale is a factor of ten. The paper shows three errors. On a screen you move the error. Computed with @eq:wrg-odds from the invented lists of @ex:wrg-two-lists.
:::

What does the number of a program tell you, then? The *order* of the suspects is stable here, because A leads at each error. The size of the lead is not. When you print odds, print the error with them.

::: figure fig:wrg-stand-out {fig=a2-13-check-stand-out width=1}
Three suspects, P, Q and R, and their deviations for ten carbon atoms. The mean deviation stands beside each. Invented for this page.
:::

::: check chk:wrg-stand-out
Look at @fig:wrg-stand-out. The test with known substances gave a mean of 1.5 ppm, with 4 ppm for the worst line.

1. P and Q have the same mean deviation. Which of them stays on the list, and why?
2. R is too high for all ten atoms, by nearly the same amount. What would you check before you strike it out?
3. Which carbon atom of the bad suspect would you look at first?
:::
