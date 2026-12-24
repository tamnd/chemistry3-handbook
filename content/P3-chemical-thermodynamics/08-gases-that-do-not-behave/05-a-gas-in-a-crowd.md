---
title: A Gas in a Crowd
---

An ammonia molecule at 100 bar has company. In pure ammonia each neighbour is another ammonia, and the two hold each other well. In the reactor five of six neighbours are hydrogen or nitrogen, and these hardly pull at all. So the crowd matters, and not only the gas itself.

## Who meets whom? {#sec:fug-pairs}

@fig:fug-three-pairs counts the kinds of pairs in a mixture of two gases. There are three kinds and not two: 1 with 1, 2 with 2, and 1 with 2.

::: figure fig:fug-three-pairs {fig=p3-08-three-pairs width=1}
A mixture of two gases and the pairs in it. Pick two molecules at random. The chance for each kind of pair follows from the shares $x_1$ and $x_2$.
:::

$B$ is a matter of pairs, so the $B$ of a mixture is an average over the pairs that can meet. The first partner is of kind $i$ with the chance $x_i$, and the second one of kind $j$ with the chance $x_j$:
$$ B = \sum_i\sum_j x_i\,x_j\,B_{ij}. $$ {#eq:fug-b-mix}
(In P2 the index of a substance in a sum was J, and in Chapter 7 it was B. Here B is taken, so we write $i$ and $j$.) $B_{11}$ belongs to pure gas 1. $B_{12}$ is new, and no measurement of the pure gases gives it.

What does one gas in the crowd feel? We need its own fugacity, $f_i = \phi_i\,x_i\,p$. For $\phi_i = 1$ this is the partial pressure that you know.

::: derivation der:fug-phi-in-mixture (One gas in a mixture, at low pressure) {lean="none: a derivative of a double sum and the integral of the last section; the model is physics"}
Take $n_1$ mol of gas 1, $n_2$ of gas 2, and so on, $n$ in all. At low pressure the volume is the ideal one plus $nB$:
$$ V = \frac{nRT}{p} + nB = \frac{nRT}{p} + \frac{1}{n}\sum_i\sum_j n_i\,n_j\,B_{ij}. $$
*The room for one more mole.* The partial molar volume of gas $i$ is the slope of $V$ when only $n_i$ grows. In the double sum $n_i$ stands two times, once as first and once as second partner. With $B_{ij} = B_{ji}$ this gives $2\sum_j n_jB_{ij}$. The factor $1/n$ gives $-1/n^2$ times the double sum. So
$$ V_i = \frac{RT}{p} + 2\sum_j x_j\,B_{ij} - B. $$
*From room to $\mu$.* As for a pure substance, $\mathrm{d}\mu_i = V_i\,\mathrm{d}p$ at constant temperature and constant shares. (It is the rule of the mixed second derivatives of $G$, as for a Maxwell relation.) For the ideal gas in a mixture $V_i = RT/p$. Subtract and add up from zero, as in @der:fug-phi-from-z:
$$ \ln\phi_i = \frac{p}{RT}\left(2\sum_j x_j\,B_{ij} - B\right). $$ {#eq:fug-phi-mix}

*Two checks.* If all molecules are of one kind, the bracket is $2B - B = B$, and we are back at @eq:fug-phi-b. And a single molecule of gas 1 in much gas 2 has $x_2 = 1$: the bracket is $2B_{12} - B_{22}$. It meets only gas 2, so $B_{11}$ does not count.
:::

## Mix the constants {#sec:fug-mix-constants}

For higher pressures you use an equation of state again. A mixture gets its own $a$ and $b$. The room of the molecules adds up. The pull goes by pairs, and for two unlike molecules the usual guess is the geometric mean:
$$ b = \sum_i x_i\,b_i, \qquad a = \sum_i\sum_j x_i\,x_j\,a_{ij}, \qquad a_{ij} = \sqrt{a_i a_j}\,(1 - k_{ij}). $$ {#eq:fug-mix-ab}
The small number $k_{ij}$ is fitted to measurements for each pair [@huber2022]. Without measurements you take zero, and we do so here. @fig:fug-mix-table has the sum for the gas of the reactor.

::: figure fig:fug-mix-table {fig=p3-08-mix-a-and-b width=1}
The constants of Peng and Robinson at 723 K, for the pure gases and for a mixture of 16.9 percent ammonia with one part of nitrogen to three parts of hydrogen. All $k_{ij}$ are zero.
:::

Ammonia is one sixth of the molecules and has ten times the pull of the others. With the mixed constants @eq:fug-peng-robinson gives $pV_\mathrm{m}/(RT)$ of the mixture. For each single gas the way of @der:fug-phi-from-v works again, with the slope against $n_i$ in place of the whole. We give only the result, with $z = pV_\mathrm{m}/(RT)$ of the mixture:
$$ \ln\phi_i = \frac{b_i}{b}(z-1) - \ln\frac{p(V_\mathrm{m}-b)}{RT} - \frac{a}{2\sqrt2\,bRT}\left(\frac{2\sum_j x_ja_{ij}}{a} - \frac{b_i}{b}\right)\ln\frac{V_\mathrm{m}+(1+\sqrt2)b}{V_\mathrm{m}+(1-\sqrt2)b}. $$ {#eq:fug-phi-pr-mix}
For one pure gas $b_i = b$ and the sum is $a$, so the bracket is 1, and you have @eq:fug-phi-pr back.

::: example ex:fug-mixture (Ammonia among nitrogen and hydrogen)
At 450 °C and 100 bar the gas has 16.9 % ammonia, 20.8 % nitrogen and 62.3 % hydrogen. How large is $\phi$ of ammonia?

*First by hand,* with @eq:fug-phi-mix. $B_{ij} = \tfrac12(b_i + b_j) - \sqrt{a_ia_j}/(RT)$ with $RT = 60.13$ L bar/mol and the constants of @fig:fug-mix-table before they were rounded, in cm³/mol:

| Pair | $\ce{NH3}$, $\ce{NH3}$ | $\ce{NH3}$, $\ce{N2}$ | $\ce{NH3}$, $\ce{H2}$ | $\ce{N2}$, $\ce{N2}$ | $\ce{N2}$, $\ce{H2}$ | $\ce{H2}$, $\ce{H2}$ |
| --- | --- | --- | --- | --- | --- | --- |
| $B_{ij}$ | −19.50 | 10.66 | 7.28 | 20.13 | 16.49 | 12.85 |

The mixture has $B = 11.86$. For ammonia $2\sum_j x_jB_{ij} = 2 \times (-3.30 + 2.22 + 4.54) = 6.92$. The bracket is $6.92 - 11.86 = -4.94$ cm³/mol, so
$$ \ln\phi = \frac{100 \times (\qty{-4.94}{})}{60{,}130} = -\qty{0.0082}{}, \qquad \phi = \qty{0.992}{}. $$

*Then with the whole equation,* by a program: 0.994. For nitrogen it gives 1.036 and for hydrogen 1.023.

*Compare.* Pure ammonia at the same pressure has 0.971. In the crowd it is nearly ideal, because it meets few of its own kind. Its fugacity is $0.994 \times 0.169 \times 100 = 16.8$ bar.
:::

@fig:fug-phi-mixture carries this on to higher pressure. Pure ammonia sinks to 0.91. In the crowd it stays near 1 and then rises with the others.

::: figure fig:fug-phi-mixture {fig=p3-08-phi-in-the-mixture width=1}
$\phi$ of ammonia at 723 K, pure and in the mixture of @ex:fug-mixture. Computed with the equation of Peng and Robinson and all $k_{ij} = 0$.
:::

## Is it true? {#sec:fug-test}

You should not trust a guess with $k_{ij} = 0$ for nothing. In 1940 three chemists in Moscow locked such a gas into a steel vessel and read the pressure at four temperatures [@kazarnovskiy1940]. Their gas had 17.4 % ammonia, close to ours. @fig:fug-test compares.

::: figure fig:fug-test {fig=p3-08-test-the-mixture width=1}
$pV_\mathrm{m}/(RT)$ of a mixture with 17.4 % ammonia, 20.7 % nitrogen and 62.0 % hydrogen at 300 °C. The points are measured [@kazarnovskiy1940], and the curve is computed with all $k_{ij} = 0$.
:::

At 100 bar the equation is 0.6 percent too low, at 280 bar 1.5 percent, and above 1100 bar 5.5 percent. The authors give their own error as up to one percent. So up to 300 bar the simple guess is good enough for a first design, and above that it is not. One thing you should know: the authors did not weigh the gas. They took its amount from their first reading and another equation of state. An error there would move all points together.

@fig:fug-steps has the way that you go for any gas in any mixture.

::: figure fig:fug-steps {fig=p3-08-steps-of-a-calculation width=1}
From the temperature, the pressure and the shares to $\phi$. The left way is enough at low pressure, the right way for more.
:::

::: check chk:fug-crowd
1. @fig:fug-check-crowd has two boxes with the same number of molecules. In which one is $\phi$ of the dark gas nearer to 1, if only dark pairs pull each other?
2. How many different kinds of pairs are in a mixture of four gases?
3. Somebody uses $\phi = 0.971$ of pure ammonia for the mixture at 100 bar. By how many percent is the fugacity wrong?
4. A trace of gas 1 is in much gas 2, and the two do not feel each other at all, not even by their size: $B_{12} = 0$. Gas 2 has a positive $B_{22}$. Is $\phi_1$ equal to 1? Look at @eq:fug-phi-mix.
:::

::: figure fig:fug-check-crowd {fig=p3-08-check-in-a-crowd width=0.9}
For @chk:fug-crowd. Two mixtures at the same temperature and the same density.
:::

With this you have what the last chapters of the book ask for: a pressure for each gas in a real mixture that you may put under a logarithm. Chapter 13 will take it to the furnace.
