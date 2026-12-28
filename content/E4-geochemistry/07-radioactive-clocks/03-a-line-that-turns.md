---
title: A Line That Turns
---

## Several minerals of one melt {#sec:wcl-several}

One mineral leaves one equation for two unknowns. What if you take a second mineral of the same stone? It brings its own $x$ and its own $y$. It has the same age. And if we are lucky, it had the same $y_0$. Then there are two equations for two unknowns, and nobody has to guess.

Is it luck? Think of the melt. It is one liquid, and its atoms move about. Strontium-86 and strontium-87 have the same electrons and the same radius, and to a crystal they are the same ion. So each crystal that grows out of this melt takes in strontium-86 and strontium-87 in the ratio of the melt. All minerals start with one $y_0$.

Rubidium is another element, with another charge and another size. The mica takes in much of it, in the seats of potassium. The feldspar with calcium takes in little rubidium and much strontium. So all minerals of the stone start with *the same* $y$ and with *different* $x$. In a drawing they lie side by side on a level line.

## The line turns {#sec:wcl-the-line-turns}

Now let time run. What does one decay do to a point?

One atom of rubidium-87 goes, and one atom of strontium-87 comes. The number of strontium-86 stays. So $x$ falls by one small step, and $y$ climbs by the same step.

::: figure fig:wcl-each-point {fig=e4-07-each-point-climbs width=1}
One decay, seen in the drawing. The mother is one less, so the point goes one step to the left. The daughter is one more, so it goes one step up. A point with ten times as much rubidium takes ten times as many steps in the same time.
:::

Each year the same share of all rubidium-87 decays. A point far to the right has much of it, takes many steps, and climbs high. A point near the upright axis hardly moves. And a mineral without any rubidium would stay where it was, at $y_0$, for ever.

::: figure fig:wcl-line-turns {fig=e4-07-the-line-turns width=1 interactive=the-line-turns}
Four invented minerals that start with one ratio, 0.705. In time each point goes up and a little to the left. They stay on one straight line, and the line turns about the place where it meets the axis. On screen a slider moves the time. A model.
:::

That is what @eq:wcl-line says. For all minerals of the stone $y_0$ and $t$ are the same, so
$$ y = y_0 + s\,x \qquad\text{with}\qquad s = e^{\lambda t} - 1 $$
is the equation of a straight line. *The slope grows with time. The start never moves.*

Take out your letter. B is right. A forgets that a clock with more mothers makes more daughters. C is right about one mineral and wrong about two. The old ratio is still there, at the place where the line meets the axis. It was never lost. One mineral could not tell it, and a line can.

::: definition def:wcl-isochron (Isochron) {lean="none: a definition, with nothing to prove"}
An **isochron** is the straight line on which the points $(x, y)$ of several samples lie that began at one time, with one ratio $y_0$, and stayed closed. The word is Greek for "same time".
:::

Turn the slope round, and you have the age:
$$ t = \frac{\ln(1 + s)}{\lambda}. $$ {#eq:wcl-age}

::: figure fig:wcl-slope-to-age {fig=e4-07-slope-to-age width=1}
From the slope to the age for rubidium and strontium. The curve is nearly straight, because so little rubidium-87 has decayed. The mark is the slope of the meteorites in @sec:wcl-fourteen. Computed from @eq:wcl-age.
:::

::: example ex:wcl-granite (A granite after 300 million years)
An invented granite starts with $y_0 = 0.7050$. What are the ratios in its minerals after 300 million years?

*The slope.* $\lambda t = 1.395 \times 10^{-11} \times 0.300 \times 10^{9} = 0.00418$, and $s = e^{\lambda t} - 1 = 0.00419$.

*The points*, with $y = 0.7050 + 0.00419\,x$ and with $x$ as it is today:

| $x$ | 0.1 | 0.5 | 2 | 5 | 10 | 60 |
|:--|--:|--:|--:|--:|--:|--:|
| $y$ | 0.7054 | 0.7071 | 0.7134 | 0.7260 | 0.7469 | 0.957 |

*Look back.* The mineral with $x = 0.1$ has moved in the fourth decimal place. It is a poor clock, but it shows the start almost without any computing. The mica with $x = 60$ has moved by a third of its ratio. So you need minerals from both ends: one to hold the start, and one to show the slope.
:::

## Fourteen samples from the sky {#sec:wcl-fourteen}

In the 1960s two scientists, Rama Murthy and William Compston, measured pieces of five stony meteorites. Some were whole pieces, and some were *chondrules*, the small round grains that gave the chondrites their name (@def:wtc-chondrite). For each sample they gave $x$ and $y$ [@murthy1964].

::: example ex:wcl-two-points (Two grains of one stone)
Chondrule I of the meteorite Peace River has $x = 0.787$ and $y = 0.7478$. Chondrule III has $x = 0.478$ and $y = 0.7267$. When did they start?

*The slope.*
$$ s = \frac{\qty{0.7478}{} - \qty{0.7267}{}}{\qty{0.787}{} - \qty{0.478}{}} = \frac{\qty{0.0211}{}}{\qty{0.309}{}} = \qty{0.0683}{}. $$

*The age.* $t = \ln(1.0683)/(1.395 \times 10^{-11}) = 4.7 \times 10^{9}$ years.

*The start.* $y_0 = 0.7267 - 0.0683 \times 0.478 = 0.6941$.

*Look back.* Two points always lie on a straight line. So nothing in this example could have told us that something is wrong. For that you need a third point.
:::

::: figure fig:wcl-fourteen {fig=e4-07-fourteen-samples width=1}
Fourteen samples of five meteorites with the best line. Open signs: one of the two values stands in brackets in the report. Data from [@murthy1964].
:::

Now all fourteen. The best line is the one of Volume F3 (@def:fit-best-line). It has the slope 0.0659 and meets the axis at 0.6997. So
$$ t = \frac{\ln(\qty{1.0659}{})}{\qty{1.395e-11}{}} = \qty{4.57e9}{}\ \text{years}. $$
You can do this sum yourself. The fourteen pairs and the sums stand on the milestone page of this volume (@lab:wea-a-date-and-a-rain).

Think for a moment about what this is. Somebody took stones that had fallen from the sky, measured two ratios in each, and laid a ruler on the points. Out came the time when the solid pieces of the solar system formed. No one had to know what was in them at the start. The line says that too: 0.6997.

## How sure is a line? {#sec:wcl-doubt}

The points do not lie on the line. They miss it.

::: figure fig:wcl-misses {fig=e4-07-misses-of-the-line width=1}
How far each sample lies above or below the best line, in units of 0.001. Computed from the points of [@murthy1964].
:::

The largest miss is 0.0049, and a typical one is 0.0029. So another set of fourteen samples would have given a slightly different line. How different? The scatter of the points gives the slope the standard uncertainty $u(s) = 0.0042$ (@der:fit-slope-error). For the age that means
$$ u(t) = \frac{u(s)}{\lambda\,(1+s)} = \frac{\qty{0.0042}{}}{\qty{1.395e-11}{} \times \qty{1.066}{}} = \qty{0.28e9}{}\ \text{years}. $$ {#eq:wcl-doubt}

::: figure fig:wcl-many-lines {fig=e4-07-many-lines-fit width=1 interactive=many-lines-fit}
Twenty lines that fit the fourteen points about as well as the scatter allows, and the age of each. On screen a slider draws one after the other. A model: the lines are drawn by chance from the doubt of the slope and of the start.
:::

The age is $4.57 \pm 0.28$ Ga. What is in this ±, and what is not?

- *In it* is one standard uncertainty from the scatter of the points. About one time in three the true value lies outside.
- *Not in it* is the doubt of the half-life. If the half-life is wrong by one percent, all ages of this clock are wrong by one percent, and no number of samples will show it.
- *Not in it* is the question whether all samples started together. The points scatter more than a good measurement does. So perhaps they did not.

Compare. The best age for the Earth is 4.54 Ga, with a doubt of less than one percent. It comes from another clock, uranium and lead [@usgsage2007]. Clair Patterson had got 4.55 ± 0.07 Ga in 1956, also with lead [@wikipediaearthage2026]. Our line agrees with both. It has a larger doubt, and it says the same.

*More samples help, but a wider range helps more.* Take only the six samples of Peace River.

::: figure fig:wcl-narrow {fig=e4-07-narrow-and-wide width=1}
Left: six samples of one meteorite, whose rubidium differs little. Right: all fourteen. The shaded part shows how far the line may turn. Data from [@murthy1964].
:::

Their $x$ runs only from 0.48 to 0.79. The line through them may turn far without missing the points by much, and the age becomes $5.1 \pm 1.2$ Ga. The meteorites with little rubidium hold the left end of the line in place. A ruler on two supports close together wobbles.

## What the line takes for granted {#sec:wcl-assumes}

An isochron does not need a guess for the start. It does need three other things [@wikipediaisochron2026].

1. *One start.* All samples had the same $y_0$. For minerals out of one melt that is a good bet. For stones from different places it is a claim that needs a reason.
2. *One time.* All samples began together.
3. *A closed door.* Nothing came in or went out since then.

If one of the three fails, the points mostly leave the line, and you see it. That is the strength of the method: it carries its own alarm. But the alarm can fail. Two melts that mix also give points on a straight line, and then its slope says nothing about time. @exr:wcl-mixing shows such a line, and shows how one can notice.

::: figure fig:wcl-check-isochron {fig=e4-07-check-read-an-isochron width=1}
For the check below. Four minerals of an invented stone.
:::

::: check chk:wcl-isochron
1. Read the start and the slope from @fig:wcl-check-isochron. How old is the stone?
2. A fifth mineral of the stone has $x = 6.0$ and $y = 0.840$. Does it fit? What could have happened to it?
3. How would the picture have looked 1 Ga ago? Which point has moved most since then?
:::
