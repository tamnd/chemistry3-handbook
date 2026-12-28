---
title: A Line by Hand
---

Here you draw an isochron with a ruler, and then you compute it. The granite is invented, so that nobody has to hunt for a stone. Only the half-life is real. You need a pencil, a ruler, a sheet of squared paper and a calculator with a logarithm. Two readers are better than one.

## The question {#sec:wcl-hand-question}

*How far apart are the ages of two people who lay a ruler on the same five points?*

| Mineral | $x = {}^{87}\mathrm{Rb}/{}^{86}\mathrm{Sr}$ | $y = {}^{87}\mathrm{Sr}/{}^{86}\mathrm{Sr}$ |
|:--|--:|--:|
| plagioclase | 0.2 | 0.7109 |
| hornblende | 1.1 | 0.7259 |
| feldspar with potassium | 3.0 | 0.7678 |
| muscovite | 5.8 | 0.8174 |
| biotite | 9.4 | 0.8925 |

Table: Five minerals of an invented granite. We chose an age and a start, and gave each point a small error by chance.

::: lab lab:wcl-a-line-by-hand (An isochron with ruler and sums) {kind=data data=made-up-samples}

1. *Foretell.* Which mineral shows the start best, and which one shows the slope best?
2. *Draw.* Put $x$ on the lower axis from 0 to 10, and $y$ on the upright axis from 0.70 to 0.90. Mark the five points.
3. *Lay the ruler.* Draw the line that looks best to you. It need not go through any point. The other reader does the same on a sheet of her own, without looking.
4. *Read.* Read $y$ at $x = 0$ and at $x = 10$. The slope is the difference divided by 10.
5. *Compute the age* from $t = \ln(1+s)/\lambda$, with $\lambda = 1.395 \times 10^{-11}$ in one year.
6. *Compute the line.* Fill in the table of sums below. Then $s = \dfrac{n\sum xy - \sum x \sum y}{n\sum x^2 - (\sum x)^2}$ and $y_0 = \dfrac{\sum y - s\sum x}{n}$, with $n = 5$.
7. *Misses.* For each mineral compute how far it lies above or below the computed line.
8. *Compare.* How far apart are the two ages from the rulers? How far is each from the computed one?

| Mineral | $x$ | $y$ | $x^2$ | $xy$ |
|:--|--:|--:|--:|--:|
| plagioclase | 0.2 | 0.7109 | 0.04 | 0.14218 |
| hornblende | 1.1 | 0.7259 | | |
| feldspar with potassium | 3.0 | 0.7678 | | |
| muscovite | 5.8 | 0.8174 | | |
| biotite | 9.4 | 0.8925 | | |
| sum | | | | |

:::

## Compare {#sec:wcl-hand-compare}

Do your own first.

*The sums* are $\sum x = 19.5$, $\sum y = 3.9145$, $\sum x^2 = 132.25$ and $\sum xy = 16.37449$. They give $s = 0.0197$ and $y_0 = 0.7060$. The age is
$$ t = \frac{\ln(\qty{1.0197}{})}{\qty{1.395e-11}{}} = \qty{1.40e9}{}\ \text{years}. $$

*The misses* are +0.9, −1.8, +2.6, −3.0 and +1.2 thousandths, from plagioclase to biotite. Their scatter gives the slope an uncertainty of 0.0004 and the age one of 0.025 Ga. So the age is $1.40 \pm 0.03$ Ga.

*The rulers.* A slope that is wrong by 0.0004 lifts the line at $x = 10$ by 0.004. That is one fifth of a square, if a square stands for 0.02. We have not tested how well readers do this. If your two ages lie within 0.1 Ga, you have both done careful work.

*The two best points.* Take only plagioclase and biotite, and you get 1.40 Ga again. Take hornblende and the feldspar next to it, and you get 1.56 Ga. The first pair has a long lever and the second a short one.

*The secret.* We made these numbers from 1.40 Ga and a start of 0.7060, and then gave each $y$ an error. The line found both again.

## Change one thing {#sec:wcl-hand-change}

Heat the granite once more, a short time ago, so that biotite loses a part of its strontium-87. Put its point at $y = 0.850$ and draw again. What age does the line of five give? What age does the line of the other four give? How would you notice which of them to trust, if nobody had told you about the heat?
