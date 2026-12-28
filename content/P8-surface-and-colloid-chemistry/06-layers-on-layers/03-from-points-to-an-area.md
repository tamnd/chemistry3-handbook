---
title: From Points to an Area
---

The BET equation has two unknown numbers and a curve that bends. You could try pairs of numbers until the curve fits. *Is there a way to get them with a ruler and a pencil?*

## Make it straight {#sec:bet-make-it-straight}

In Chapter 5 we turned the law of Langmuir into a line (@der:sts-line). The same trick works here. Take @eq:bet-equation, turn it upside down, and move the $1-x$:

::: derivation der:bet-line (The BET line) {lean="none: two steps of algebra"}
*Upside down.* One over $n$ is
$$ \frac{1}{n} = \frac{(1-x)(1-x+Cx)}{n_\mathrm{m}\,C\,x}. $$

*Move the factor.* Multiply both sides by $x/(1-x)$:
$$ \frac{x}{n\,(1-x)} = \frac{1 + (C-1)\,x}{n_\mathrm{m}\,C} = \underbrace{\frac{1}{n_\mathrm{m}C}}_{\text{cut}} + \underbrace{\frac{C-1}{n_\mathrm{m}C}}_{\text{slope}}\,x. $$ {#eq:bet-line}

*Back to the two numbers.* Add the slope and the cut, and the $C$ falls out:
$$ n_\mathrm{m} = \frac{1}{\text{slope}+\text{cut}}, \qquad C = 1 + \frac{\text{slope}}{\text{cut}}. $$ {#eq:bet-two-numbers}
:::

All on the left side is measured. All on the right side is a line. So we compute $y = x/[n(1-x)]$ for each point, draw it against $x$, and take a ruler (@fig:bet-straight-form).

::: figure fig:bet-straight-form {fig=p8-06-straight-form width=1}
The silica in the straight form. Between 0.05 and 0.30 the points lie on a line. After that they go up faster.
:::

Look at the size of the cut. It is small, 0.022 beside a slope of 0.43. That is so for each solid with a large $C$. And it means that $C$ hangs on a small number near zero. *The number of seats comes out well, because it needs the sum. $C$ comes out badly, because it needs a quotient with a small number below.*

## One nitrogen, one tile {#sec:bet-one-tile}

We have seats and want square metres. So we ask how much floor one molecule of nitrogen covers. The usual value is $a = 0.162\ \mathrm{nm^2}$ [@betsi2026].

::: figure fig:bet-one-tile {fig=p8-06-size-of-one-nitrogen width=1}
Molecules of nitrogen side by side, as close as balls can lie. Each one has a tile of 0.162 nm², and with it a width of 0.43 nm. Seen from above.
:::

Where does it come from? Nobody has put a molecule on a scale of area. One thinks of the layer as if it were a piece of the liquid, with the molecules packed as balls. Then the density of the liquid gives the tile. It is a good thought, and it stays a thought. On one solid nitrogen may lie flat, and on another one it may stand up. The number 0.162 is an *agreement*. Everybody uses the same, so the results can be compared, even if all of them were off by the same factor.

::: theorem thm:bet-area (From a layer to an area) {lean="none: a product of three numbers"}
One gram of a solid with the monolayer capacity $n_\mathrm{m}$ has the area
$$ A_\mathrm{s} = n_\mathrm{m}\,N_\mathrm{A}\,a. $$ {#eq:bet-area}
For nitrogen with $a = 0.162\ \mathrm{nm^2}$ this is 97.6 m² for each millimole.
:::

The number 97.6 is worth keeping. A millimole of nitrogen, lying one deep, covers about 100 square metres.

::: figure fig:bet-molecules-to-metres {fig=p8-06-molecules-to-metres width=1}
Three steps from millimoles to square metres. Watch the powers of ten: $1\ \mathrm{nm^2} = 10^{-18}\ \mathrm{m^2}$.
:::

## The silica with a pencil {#sec:bet-silica-sum}

::: example ex:bet-silica (The area of one gram of silica)
*Question.* The points between $x = 0.05$ and 0.30 are in the table. What area has the silica?

| $x$ | $n$, mmol/g | $x/[n(1-x)]$, g/mmol |
| ---: | ---: | ---: |
| 0.0686 | 1.466 | 0.0502 |
| 0.0892 | 1.631 | 0.0600 |
| 0.1103 | 1.784 | 0.0695 |
| 0.1314 | 1.927 | 0.0785 |
| 0.1534 | 2.063 | 0.0878 |
| 0.1755 | 2.197 | 0.0969 |
| 0.1982 | 2.325 | 0.1064 |
| 0.2388 | 2.539 | 0.1236 |
| 0.2871 | 2.778 | 0.1450 |

*Guess.* The knee was somewhere between 1.6 and 2.3 mmol/g. So we expect 160 to 230 m².

*The line.* A program gives the slope 0.4288 and the cut 0.0217 g/mmol, with $R^2 = 0.9998$. With a ruler, take the first and the last point: $(0.1450 - 0.0502)/(0.2871 - 0.0686) = 0.434$, and the cut is $0.0502 - 0.434 \times 0.0686 = 0.0204$.

*The two numbers.* $n_\mathrm{m} = 1/(0.4288 + 0.0217) = 2.22$ mmol/g, and $C = 1 + 0.4288/0.0217 = 20.8$. The ruler gives 2.20 and 22.

*The area.* $2.22 \times 97.6 = 217\ \mathrm{m^2/g}$.

*Check.* At the knee $x_\mathrm{m} = 1/(1+\sqrt{20.8}) = 0.18$, and the table has 2.2 mmol/g there. The two agree.

*What it means.* One gram has the floor of a large house. Two points and a ruler missed the area by 1 percent, and they missed $C$ by 7 percent.
:::

::: figure fig:bet-four-lines {fig=p8-06-sum-in-four-lines width=1}
The whole sum in four lines. Each arrow has the operation beside it.
:::

How can a gram have so much floor? It must be fine. A ball has little area for its mass, unless it is small.

::: example ex:bet-ball (How small must the balls be?)
*Question.* Balls of silica have the density $\rho = 2.2\ \mathrm{g/cm^3}$ and no holes. How wide are they if a gram has 217 m²?

*Work.* A ball of the width $d$ has the area $\pi d^2$ and the mass $\rho\,\pi d^3/6$. So
$$ A_\mathrm{s} = \frac{6}{\rho\,d}, \qquad d = \frac{6}{\rho A_\mathrm{s}} = \frac{6}{\qty{2.2}{}\times10^{6}\ \mathrm{g/m^3}\times 217\ \mathrm{m^2/g}} = \qty{1.3}{}\times10^{-8}\ \mathrm{m}. $$

*What it means.* 13 nm. Balls of this size could give the area. Or the grains are much larger and full of holes. The area cannot say which. The end of the curve in @fig:bet-silica-points knows more, and Chapter 7 reads it.
:::

Now you see the price of the edge in this chapter. For each square metre some bonds were left open. In this powder a gram pays for the edge of a whole house, and nitrogen makes the smallest of payments back.

::: check chk:bet-area
1. A solid has the slope 0.19 and the cut 0.010 g/mmol. Compute $n_\mathrm{m}$, $C$ and the area.
2. In @fig:bet-check-units somebody got an area of $2\times10^{20}$. Which factor is missing?
3. Suppose that the tile were 0.15 nm² and not 0.162. How would the area change, and how would the order of ten powders change?
4. You break each ball of a powder into eight equal smaller balls. What happens to the area of a gram?
:::

::: figure fig:bet-check-units {fig=p8-06-check-units width=1}
For question 2. One factor has got lost on the way.
:::
