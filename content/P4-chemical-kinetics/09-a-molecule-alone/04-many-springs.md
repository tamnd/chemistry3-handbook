---
title: Many springs
---

A hot molecule has enough energy to open, and it swings ten thousand times before it does. What is it waiting for?

Think of a molecule as balls with springs between them (@fig:alo-springs-in-a-molecule). $\ce{N2O5}$ has 7 atoms. It can swing in $3 \times 7 - 6 = 15$ ways, and in most of them many atoms move. The hit of a partner shakes the whole thing. But only *one* of the ways to swing opens the molecule: the one that pulls the $\ce{N-O-N}$ bridge apart. The energy is in the house, and it is not in the right room.

::: figure fig:alo-springs-in-a-molecule {fig=p4-09-springs-in-a-molecule width=0.97 interactive=springs-in-a-molecule}
$\ce{N2O5}$ with its bonds as springs. One bond of the bridge is marked: this is where it opens. On the web page you can turn it.
:::

## Throw the portions {#sec:alo-portions}

Let us make a game of it. The energy comes in portions of equal size, and there are $m$ of them. The molecule has $s$ springs. The portions walk from spring to spring without end (@fig:alo-portions-walk). The molecule opens when at least $n$ portions are in the *one* spring that matters. How often is this so?

::: figure fig:alo-portions-walk {fig=p4-09-portions-walk width=1}
Ten portions among five springs, at six moments. The marked spring opens when it holds five. In the last picture it does. Computed with a random walk.
:::

We need one bet: *every way to spread the portions is as good as every other one.* Then the question is only a question of counting.

::: derivation der:alo-springs (Count the ways) {lean="none: a count of arrangements"}
*Step 1. All ways.* Lay the $m$ portions in a row, and put $s - 1$ walls between them, so that $s$ rooms arise. Each order of portions and walls is one way. There are $m + s - 1$ things in the row, and $s - 1$ of them are walls. So the number of ways is
$$ W(m, s) = \binom{m + s - 1}{s - 1}. $$

*Step 2. The good ways.* Put $n$ portions into the spring that matters, and leave them there. The other $m - n$ portions can go where they like, also into this spring. That makes $W(m - n, s)$ ways.

*Step 3. The share.*
$$ P = \frac{W(m - n, s)}{W(m, s)} = \frac{(m-n+1)(m-n+2)\cdots(m-n+s-1)}{(m+1)(m+2)\cdots(m+s-1)}. $$ {#eq:alo-portions}

*Step 4. Small portions.* Let the portions be thousands, and each of them tiny. Then the added 1, 2, 3 do not matter, and each of the $s - 1$ factors is $(m-n)/m = 1 - n/m$. The share of portions is the share of energy, $n/m = E_0/E$.
:::

::: law law:alo-springs (Energy in one spring) {evidence=lab:alo-fall-off lean="none: a count of arrangements and its limit"}
A molecule holds the energy $E$ in $s$ equal springs, and all ways to spread it are equally likely. The chance that one named spring holds at least $E_0$ is
$$ P = \left(1 - \frac{E_0}{E}\right)^{s-1}. $$ {#eq:alo-springs}
It falls fast with the number of springs and rises fast with the energy to spare. Real springs are not equal, and their portions are not small. So $s$ is a number that you fit, and it is smaller than the true number of ways to swing.
:::

::: example ex:alo-portions (Five are needed)
*Ten portions, five springs.* There are $W(10, 5) = \binom{14}{4} = 1001$ ways. In $W(5, 5) = \binom{9}{4} = 126$ of them the named spring has five or more. The share is 0.126, one in eight.

| springs | ten portions in all | only six in all | ten, by the formula for small portions |
| --- | --- | --- | --- |
| 2 | 0.545 | 0.286 | 0.500 |
| 3 | 0.318 | 0.107 | 0.250 |
| 5 | 0.126 | 0.024 | 0.063 |
| 10 | 0.022 | 0.002 | 0.002 |

*Read a column down.* More springs, and the energy gets lost in the house. *Read a row across.* With six portions only one is left to spare. The share falls, by a factor of two for two springs and by eleven for ten springs. The last column shows that ten portions are not many if there are ten springs.
:::

::: figure fig:alo-share-in-one-spring {fig=p4-09-share-in-one-spring width=0.97}
The share of the good ways against the number of springs, for ten and for six portions in all. Five are needed in the marked spring. Computed.
:::

::: figure fig:alo-throw-the-portions {fig=p4-09-throw-the-portions width=0.95 interactive=throw-the-portions}
A game to test the count. On the web page you throw ten portions into five springs, again and again, and count how often the marked one has five. In print: the result of the first 200 throws.
:::

## Time {#sec:alo-spring-time}

A share is not yet a time. For the time we say: the portions are mixed anew with each swing. A swing takes about $10^{-13}$ s. So the hot molecule throws the dice $10^{13}$ times in a second, and its constant is
$$ k_2(E) = \nu\left(1 - \frac{E_0}{E}\right)^{s-1}, \qquad \nu \approx 10^{13}\ \text{to}\ 10^{14}\ \mathrm{s}^{-1}. $$ {#eq:alo-k-of-e}

This is the point where the simple law was too simple. It has *one* number $k_2$ for all hot molecules. In truth $k_2$ depends on the energy, and strongly.

::: example ex:alo-energy-to-spare (A little more than enough)
*Take six springs. What share of the swings is good, if the molecule has 1.15, 1.5, 2 or 3 times the threshold?*

| energy | $1 - E_0/E$ | share, power 5 | one good swing in |
| --- | --- | --- | --- |
| $1.15\,E_0$ | 0.130 | 0.000038 | 26,000 |
| $1.5\,E_0$ | 0.333 | 0.0041 | 240 |
| $2\,E_0$ | 0.500 | 0.031 | 32 |
| $3\,E_0$ | 0.667 | 0.13 | 8 |

*What does it say?* Most hot molecules have only a little more than the threshold, because energy is rare. They wait for tens of thousands of swings. This is what we met in @ex:alo-gift. The few that got a big gift are open almost at once. These are the two sorts of @sec:alo-lower-and-wider.
:::

::: figure fig:alo-more-energy-more-haste {fig=p4-09-more-energy-more-haste width=0.97}
The share of good swings against the energy, for 3, 6 and 12 springs. Computed from @eq:alo-springs.
:::

Now give the same energy, 1.5 times the threshold, to molecules of different size. With 2 springs the mean wait is 0.3 ps. With 3 it is 0.9 ps, with 6 it is 24 ps, and with 12 it is 18 *nanoseconds* (@fig:alo-large-molecule-waits). A large molecule can carry far more energy than it needs to break, and for a long time nothing happens.

::: figure fig:alo-large-molecule-waits {fig=p4-09-large-molecule-waits width=0.97}
How long does a hot molecule last? The energy is 1.5 times the threshold in all cases, and only the number of springs changes. Computed with $10^{13}$ swings in a second.
:::

## Why the centre moves {#sec:alo-centre-moves}

Go back to the two clocks. The centre of the fall-off is the pressure at which both ring at about the same time. The small molecule falls apart in a picosecond. To be stopped it must be hit in a picosecond, and this needs a dense gas. The large one waits for nanoseconds or longer, so a hit now and then is enough.

::: figure fig:alo-why-the-half-pressure-moves {fig=p4-09-why-the-half-pressure-moves width=1}
A long wait needs few hits. Left, a small molecule in a dense gas. Right, a large one in a thin gas. Both are at the centre of their fall-off.
:::

So *the larger the molecule, the lower the centre.* With real numbers you will see this in the next section. For molecules of three atoms the centre is above ten times the pressure of the air. For the one molecule of five atoms in the table it is half of it. For large molecules you would have to pump long and hard, and their steps have order one in every ordinary flask. This is why the puzzle of 1920 was a puzzle: the chemists worked with middle-sized molecules in dense gas.

There is a second effect, and it goes the same way. Many springs make hot molecules *more common*. With one spring the share with more than $E_0$ is $\mathrm{e}^{-E_0/RT}$. With $s$ springs there are more ways to hold the energy, and for a high threshold the share is larger by about
$$ \frac{1}{(s-1)!}\left(\frac{E_0}{RT}\right)^{s-1}. $$ {#eq:alo-more-common}

::: example ex:alo-many-carriers (More hot ones than Arrhenius thought)
*Let $E_0/RT = 40$. By which factor do 3, 5 and 8 springs help?* For 3 springs it is $40^2/2 = 800$. For 5 springs it is $40^4/24 = 1.1 \times 10^5$, and for 8 it is $40^7/5040 = 3.3 \times 10^7$.

*Is this seen?* For $\ce{N2O5}$ in nitrogen a gift comes with every $2.3 \times 10^9$th hit, that is a share of $4 \times 10^{-10}$. The bare exponential, with $E_0/RT = 37.2$, is $7 \times 10^{-17}$. So the gifts are six *million* times as common as with one spring. The factor of @eq:alo-more-common has this size for 7 to 8 springs.

*But* the shape of the curve asks for 5 or 6, and the molecule has 15 ways to swing. One number $s$ cannot do all the work. The portions of the stiff springs are too large to be handed round at room temperature, so these springs stand aside. A better theory counts the true portions of each spring (P14).
:::

This was a great help in the 1920s. Lindemann's first law, with one spring, gave far too few hot molecules. Hinshelwood showed in 1926 that energy in many ways to swing repairs this [@hinshelwood1926]. Then Rice and Ramsperger in 1927, and Kassel in 1928, added the other half: the energy must also come *to one place* [@rice1927; @kassel1928]. Their three names, with the name of Marcus, who later counted the states of the pass as well, are on the theory that is used today. It is called RRKM.

::: figure fig:alo-two-chemists-1928 {fig=p4-09-two-chemists-1928 width=1}
Three names of 1927 and 1928, and one thought: the energy must come to one place. A drawing, not a portrait.
:::

## The bet {#sec:alo-the-bet}

All ways to spread the energy are equally likely, we said. Is this true? It says that energy which comes in at one end of the molecule is everywhere after a few swings, and that the molecule has *forgotten* where it was hit. For most molecules this is good, because opening takes thousands of swings and spreading takes few. It gets doubtful when a molecule opens so fast that the energy has no time to spread. Such cases have been looked for, and they are rare. If the bet holds, a chemist cannot break a bond of choice by putting energy into it. The energy does not stay there.

::: check chk:many-springs
1. Four portions, two springs, three portions needed in the first. Write down all the ways. How large is the share, and what does @eq:alo-portions say?
2. A hot molecule has twice the threshold. How much longer does it last with 8 springs than with 4?
3. Put the three molecules of @fig:alo-check-springs in order, from the highest centre pressure to the lowest.
4. "A large molecule has more bonds, so it breaks sooner." What is right here, and what is wrong?
:::

::: figure fig:alo-check-springs {fig=p4-09-check-springs width=0.97}
For the check question 3. Three molecules with about equal thresholds.
:::

You have taken a molecule apart. Now run the film backwards.
