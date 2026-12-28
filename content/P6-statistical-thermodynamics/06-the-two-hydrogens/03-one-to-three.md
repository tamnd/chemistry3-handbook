---
title: One to three
---

Two kinds of molecules are in the gas. How many of each? And what heat do they take together? Both questions need only the two sums $q_\mathrm{even}$ and $q_\mathrm{odd}$.

## The share of para {#sec:oph-share}

Suppose first that the gas had all the time in the world. Then the molecules find their way to all states, on both ladders, and the shares are those of Boltzmann.

::: law law:oph-equilibrium-share (The share after a long rest) {lean="none: a share is a part of the sum divided by the whole sum"}
Hydrogen that has rested long enough at the temperature $T$ has the para share
$$ p_\mathrm{para} = \frac{q_\mathrm{even}}{q_\mathrm{even} + 3\,q_\mathrm{odd}}. $$ {#eq:oph-share}
:::

::: example ex:oph-share (Seven temperatures)
Take 77.36 K, the temperature of boiling nitrogen. There $\theta_\mathrm{r}/T = 1.1033$. **Count it first.** Three terms are enough:

- $J = 0$ gives 1;
- $J = 1$ gives $3\,\mathrm{e}^{-2.2066} = 0.3302$, and three times this is 0.9907;
- $J = 2$ gives $5\,\mathrm{e}^{-6.620} = 0.0067$.

So $p_\mathrm{para} = 1.0067/(1.0067 + 0.9907) = 50.4$ %. A program did the same for the other temperatures. The last line is from the table of 1948 [@woolley1948].

| $T$ in K | 20.39 | 50 | 77.36 | 100 | 150 | 200 | 298.15 |
| ---------------- | -----: | -----: | -----: | -----: | -----: | -----: | -----: |
| $q_\mathrm{even}$ | 1.0000 | 1.0002 | 1.0067 | 1.0299 | 1.1646 | 1.3881 | 1.9269 |
| $3\,q_\mathrm{odd}$ | 0.0021 | 0.2962 | 0.9907 | 1.6334 | 2.9069 | 3.9588 | 5.7596 |
| para in % | 99.79 | 77.15 | 50.40 | 38.67 | 28.60 | 25.96 | 25.07 |
| table of 1948 | 99.789 | 77.054 | none | 38.620 | 28.603 | 25.974 | 25.075 |

Table: The share of para hydrogen after a long rest.

*Look back.* The two lines agree to a tenth of a percent. Both were computed from the spectrum, so this tests our arithmetic and not nature. The authors also let the molecule stretch, and we did not.
:::

::: figure fig:oph-share {fig=p6-06-share-against-temperature width=1}
The share of para hydrogen after a long rest, with the seven temperatures of @ex:oph-share. Below 20 K nearly all is para. In the warm the share stops at one quarter.
:::

Why one quarter and not one half? In the warm the two sums are equal, for the steps no longer matter (@ex:stp-half-the-states). What is left are the weights, one to three. So warm hydrogen is one quarter para and three quarters ortho. This mixture is called *normal* hydrogen (@fig:oph-hundred).

::: figure fig:oph-hundred {fig=p6-06-quarter-and-three-quarters width=1}
A hundred molecules of hydrogen. Left at 298 K, right at 20 K after a long rest. Filled marks are ortho, open marks are para.
:::

::: law law:oph-hot (The hot limit) {lean="none: a limit of two sums, checked with numbers in the text"}
In a warm gas the even and the odd levels each hold half of $T/\theta_\mathrm{r}$. So the whole sum is $4\times\tfrac12\,T/\theta_\mathrm{r}$. The 4 counts the states of the spins, and the tables leave it out. The one half is the symmetry number of @law:stp-symmetry.
:::

Here is the reason for the 2 that Chapter 5 had to take from a picture. Half a turn makes no new state, because the sign couples each turn to only a part of the spins.

## Three heats {#sec:oph-three-heats}

Now cool the gas. The molecules on each ladder follow at once, because each collision can move them up or down. But nobody crosses from one ladder to the other. A gas that came from a warm room is still one quarter para and three quarters ortho when it is cold. It is a mixture of two gases that do not react. For such a mixture you add the heats.

::: law law:oph-frozen-mixture (The mixture that stays) {evidence=lab:oph-four-curves lean="none: two gases that do not change into each other; the lab tests it against points"}
Normal hydrogen that has no time to change takes the heat
$$ C_\mathrm{rot} = \tfrac14\,C_\mathrm{para} + \tfrac34\,C_\mathrm{ortho}. $$ {#eq:oph-frozen}
:::

::: example ex:oph-by-hand (Para hydrogen at 100 K)
On the even ladder $J = 0$ has the term 1, and $J = 2$ has $5\,\mathrm{e}^{-5.121} = 0.02985$. The term of $J = 4$ is smaller than a millionth. So the share of $J = 2$ is $0.02985/1.02985 = 0.02899$, and its energy is $6\,\theta_\mathrm{r} = \qty{512.1}{K}$ times $k$.

With two levels the heat is the square of the step in units of $kT$, times the two shares (@der:prt-hump):
$$ \frac{C_\mathrm{para}}{R} = \left(\frac{\qty{512.1}{}}{100}\right)^{2}\times\qty{0.02899}{}\times\qty{0.97101}{} = \qty{0.738}{}. $$

On the odd ladder the first step is $(12 - 2)\,\theta_\mathrm{r} = 10\,\theta_\mathrm{r}$. The same arithmetic gives $C_\mathrm{ortho}/R = 0.033$. The mixture has $\tfrac14\times0.738 + \tfrac34\times0.033 = 0.210$.

*Look back.* Is it strange that so few molecules on $J = 2$ give so much heat? Only 2.9 % are up there. But each one carries more than five times $kT$, and a degree more brings many new ones up.
:::

::: figure fig:oph-two-heats {fig=p6-06-para-and-ortho-heat width=1}
The heat of the turning for para hydrogen, for ortho hydrogen, and for the mixture of one to three that does not change.
:::

@fig:oph-two-heats has the whole curves. Para comes up first and goes over one $R$. Ortho comes much later. The mixture lies nearer to ortho, for there is three times as much of it. The hump of para is still in the sum, but the slow ortho hides it.

And the points? @fig:oph-measured puts them on the curve of the mixture.

::: figure fig:oph-measured {fig=p6-06-measured-points-of-1948 width=1}
The measured heats of @fig:oph-points once more. The line is the mixture of one to three that does not change. No number in it was fitted to the points.
:::

The misfit is gone. The points lie 0.04 $R$ from the line in the mean, and this is what reading from an old drawing allows. The paper of 1948 looked at the same points with more care. It speaks of a good agreement at room temperature and below, ever since Dennison gave the right curve in 1927 [@woolley1948].

## The curve that nobody measured {#sec:oph-follow}

It is worth a look at the wrong road, because good people took it. Put the weights 1 and 3 into *one* sum, as in @eq:oph-full-sum. Take the logarithm and the slope, as always. What you get is the heat of a gas that *follows*: at each temperature it has the share that a long rest would give.

::: figure fig:oph-fast-or-slow {fig=p6-06-fast-or-slow width=1}
The mixture that stays and the mixture that follows. The second one has a hump of 2.07 $R$ at 49 K. Points measured as in @fig:oph-points.
:::

::: example ex:oph-three-curves (Four kinds of hydrogen)
The heat of the turning in units of $R$, from the full sums:

| $T$ in K | 50 | 77.36 | 100 | 150 | 200 | 298.15 |
| ------------------- | ----: | ----: | ----: | ----: | ----: | ----: |
| all para | 0.019 | 0.288 | 0.738 | 1.425 | 1.394 | 1.091 |
| all ortho | 0.000 | 0.005 | 0.033 | 0.251 | 0.562 | 0.913 |
| stays at one to three | 0.005 | 0.076 | 0.210 | 0.545 | 0.770 | 0.957 |
| follows | 2.067 | 1.317 | 0.885 | 0.687 | 0.791 | 0.957 |

Table: One gas, four heats.

*Look back.* The same molecule, the same levels and the same weights. What makes the difference is time. In the cold the two last lines are far apart, and above 200 K they are nearly one. So only a cold measurement can tell them apart.
:::

Where does the hump come from? When a gas follows, each degree also moves some molecules from para to ortho, up the step of 171 K. Near 49 K this takes more heat than all the rest. In the measured gas this step does not happen.

::: figure fig:oph-averages {fig=p6-06-mix-heats-not-sums width=1}
Two ways to put two gases together, at 100 K. Upper row: first the heats, then the mean. Lower row: first one sum, then its heat. They are answers to two different questions.
:::

::: pitfall pit:oph-one-sum (One sum too many)
One partition function means: every molecule can reach every state. Before you write one, ask if it is true for your sample and for your time. When it is not, write one sum for each part that is closed.
:::

In 1927 Friedrich Hund had the two groups of levels, but he put both into one sum. To come near the points he had to change the weights and the molecule. His hydrogen had a moment of inertia of $1.54\times10^{-41}$ g cm² [@dennison1927]. Light gives $4.72\times10^{-41}$. His bond would be 43 pm long and not 75. In the same year David Dennison left the molecule as light shows it. He took the two groups as two gases, and the curve went through the points.

::: figure fig:oph-cool {fig=p6-06-cool-it-slowly width=1 interactive=cool-it-slowly}
How the levels are filled at 50 K. Left: the gas was cooled fast from a warm room and stays at one to three. Right: it had time to follow. In the moving figure you choose the temperature.
:::

Now you can check your prediction from the first page. After one minute the para molecules have all come down to $J = 0$. The ortho molecules have come down to $J = 1$, and there they sit. So *one quarter* of the molecules is on the lowest level. After a long rest it is 99.8 %.

::: check chk:oph-read-kind
@fig:oph-check-kind shows the heat of the turning for three samples of hydrogen. One is normal, one is nearly pure para, and one was half para when it was made. Which is which?
:::

::: figure fig:oph-check-kind {fig=p6-06-check-read-the-kind width=1}
The heat of the turning of three samples that do not change during the measurement.
:::
