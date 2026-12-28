---
title: How many doors are open
---

Think of a house with two doors. The first one is always open. The second one stands higher, and how far it is open depends on the temperature. This section turns the picture into a number.

## Two states {#sec:prt-two-doors}

Take the gap of 1 kJ/mol from @ex:bol-one-kilojoule. At 300 K the factor is 0.670. For each hundred molecules in the lower state there are 67 in the upper one. So which *share* of all molecules is up?

Not 67 %. There are $100 + 67 = 167$ molecules, and 67 of them are up. That is 40 %. To get a share you divide by the sum. The sum for *one* molecule in the lower state is $1 + 0.67 = 1.67$, and this is the number of the strip.

::: figure fig:prt-doors {fig=p6-03-how-many-doors-are-open width=1}
A house with two doors at 50, 100 and 300 K. The lower door is always open. The upper one is open by 9, 30 and 67 %. Below stands the number of open doors.
:::

@fig:prt-doors gives the number a picture. In the great cold one door is open, and the sum is 1. In the great heat two are open, and the sum is 2. At 300 K it is 1.67, so "one door and two thirds of another". The sum *counts the states that are open at this temperature*. A state counts in full when it costs nothing. When it costs energy, it counts only by its Boltzmann factor.

::: definition def:prt-q (The sum over the states) {lean="none: a definition, with nothing to prove"}
A molecule has levels with the energies $\varepsilon_i$ above its lowest one. On the level $i$ there are $g_i$ states. Then
$$ q = \sum_i g_i\,\mathrm{e}^{-\varepsilon_i/(kT)} $$ {#eq:prt-q}
is the **partition function** of the molecule. It has no unit. It counts the states that are open at the temperature $T$.
:::

The name is a dry one. It says that the molecules are parted among the levels. We mostly say "the sum".

Be careful with the letter. In P2 and P3 $q$ was a heat. *In this volume $q$ is never a heat.* It is a sum over states, and we write a heat as $T\,\Delta S$ or with a word. The capital letter $Q$ comes in @sec:prt-whole-sample, for a whole sample.

::: law law:prt-share (The share of a level) {lean="none: the Boltzmann factor, divided by the sum so that all shares add up to one"}
In a sample at rest with the temperature $T$ the share of the molecules on the level $i$ is
$$ p_i = \frac{g_i\,\mathrm{e}^{-\varepsilon_i/(kT)}}{q}. $$ {#eq:prt-share}
:::

The factor of Chapter 2 told you how two states compare. It could not say how many molecules are in one of them. With $q$ it can. The lowest state has the energy zero and the factor 1, so its share is just $1/q$. When 1.67 states are open, the lowest one holds one part in 1.67.

::: example ex:prt-two-states (Two states, 1 kJ/mol apart)
At $T = \qty{100}{K}$ the factor of a gap $\Delta E = \qty{1.0}{kJ/mol}$ is
$$ \mathrm{e}^{-\Delta E/(RT)} = \qty{0.300}{}, \qquad\text{so}\qquad q = 1 + \qty{0.300}{} = \qty{1.300}{}. $$
The share of the upper state is $0.300/1.300 = \qty{0.231}{}$. The same for five temperatures:

| Temperature in K | 50 | 100 | 200 | 300 | 1000 |
| --------------------------- | -----: | -----: | -----: | -----: | -----: |
| Factor of the upper state | 0.0902 | 0.3004 | 0.5481 | 0.6697 | 0.8867 |
| Sum $q$ | 1.0902 | 1.3004 | 1.5481 | 1.6697 | 1.8867 |
| Share of the upper state | 0.083 | 0.231 | 0.354 | 0.401 | 0.470 |

*Look back.* The sum climbs from 1 to 2, and it never gets there. The share climbs to one half.
:::

This is the answer to the question on the first page. In the heat the share of the upper state goes to *half*. Heat opens the second door. It does not close the first one.

::: figure fig:prt-q-of-two-states {fig=p6-03-q-of-two-states width=1}
The sum $q$ of two states against the temperature. The gap is 1 kJ/mol. The five points are the numbers of the example.
:::

In @fig:prt-q-of-two-states the curve is flat in the cold. Then it bends up, and later it gets flat again. Remember the places where it rises. All that is interesting in this chapter happens there.

::: figure fig:prt-add-the-bars {fig=p6-03-add-the-bars width=1}
The levels 0, 1 and 3 with the three factors 1, 0.794 and 0.5. Put the bars on top of each other. The height of the pile is $q$, and the parts of the pile are the shares.
:::

You can also add with strips of paper. @fig:prt-add-the-bars uses the ladder 0, 1, 3 of @sec:bol-six, where each unit of energy keeps 0.794. The factors are 1, 0.794 and $0.794^3 = 0.5$. The pile is 2.294 high. If you make it one unit high, its three parts are 43.6, 34.6 and 21.8 %, as in @ex:bol-more-molecules. So $q$ is a pile of bars, and the shares are the same pile on another scale.

## Several states with one energy {#sec:prt-many-doors}

A level can have several states. The next level of the turning CN had three (@ex:bol-cyanogen). What does this do to the sum? Each state is a door of its own, so each adds its factor. This is the $g$ in @eq:prt-q.

Take one state below and *five* above it, as in @fig:prt-several-states. The five have the same energy. Each of them is less full than the lower one, at every temperature. But there are five.

::: figure fig:prt-several-states {fig=p6-03-several-states-one-energy width=1}
One state below and five states above. Left: the ladder. Right: the bars of the six factors when $kT$ is just the gap. The five upper bars are short, but together they are longer than the lower one.
:::

::: example ex:prt-many-doors (Five to one)
Let $kT$ be equal to the gap. Each upper state has the factor $\mathrm{e}^{-1} = \qty{0.368}{}$. The sum is
$$ q = 1 + 5\times\qty{0.368}{} = \qty{2.84}{}, $$
and the share of the upper *level* is $5\times0.368/2.84 = \qty{0.648}{}$. Two of three molecules are up, although going up costs energy.

When are both levels equally full? Then $5\,\mathrm{e}^{-\varepsilon/(kT)} = 1$, so $kT = \varepsilon/\ln5 = 0.62\,\varepsilon$. Above this temperature the upper level has more molecules. In the great heat it has five of six.

*Look back.* No single upper state ever has more molecules than the lower state. The *level* wins by its number of doors.
:::

::: figure fig:prt-upper-wins {fig=p6-03-upper-step-wins width=1}
One state below and five above. The shares of the two levels against the temperature. The curves cross where $kT$ is 0.62 of the gap.
:::

@fig:prt-upper-wins has two curves that cross. In the cold the energy decides, and in the heat the number of states does. A chain molecule that is stretched in the cold and curled up in the heat does the same, because there are many ways to be curled up. So does a crystal that melts. We come back to this contest in @sec:prt-balance.

## A ladder without an end {#sec:prt-ladder}

A bond has many levels at nearly equal distances (@law:vib-ladder). The sum has as many terms as the ladder has steps. Do you have to add them all?

Write $a$ for the factor of one step. Then the factors are 1, $a$, $a^2$, $a^3$ and so on. @fig:prt-ladder-by-halving does it for $a = \tfrac12$ with a strip of paper: a strip of the length 2 is filled by 1, by a half, by a quarter, by an eighth. Each piece takes half of what is left. The strip is never full, and it is never too short.

::: figure fig:prt-ladder-by-halving {fig=p6-03-ladder-by-halving width=1}
The sum $1 + \tfrac12 + \tfrac14 + \tfrac18 + \ldots$ on a strip of the length 2. Each piece fills half of the gap that is left.
:::

::: derivation der:prt-geometric-sum (The sum of an endless ladder) {lean="none: the sum of a geometric row, taken over from F1 and tested here with a number"}
1. Write the sum, and below it the same sum multiplied by $a$:
$$ q = 1 + a + a^2 + a^3 + \cdots, \qquad a\,q = a + a^2 + a^3 + \cdots $$
2. The second row is the first one without its 1. So $q - a\,q = 1$, and
$$ q = \frac{1}{1-a}. $$
3. With $a = \mathrm{e}^{-\varepsilon/(kT)}$ for a ladder with the step $\varepsilon$ this is
$$ q = \frac{1}{1 - \mathrm{e}^{-\varepsilon/(kT)}}. $$ {#eq:prt-ladder}
*Test it.* For $a = \tfrac12$ it gives 2, the length of the strip. Step 2 needs an $a$ below one, so that the last terms go to nothing. A Boltzmann factor of a real step is always below one.
:::

::: example ex:prt-ladder-sum (Iodine again)
The step of $\ce{I2}$ is $\varepsilon/k = \qty{306.9}{K}$ (@ex:bol-iodine). At $T = \qty{298.15}{K}$ the factor is $a = \qty{0.357}{}$, and
$$ q = \frac{1}{1-\qty{0.357}{}} = \qty{1.556}{}. $$
One and a half states of the shaking are open. The lowest one holds $1/1.556 = 64$ %. This is the 643 of a thousand from Chapter 2, without a list.

*Look back.* For nitrogen with 3352 K the same formula gives $1 + 1.3\times10^{-5}$. At room temperature its bond has one open door.
:::

A row of ladders is in @fig:prt-doors-of-a-ladder. When the step is large against $kT$, the sum is near 1. When it is small, many doors are open, and their number is close to $kT/\varepsilon$ and a half. For a step of $0.2\,kT$ the formula gives 5.52.

::: figure fig:prt-doors-of-a-ladder {fig=p6-03-doors-of-a-ladder width=1}
The factors of three ladders with the steps 3, 1 and 0.2 $kT$. The sum of the bars is 1.05, 1.58 and 5.52.
:::

::: pitfall pit:prt-not-molecules (What q does not count)
$q$ does not say how many molecules you have. It belongs to *one* molecule. A glass and a lake of the same water have the same $q$ for the shaking of one molecule. Nor does it say how many states exist. A ladder has no end, but at room temperature 1.56 states of iodine are open.
:::

::: remark rem:prt-other-books (How other books write it)
Many books write $z$ for our $q$ and $Z$ for our $Q$. They also write $\beta$ for $1/(kT)$, and then each formula of this chapter gets shorter by one bracket. We write $kT$ in full, because you can feel a temperature and not a $\beta$.
:::

::: check chk:prt-count-the-doors
@fig:prt-check-doors shows four ladders at the same temperature. Which of the sums 1.05, 1.58, 2.10 and 5.5 belongs to which ladder? You need no calculator.
:::

::: figure fig:prt-check-doors {fig=p6-03-check-count-the-doors width=1}
Four ladders with the same $kT$, which is drawn as a bar at the side. One of them has three states on its first step.
:::
