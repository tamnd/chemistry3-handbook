---
title: The number e
---

Radon-222 is a radioactive gas. Tables of nuclear data give two numbers for its decay. The first is the half-life, 3.8232 days [@lnhb]. The second is a constant, and it says that radon is lost at 18.13 % per day.

Take 1000 atoms of radon and wait for one day. How many are lost? It sounds like 181. But a count would give about 166. The half-life agrees with the 166. Is the 18.13 % wrong?

It is right. The words "per day" have led us into a trap. A car leaves a town at 50 kilometres per hour, and it slows down all the time. After an hour it is not 50 km away. The 50 is a *speed*, and it was true at the start. The 18.13 % per day is a speed too. It is a share of the atoms that are there *now*, and during the day there are fewer and fewer of them.

## Ever smaller steps {#sec:lgs-steps}

How do you calculate with a speed that changes all the time? Cut the day into pieces, and act as if the speed changed only between two pieces.

Two pieces first. In half a day the share is half of 18.13 %, which is 9.065 %. What stays is $1 - 0.09065 = 0.90935$ of the atoms. The second half of the day begins with fewer atoms, and it leaves the same share of them:

$$ \qty{0.90935}{} \times \qty{0.90935}{} = \qty{0.8269}{}. $$

So 827 atoms are left. With one single piece there were 819. Go on, with four pieces, with 24 hours, with a thousand:

| Pieces of the day | 1 | 2 | 4 | 24 | 1000 |
| --- | --- | --- | --- | --- | --- |
| Left of 1000 atoms | 818.7 | 826.9 | 830.7 | 833.6 | 834.2 |

The numbers climb, but they do not climb for ever. They settle at 834.2. So 165.8 atoms are lost, on average, as the count says.

This way of cutting works for every speed that is a fixed share of what is there. It would be good to do it once and for all. So take the simplest case. Something grows with a speed of 100 % per day, and we start with one piece of it. @fig:lgs-steps-to-e shows what the cutting does.

::: derivation der:lgs-e (Growth in ever smaller steps) {lean="none: the library Mathlib has this limit"}
*One step.* The whole day at the speed of its start: 1 becomes $1 + 1 = 2$.

*Two steps.* Each half day adds a half of what is there. The factor is $1 + \frac12$, and it comes twice: $1.5^2 = 2.25$.

*Twelve steps.* Each step adds a twelfth, twelve times: $\left(1 + \frac{1}{12}\right)^{12} = 2.6130$.

*$n$ steps.* Each step adds one $n$th, $n$ times. The result is
<!-- chb:allow U003, U004 n is a count of steps, a pure number -->
$$ \left(1 + \frac{1}{n}\right)^n. $$

| $n$ | 1 | 2 | 12 | 365 | 1,000,000 |
| --- | --- | --- | --- | --- | --- |
| Result | 2 | 2.25 | 2.6130 | 2.7146 | 2.71828 |

More steps always give a little more, because each step can build on the ones before. But the gain gets smaller. The numbers go to a limit, 2.718281828 and so on. The proof that there is one is in volume math3:N1. The limit has the name $\mathrm{e}$.
:::

::: figure fig:lgs-steps-to-e {fig=f1-02-steps-to-e width=1}
Growth with a speed of 100 % per day, with the speed corrected once, twice and four times a day, and without a break. The more often you correct, the closer you come to the smooth curve. After a day this curve is at $\mathrm{e}$.
:::

So $\mathrm{e}$ is what one becomes when it grows for one unit of time at a speed of 100 %, without a break. Now go back to other speeds. At 200 % per day, one day does as much as two days at 100 %, so 1 becomes $\mathrm{e} \times \mathrm{e} = \mathrm{e}^2$. At 40 % for one day it becomes $\mathrm{e}^{0.4}$. A loss is a growth with a minus sign. At the speed $k$, after the time $t$,

$$ N = N_0\,\mathrm{e}^{-kt}. $$ {#eq:lgs-decay}

Here $N_0$ is the amount at the start, and $N$ is what is left. Test it on the radon: $k = \qty{0.1813}{1/d}$ and $t = \qty{1}{d}$ give $\mathrm{e}^{-0.1813} = 0.8342$. That is the number at which the row of the table settled.

::: pitfall pit:lgs-units (The exponent is a pure number)
A power such as $\mathrm{e}^{3\,\mathrm{d}}$ has no meaning, so in $kt$ the units must cancel. If $k$ is given per day and the time in hours, turn one of them first. Twelve hours are 0.5 d, and $kt = 0.1813 \times 0.5 = 0.0907$. A person who puts in 12 gets $\mathrm{e}^{-2.18} = 0.11$, as if nine tenths of the radon were gone before dinner. The calculator does not complain.
:::

## The base with slope one {#sec:lgs-slope-one}

But why such an odd number as a base? You could write the same decay with 10 or with 2. Look at the start of the curves in @fig:lgs-slope-one. Each of them goes through 1 at $x = 0$, since any number to the power 0 is 1. How steep are they there? Take a small step, $x = 0.01$:

$$ 2^{\qty{0.01}{}} = \qty{1.0070}{}, \qquad \mathrm{e}^{\qty{0.01}{}} = \qty{1.0101}{}, \qquad 3^{\qty{0.01}{}} = \qty{1.0110}{}. $$

With the base 2 the curve has risen by 0.0070 in a step of 0.01, so its slope is about 0.70. With the base 3 the slope is about 1.10. With $\mathrm{e}$ it is 1, and the small rest goes away when the step gets smaller.

::: figure fig:lgs-slope-one {fig=f1-02-slope-one width=1}
Three curves through the same point, with their tangents there. The base $\mathrm{e}$ is the one for which the tangent rises by one when you go one to the right.
:::

That is the gift of this base. For a small $x$ you can write

$$ \mathrm{e}^x \approx 1 + x, $$ {#eq:lgs-small-x}

and the speed stands openly in the exponent. In $\mathrm{e}^{-0.1813\,t/\mathrm{d}}$ you *read* that the loss begins with 18.13 % per day. Written with the base 10, the same decay is $10^{-0.0787\,t/\mathrm{d}}$. It gives the same numbers, but 7.87 % is no speed of anything. The base $\mathrm{e}$ is no better for calculating. It is better for reading.

## The natural logarithm {#sec:lgs-ln}

Each base has its own question. For the base 10 it was "ten to which power is this?" For the base $\mathrm{e}$ it is "$\mathrm{e}$ to which power is this?"

::: definition def:lgs-ln (Natural logarithm) {lean="none: a definition, with nothing to prove"}
The **natural logarithm** of a positive number $x$ is the exponent that turns $\mathrm{e}$ into $x$. It is written $\ln x$:
$$ y = \ln x \qquad\text{means}\qquad \mathrm{e}^y = x. $$
:::

So $\ln \mathrm{e} = 1$, $\ln 1 = 0$, and $\ln \mathrm{e}^{-3} = -3$. You have to learn no new rules. The three rules of @sec:lgs-rules came from "exponents add", and that holds for every base. Read $\ln$ in place of $\log_{10}$, and they are true again.

You also have to buy no second ruler. The two kinds of logarithm are the same ruler with two sorts of marks, like a ruler with inches along one edge and centimetres along the other (@fig:lgs-two-bases).

::: derivation der:lgs-change-of-base (From one logarithm to the other) {lean="none: the library Mathlib has this rule"}
How long is one step of ten, measured in steps of $\mathrm{e}$? This is the question "$\mathrm{e}$ to which power is 10?", and a calculator gives
$$ \ln 10 = \qty{2.302585}{}. $$

Take any positive number $x$ and call its decimal logarithm $y$. Then $x = 10^y$. Take $\ln$ of both sides, and use the rule for a power, @eq:lgs-power:
$$ \ln x = \ln 10^y = y \ln 10. $$

Put $\log_{10} x$ back in the place of $y$:
$$ \ln x = \qty{2.302585}{}\,\log_{10} x. $$ {#eq:lgs-change}

*Test it.* $\ln 100$ must be $2 \times 2.3026 = 4.605$. And $\mathrm{e}^{4.605}$ is 100, as a calculator says.
:::

::: figure fig:lgs-two-bases {fig=f1-02-two-bases width=1}
One ruler with two rows of marks. Above are the places of the decimal logarithm, and below are those of the natural one. One step above is as long as 2.303 steps below.
:::

Now the two riddles of @sec:the-logarithm-of-a-quantity open. The first was the 230. A step of 0.01 in pH is a factor of $10^{0.01}$, and with the base $\mathrm{e}$ this is $\mathrm{e}^{0.02303}$. For a small exponent, @eq:lgs-small-x makes it $1 + 0.0230$. So a step of 0.01 is 2.3 %, and a step of 0.02 is 4.6 %. The factor 230 is $\ln 10$, in per cent.

The second was the 5.708 kJ/mol. In P2 the law is written with the natural logarithm:

$$ \Delta_\mathrm{r}G^\circ = -RT \ln K. $$

Here $R$ is the gas constant and $T$ is the temperature. At 25 °C, or 298.15 K, one step of $\ln K$ costs
$$ RT = \const[5]{R} \times \qty{298.15}{K} = \qty{2.479}{kJ/mol}. $$
One step of $\log_{10} K$ is 2.3026 times as long, and $2.479 \times 2.3026 = 5.708$. The same law, on the other edge of the ruler.

## Half-lives {#sec:lgs-half-life}

You can see a decay without any formula. In @fig:lgs-half-lives there are 32 dots. After one half-life there are 16, after two 8, then 4, 2 and 1. Each time, half of what is *there* goes away.

::: figure fig:lgs-half-lives {fig=f1-02-half-lives width=1}
Thirty-two atoms and five half-lives. The picture is tidier than nature. With so few real atoms the count would be uneven, and only with a huge crowd of them is the half an exact half.
:::

After $n$ half-lives the share that is left is $\left(\frac12\right)^n$. This is the way to think, and $\mathrm{e}^{-kt}$ is the way to calculate. The two must be the same curve.

::: derivation der:lgs-half-life (From the constant to the half-life) {lean="none: the statement for a decay is der:fas-half-life in volume P2"}
After one half-life $t_{1/2}$, half is left. Put that into @eq:lgs-decay:
$$ \frac12 = \mathrm{e}^{-k t_{1/2}}. $$

The time is in the exponent. Take $\ln$ of both sides to bring it down. On the left, $\ln\frac12 = -\ln 2$, because turning a number over changes the sign of its logarithm. On the right, the logarithm undoes the power:
$$ -\ln 2 = -k t_{1/2}. $$

So
$$ t_{1/2} = \frac{\ln 2}{k} = \frac{\qty{0.6931}{}}{k}. $$ {#eq:lgs-half-life}

The amount at the start, $N_0$, is not in the result. Much or little, one half is gone after the same time.
:::

With this you can check the table of the opening. For radon $k = 0.6931/(\qty{3.8232}{d}) = \qty{0.1813}{1/d}$. The two numbers in the table say the same thing.

::: example ex:lgs-radon (How long does radon last?)
A closed glass bulb holds radon-222. *What share is left after 10 days?* With $k = \qty{0.1813}{1/d}$ the exponent is $kt = 1.813$, and
$$ \frac{N}{N_0} = \mathrm{e}^{-\qty{1.813}{}} = \qty{0.163}{}. $$
So 16.3 % is left. Count half-lives to see if this can be true: 10 days are $10/3.8232 = 2.6$ half-lives. After two of them a quarter is left, and after three an eighth, which is 12.5 %. The answer lies between.

<!-- chb:allow U003 n is a count of half-lives, a pure number -->
*When is a thousandth left?* We need $\left(\frac12\right)^n = \frac{1}{1000}$. Take the decimal logarithm of both sides: $-0.3010\,n = -3$, so $n = 9.97$ half-lives. That is $9.97 \times \qty{3.8232}{d} = \qty{38.1}{d}$. This is worth keeping in mind for every decay: ten half-lives leave about a thousandth, since $2^{10} = 1024$.
:::

@fig:lgs-same-curve has one decay in three spellings. The substance has lost nine tenths after 10 hours. In tens it is $10^{-t/10\,\mathrm{h}}$. In half-lives it is $\left(\frac12\right)^{t/3.01\,\mathrm{h}}$, because $0.301 \times 10 = 3.01$. With the speed in sight it is $\mathrm{e}^{-0.2303\,t/\mathrm{h}}$. All three draw the same line.

::: figure fig:lgs-same-curve {fig=f1-02-same-curve width=1}
One curve and three ways to write it. Each base has its own mark on the curve: the time to a half, to one part in $\mathrm{e}$, and to a tenth.
:::

::: check chk:the-number-e
1. Without a calculator: $\ln \mathrm{e}^5$, $\ln 1$, $\ln \frac{1}{\mathrm{e}}$.
2. The decimal logarithm of a number is 4. What is its natural logarithm?
3. A dissolved substance breaks down with $k = \qty{0.0231}{1/min}$. What is its half-life? What share is left after an hour?
4. Cells in a broth grow at a speed of 40 % per hour, without a break. By how many per cent have they grown after one hour?
5. Somebody says: "The half-life is 4 days, so after 8 days everything is gone." What is left after 8 days, and what did the person do in place of halving?
:::

You now have a formula for the decay. But a formula is a claim. A laboratory gives you eight points on a sheet of paper, and they fall, first fast and then more slowly. Many curves do that. How can you see whether it is *this* one?
