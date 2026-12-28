---
title: The Daughter at the Start
---

## A glass that was not empty {#sec:wcl-glass}

You find an hourglass. Sand is running, and there is some sand in the lower half. How long has it been running? You can measure how fast the sand falls and how much lies below. But you were not there when somebody turned it over. Was the lower half empty then?

::: figure fig:wcl-hourglass {fig=e4-07-an-hourglass-with-sand-below width=1}
The same sand below, and two stories. On the left the lower half was empty at the start, and on the right it was not. The drawing at the end is the same.
:::

For lead in zircon and argon in a lava the lower half was empty, or nearly. For strontium it never is. Strontium stands under calcium in the periodic table, and there is calcium in most rocks. So each mineral takes in some strontium when it grows, and strontium-87 is always part of it. Nothing on that first day marks it as "not from decay". An atom of strontium-87 looks the same wherever it comes from.

*Then how can one ever know how much is from decay?*

## Divide by a quiet neighbour {#sec:wcl-quiet}

First we need a way to count. No laboratory counts all the strontium atoms of a stone. It measures ratios of masses in a beam of ions, and such a ratio is far more exact than a count.

Strontium has a neighbour in the house that helps: strontium-86. It does not decay, and no decay in a rock makes it. So its number stays the same as long as the mineral is closed. We measure both the mother and the daughter against it:

- $x$ is the number of rubidium-87 atoms divided by the number of strontium-86 atoms, today;
- $y$ is the number of strontium-87 atoms divided by the number of strontium-86 atoms, today;
- $y_0$ is the same ratio on the first day.

::: derivation der:wcl-line (The daughter that was there and the daughter that came) {lean="none: algebra with a model of decay"}
Let a closed mineral hold $N$ mothers today. It had $N_0 = N\,e^{\lambda t}$ of them at the start. So
$$ N_0 - N = N\,(e^{\lambda t} - 1) $$
mothers have become daughters. With $D_0$ daughters at the start there are today
$$ D = D_0 + N\,(e^{\lambda t} - 1). $$
Divide each term by the number of strontium-86 atoms, which has not changed:
$$ \left(\frac{{}^{87}\mathrm{Sr}}{{}^{86}\mathrm{Sr}}\right) = \left(\frac{{}^{87}\mathrm{Sr}}{{}^{86}\mathrm{Sr}}\right)_0 + \frac{{}^{87}\mathrm{Rb}}{{}^{86}\mathrm{Sr}}\,(e^{\lambda t}-1), $$
or in short
$$ y = y_0 + x\,(e^{\lambda t} - 1). $$ {#eq:wcl-line}
:::

If $D_0$ is zero, this is the equation that you know from Volume P10 (@eq:old-daughter-to-mother). What is new is the first term. It holds what the mineral was born with.

## What a guess costs {#sec:wcl-guess}

Now take one mineral. You measure $x$ and $y$. The equation has two unknowns, $y_0$ and $t$. One equation is not enough for two unknowns. So you can only guess $y_0$ and compute $t$.

::: example ex:wcl-one-point (One stone, two guesses)
A piece of the meteorite Peace River has $x = 0.709$ and $y = 0.7467$ [@murthy1964]. How old is it?

*The equation for the age.* From @eq:wcl-line,
$$ t = \frac{1}{\lambda}\,\ln\!\left(1 + \frac{y - y_0}{x}\right). $$

*First guess,* $y_0 = 0.6997$. Then $(0.7467 - 0.6997)/0.709 = 0.0663$, and $t = \ln(1.0663)/(1.395 \times 10^{-11}) = 4.60 \times 10^{9}$ years.

*Second guess,* $y_0 = 0.7050$. Then $(0.7467 - 0.7050)/0.709 = 0.0588$, and $t = 4.10 \times 10^{9}$ years.

*Look back.* The two guesses differ by less than one percent. The two ages lie 500 million years apart. Nothing in this one stone says which guess is right.
:::

::: figure fig:wcl-one-number {fig=e4-07-one-number-two-ages width=1}
One measured point and two guesses for the start. Each guess gives a line of another slope, and so another age. Point from [@murthy1964].
:::

Why does a small doubt in $y_0$ do so much harm? Look at the figure. The guess sits at the left end of a short lever, and the point sits at the right end. The longer the lever, the less it matters. A doubt $u(y_0)$ in the guess becomes the doubt
$$ u(t) = \frac{u(y_0)}{\lambda\,x\,(1+s)} \qquad\text{with}\qquad s = \frac{y-y_0}{x} $$ {#eq:wcl-cost}
in the age. The $x$ stands below the line.

*So a mineral with much rubidium and little strontium forgives a bad guess.* A mica can have $x = 60$. For it the same step from 0.6997 to 0.7050 changes the age by 6 million years and not by 500. But heat opens a mica easily, as @sec:wcl-wander shows. And many stones have no mineral with such a long lever.

::: figure fig:wcl-check-which-guess {fig=e4-07-check-which-guess width=1}
For the check below. Four invented minerals, each with two guesses for the start.
:::

::: check chk:wcl-which-guess
1. For each mineral in @fig:wcl-check-which-guess say, without computing, which of the two starts gives the higher age.
2. For which of the four does the guess matter least? Why?
3. Somebody takes $y_0 = 0$, because "at the start there was no daughter". What age do you get for the stone of @ex:wcl-one-point? What do you compare it with?
:::
