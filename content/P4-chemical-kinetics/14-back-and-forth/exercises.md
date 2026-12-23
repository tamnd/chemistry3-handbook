---
title: Problems
---

One star is a first step. Two stars need two ideas, or a table in a sheet. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. Numbers without a source are made up. Everything here takes place on paper.

## First steps

::: exercise exr:osc-s-or-not {level=1 kind=data views=true}
Two reactions make a product. The table has the part of the way that is done.

| Time, min | 2 | 4 | 6 | 8 | 10 | 12 |
| --- | --- | --- | --- | --- | --- | --- |
| Reaction 1 | 0.062 | 0.181 | 0.423 | 0.708 | 0.890 | 0.964 |
| Reaction 2 | 0.259 | 0.451 | 0.593 | 0.699 | 0.777 | 0.835 |

Draw both curves by hand. Then find for each the plot that makes it a straight line, and name the law. In which of them does the product help itself?
:::

::: exercise exr:osc-period-of-a-record {level=1 kind=data}
In one minute of run 5 the crossings of a level stand at 601.1, 606.9, 613.0, 618.9, 624.8, 630.8, 636.7, 642.7, 648.6 and 655.0 s. What is the mean period? Which is the shortest round and which the longest? How many rounds would you expect in ten minutes at this pace?
:::

::: exercise exr:osc-which-is-dead {level=1 kind=context views=true}
Three mixtures swing, and somebody pushes each of them once. Mixture A comes back to its old height after two rounds. Mixture B goes flat and stays flat. Mixture C swings on, with waves twice as high as before, for as long as anybody looks. Draw the three records. Which one is dead? Which one has a limit cycle? Which one do you find only on paper?
:::

::: exercise exr:osc-how-many-rounds {level=1 kind=estimation}
Zhabotinsky writes that a round takes dozens of seconds and that a closed vessel can go through up to several thousand rounds [@zhabotinsky2007]. For how long could you watch such a vessel at most? Would you stay awake for it?
:::

## Two ideas at once

::: exercise exr:osc-rate-at-the-top {level=2 kind=derivation}
Show that the rate of $\ce{A + B -> 2B}$ is largest for $a = b$ without any calculus: write $a = \tfrac12c_0 + d$ and $b = \tfrac12c_0 - d$. What is the largest rate? Then somebody doubles both $a_0$ and $b_0$. What happens to the largest rate, and what to the time of the steepest moment?
:::

::: exercise exr:osc-round-by-hand {level=2 kind=computation}
Go round with a pencil from $x$ = 1.5 and $y$ = 1, with steps of half a unit and the rule of @eq:osc-by-hand. Keep two decimals. After how many steps are you back? What period do you find, and how far is it from the 6.38 of a computer?
:::

::: exercise exr:osc-small-period {level=2 kind=derivation}
Go back to @eq:osc-lotka with all its constants. Show that a small swing about the rest has the period $2\pi/\sqrt{k_1a\,k_3}$. Why is $k_2$ not in it? Compute the period for $k_1a$ = 0.20 per second and $k_3$ = 0.050 per second.
:::

::: exercise exr:osc-two-loops {level=2 kind=data views=true}
@fig:osc-problem-loops has two loops and two records of $x$. Which record belongs to which loop? Read both periods from the records. Then sketch the record of $y$ for loop Q, under the one of $x$ and with the same axis of time.
:::

::: figure fig:osc-problem-loops {fig=p4-14-problem-two-loops width=1}
For @exr:osc-two-loops. Two loops of the equations of Lotka on the left, and two records of $x$ against the time on the right.
:::

::: exercise exr:osc-sixth-run {level=2 kind=data}
A friend adds a drop of something new to a sixth cell of the mixture of @lab:osc-five-runs and finds a period of 5.0 s. "It makes the clock faster!" The five runs without it gave 5.51, 5.46, 5.73, 5.33 and 6.25 s. In what range would you expect a sixth run without the drop, with 95 percent confidence? What do you tell your friend, and what should the next experiment look like?
:::

::: exercise exr:osc-wave-against-spreading {level=2 kind=estimation}
A wave in a dish runs 5 mm in a minute. A dye without any reaction spreads by about $\sqrt{2Dt}$, with $D = 1\times10^{-9}$ m²/s for a small molecule in water. How far does the dye get in one minute and in ten? How long would it need for the 5 cm that the wave runs in ten minutes? What makes the difference?
:::

::: exercise exr:osc-fed-tank {level=2 kind=derivation}
A stirred tank holds the reaction $\ce{A + B -> 2B}$. Fresh liquid with $a_0$ of A and no B runs in, and the same volume runs out. In each second the share $\varphi$ of the content is replaced. After a while $a + b = a_0$. Find the amount of B that stays the same in time. For which $\varphi$ is there no B left at all? What does this remind you of in the kitchen or in a river?
:::

::: exercise exr:osc-how-far-from-rest {level=2 kind=computation}
In the closed vessel of the model X swings near 0.01, and its balance lies at $1.0\times10^{-6}$. By how much is the chemical potential of X higher than at balance, in units of $RT$ and in kJ/mol at 25 °C? Use $\mu = \mu^\circ + RT\ln c$. Compare with the difference of $\mu$ between the peak of a wave, 0.021, and its low, 0.010.
:::

::: exercise exr:osc-letter-of-an-editor {level=2 kind=context}
You are the editor of a journal in 1951. A paper says that the colour of a clear liquid goes and comes again for an hour. Write a letter of at most eight sentences. It must be fair, it must name your doubts, and it must say which three observations would change your mind.
:::

## A long evening

::: exercise exr:osc-mean-over-a-loop {level=3 kind=derivation}
Show that the mean of $x$ over one round of @eq:osc-lotka-short is exactly 1, for each loop, and the mean of $y$ too. Then go back to the constants. Somebody feeds the meadow, so that $a$ is ten percent larger. How does the mean amount of X change, and how that of Y? Are you surprised?
:::

::: exercise exr:osc-one-cannot-swing {level=3 kind=derivation}
Only one hidden substance X has a changing concentration, and all others are held constant. Its rate of change depends on its own concentration, $\mathrm{d}x/\mathrm{d}t = F(x)$, with a smooth $F$. Show that $x$ can never swing, whatever $F$ is. Where does your proof fail for two hidden substances? And where does it fail when the brake comes with a delay?
:::

::: exercise exr:osc-edges-of-f {level=3 kind=derivation}
Find the two edges of the swing in the model of @eq:osc-oregonator for a tiny $q$. The place of rest loses its hold when a small push in $x$ grows faster than $z$ can follow: when
$$ \frac1\varepsilon\,\frac{\partial}{\partial x}\left[x(1-x) - fz\,\frac{x-q}{x+q}\right] > 1 \quad\text{at the rest.} $$
Show that this gives $f > \tfrac12(1+\varepsilon)$ at the lower edge and $1 - (f^2-1)/(2f) > \varepsilon$ at the upper one. Compute both for $\varepsilon = 0.04$ and compare with @ex:osc-oregonator. What stays when $\varepsilon$ goes to zero?
:::

::: exercise exr:osc-what-next {level=3 kind=context}
A record swings with a period of 5.5 s for ten minutes. Then the rounds get longer and the peaks get lower. Three friends have three ideas. The fuel runs out. The cell cools down. The electrode gets dirty. For each idea, say what you would see if it were true and the others were not. What would you measure next, if you may choose only one thing? Say which ideas your measurement can rule out and which it cannot.
:::
