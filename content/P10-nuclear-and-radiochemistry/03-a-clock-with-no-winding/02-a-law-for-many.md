---
title: A Law for Many
---

One atom has no plan. Now put many of them together, and a plan appears that nobody made. How does it come out of a single chance?

## A heap of dice {#sec:clk-heap-of-dice}

Throw a hundred dice and take away each 1. On average a sixth goes, and 83 are left. Throw these again. A sixth of 83 is 14, so 69 are left. Each throw takes a sixth of *what is there*, and never a sixth of the first hundred. The share that stays is 5/6 each time, and after $n$ throws it is $(5/6)^n$.

::: example ex:clk-dice (Half of the dice)
After how many throws are half of the dice gone? We need the $n$ with
<!-- chb:allow U003 n is a number of throws here -->
$$ \left(\tfrac{5}{6}\right)^n = \tfrac{1}{2}, \qquad n = \frac{\ln \qty{0.5}{}}{\ln (5/6)} = \frac{-\qty{0.6931}{}}{-\qty{0.1823}{}} = \qty{3.80}{}. $$
After four throws 48 of a hundred are left, a little less than half. After ten it is 16.

*Check.* Go step by step: 100, 83, 69, 58, 48. The answer to the prediction is 4. Whoever said 3 has perhaps taken a sixth of the first hundred each time. That way half is gone after three throws, and after six throws the table is empty. In truth 33 dice are still there after six.
:::

No one die knew about the 48. In a single game it may be 43 or 54. @fig:clk-thousand-dice shows ten games with a thousand dice each, and the smooth line that goes through the middle of them.

::: figure fig:clk-thousand-dice {fig=p10-03-thousand-dice width=1 interactive=thousand-dice}
Ten games, and the line of the mean, $1000\times(5/6)^n$. The games are simulated with fixed seeds. The lines run so close together that one has to look twice. On the website you can change the number of dice from 10 to 10,000.
:::

Move the number of dice down to ten, and the ten lines fall apart. There is no clock any more. Move it up, and they become one line. So the clock is not in the die. It is in the *number* of dice.

## A chance for each second {#sec:clk-chance-per-second}

Dice are thrown, and between two throws nothing can happen. An atom has no throws. It can go at any moment. So we do not ask for the chance in a throw, but for the chance in a short time, and we divide by that time.

::: definition def:clk-decay-constant (Decay constant) {lean="none: a definition, with nothing to prove"}
The **decay constant** $\lambda$ of a nuclide is the chance of one atom to decay in a short time, divided by this time:
$$ \lambda = \frac{\text{chance to decay in the time } \Delta t}{\Delta t}. $$ {#eq:clk-decay-constant}
Its unit is 1/s. It has the same value for each atom of the nuclide and at each age.
:::

The time must be short against the life of the atom. A constant of 0.1 per minute means a chance of nearly 10 percent for one minute, and it does not mean 100 percent for ten minutes, because an atom that is gone cannot go once more. For radon-222 the constant is $2.10\times 10^{-6}$ s⁻¹, two chances in a million for each second.

The sign $\lambda$ was a wavelength in other volumes. In this one no wavelength appears, and $\lambda$ is always the decay constant. And for the half-life S13 wrote $T_{1/2}$. Here it is $t_{1/2}$, as in P2 for a reaction.

## From one chance to a curve {#sec:clk-one-chance-to-curve}

::: derivation der:clk-exponential (The law from one chance) {lean="none: the argument is a limit of a product, and F1 shows the limit"}
1. *One short step.* In the time $\Delta t$ an atom goes with the chance $\lambda\,\Delta t$, so it stays with the chance $1 - \lambda\,\Delta t$.
2. *Many steps.* Cut a time $t$ into $m$ equal steps. The atom has no memory, so the chances of the steps multiply. It is still there after all of them with the chance
$$ \left(1 - \frac{\lambda t}{m}\right)^{m}. $$ {#eq:clk-many-steps}
3. *Shorter and shorter steps.* Let $m$ grow. The bracket goes to 1 and the power goes to infinity, and together they settle at $\mathrm{e}^{-\lambda t}$ (F1 has this limit in @der:lgs-e). For $\lambda t = 1$ the numbers are 0.349 with 10 steps, 0.366 with 100 and 0.3677 with 1000. The end is $\mathrm{e}^{-1} = 0.3679$.
4. *Many atoms.* If one atom is still there with this chance, then of $N_0$ atoms the part $\mathrm{e}^{-\lambda t}$ is there, in the mean of many samples.

*What went in:* the chance is the same at each age, and no atom changes the chance of another one. Nothing else.
:::

::: law law:clk-exponential (The law of decay) {evidence=lab:dec-1900 lean="none: it follows from the derivation above, and the measured series is the evidence"}
Of $N_0$ atoms of one nuclide there are, in the mean, after the time $t$
$$ N = N_0\,\mathrm{e}^{-\lambda t}. $$ {#eq:clk-exponential}
:::

This is the curve of a reaction of order one, as in @eq:fas-first-order, and the reason is the same: what goes in each second is a fixed part of what is there. In a flask the constant depends on the temperature. Here it does not, and Section 7 has more on this.

The evidence is old. In 1900 Rutherford followed a gas from thorium for six minutes and found that its effect fell to a half in about one minute, again and again [@rutherford1900]. You can work with his readings in @lab:dec-1900.

## Half, and half again {#sec:clk-half-again}

When is half of the atoms left? Put $N = N_0/2$ into the law and take the logarithm:

$$ t_{1/2} = \frac{\ln 2}{\lambda} = \frac{\qty{0.693}{}}{\lambda}. $$ {#eq:clk-half-life}

The number at the start has dropped out. So it does not matter when you begin to look, as @fig:clk-half-again shows.

::: figure fig:clk-half-again {fig=p10-03-half-and-half-again width=1}
A curve of decay, cut into steps of one half-life. In each step it falls to half of the height at which the step began. After two steps a quarter is left, and not nothing.
:::

With $n$ half-lives the share is $(1/2)^n$. This is the same law with another base, and for quick answers it is the better form. Ten half-lives leave $1/1024$, about one in a thousand. Twenty leave one in a million.

::: example ex:clk-radon-constant (Radon in a closed bottle)
Radon-222 has the half-life 3.822 days [@iaealivechart2026]. How large is its decay constant, and how much is left after ten days?
$$ \lambda = \frac{\qty{0.6931}{}}{\qty{3.822}{d}} = \qty{0.1813}{1/d}, \qquad \frac{N}{N_0} = \mathrm{e}^{-\qty{0.1813}{}\times 10} = \qty{0.163}{}. $$
A day has 86,400 s, so $\lambda$ is also $2.10\times 10^{-6}$ s⁻¹. After ten days 16 percent is left.

*Check.* Ten days are a bit more than two and a half half-lives. Two leave 25 percent, three leave 12.5. The 16 lies between them.
:::

## How long does one atom live? {#sec:clk-mean-life}

Nobody knows it for one atom. For the mean of many there is an answer, and F1 has found it as the area under the curve (@def:are-mean-life):

$$ \tau = \frac{1}{\lambda} = \frac{t_{1/2}}{\ln 2} = \qty{1.443}{}\,t_{1/2}. $$ {#eq:clk-mean-life}

For radon it is 5.51 days, longer than the half-life. Why longer? Half of the atoms go early, and none of these can live for less than zero days. The other half has no upper end. A few live for weeks, and they pull the mean up. @fig:clk-mean-and-half has both marks on one curve. After the mean life 37 percent of the atoms are left, the number $\mathrm{e}^{-1}$ again.

::: figure fig:clk-mean-and-half {fig=p10-03-mean-life-and-half-life width=1}
Two marks on the curve of radon-222. After 3.82 days half is left, after 5.51 days 37 percent. The rectangle up to the mean life has the same area as the whole region under the curve.
:::

Both numbers are used, and they are easily mixed up. The half-life is good for people. The mean life is good for formulas: *the number of atoms divided by the mean life is the number of decays per second.* In this volume "life" without another word never stands for a number. We write which of the two we mean.

## Make it straight {#sec:clk-log-axis}

An eye cannot say whether a curve is exponential. It can say whether a line is straight. Take the logarithm of the law:

$$ \ln N = \ln N_0 - \lambda t. $$ {#eq:clk-log-line}

On an axis with equal steps for equal *factors* each decay is a straight line, and the half-life is the way to the right for one halving (@fig:clk-log). You can read it with a ruler, anywhere on the line.

::: figure fig:clk-log {fig=p10-03-straight-on-a-log width=1}
One decay on two axes. Left, equal steps of the axis are equal numbers of atoms. Right, equal steps are equal factors, and the curve becomes a line.
:::

A line that bends on such an axis is a message. Either there is more than one nuclide in the sample, or something is still being made, or the counter has a background. Section 5 and @lab:clk-does-the-pile-cool use this.

::: figure fig:clk-which-half {fig=p10-03-check-which-half-life width=1}
Three nuclides on an axis with equal factors, for @chk:clk-which-half. The numbers are invented.
:::

::: check chk:clk-which-half
1. Read the half-lives of A, B and C from @fig:clk-which-half.
2. After 24 hours, which of the three has the most atoms left?
3. Which one has the largest decay constant? Give it in 1/h.
4. Line C falls to 100 at some time. How many half-lives have passed by then?
:::
