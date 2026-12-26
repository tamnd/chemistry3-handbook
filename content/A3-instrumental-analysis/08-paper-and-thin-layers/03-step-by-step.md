---
title: Step by Step
---

All molecules of one colour have the same share of time. Why then do they not arrive at the same place? You can work this out with a row of cups and some coins, and at the end you know how wide a spot must be.

## A row of cups {#sec:ppr-cups}

Cut the strip in your mind into short pieces, and draw each piece as a cup. All molecules of a colour begin in cup 0. Then the water moves on by one cup. The molecules that are in the water go with it, and those that are held stay behind.

Take a colour with the share $p = 0.5$. In each step half goes on and half stays.

::: figure fig:ppr-half {fig=a3-08-half-goes-on width=1}
A row of five cups before the first step and after one, two and three steps. In each step one half of every cup goes on.
:::

Follow the picture row by row. After one step the halves are in cups 0 and 1. After two steps you have a quarter, a half and a quarter. Why is the middle larger? Two ways lead there: go and stay, or stay and go. Only one way leads to each end. After three steps the numbers are 1, 3, 3 and 1 eighths.

Something has happened that no step intended. Nobody spread the molecules out, and each step treats them all alike. Yet they are spread, only because each of them decides by itself.

This is the hill of heads and tails that you met with the counting of clicks (@def:cha-binomial), and @fig:ppr-hill shows how it grows.

::: figure fig:ppr-hill {fig=a3-08-row-of-coins width=1 interactive=hill-that-walks}
The crowd after 5, 20 and 100 steps, for a share of 0.5. In the web edition you choose the number of steps and the share.
:::

::: derivation der:ppr-binomial (Place and width of the hill) {lean="none: mean and scatter of a sum of independent steps, from F3"}
In one step a molecule goes on by 1 with the chance $p$ or by 0 with the chance $1 - p$. The mean of one step is $p$. For its scatter we need the mean of the square, less the square of the mean. The square of 1 is 1 and the square of 0 is 0, so
$$ \sigma_1^2 = p - p^2 = p(1-p) . $$
Now take $n$ steps that know nothing of one another. The means add, and the squares of the scatters add too (@eq:sca-squares-add). So the crowd stands at
$$ \bar{x} = np \qquad\text{with the scatter}\qquad \sigma = \sqrt{np(1-p)} . $$ {#eq:ppr-hill}
:::

The front is one cup farther after each step, so it stands at $n$. The spot stands at $np$. Divide, and you have $R_\mathrm{f} = p$ once more. The cups tell the same story as the walkers, and they tell something new as well: the *width*.

::: example ex:ppr-hundred-cups (The hill after 100 cups)
*A colour has the share 0.5. Where is it after 100 steps, and how wide is the hill? And after 20 steps?*

*Solution.* After 100 steps it stands at cup 50, with $\sigma = \sqrt{100 \times 0.5 \times 0.5} = 5$. After 20 steps it stands at cup 10, with $\sigma = \sqrt{5} = 2.2$.

*Check.* Five times as many steps bring the hill five times as far. But the width has grown by $\sqrt{5} = 2.2$ only.
:::

## Far and wide {#sec:ppr-far-wide}

Everything good in chromatography comes from the last line of that example.

::: figure fig:ppr-far {fig=a3-08-far-and-wide width=1}
The way of the hill grows with the number of steps, and its width grows with the square root. Share 0.5.
:::

A spot gets wider all the time, and you cannot stop it. But it moves faster than it widens. Now put two colours on the strip, with the shares 0.5 and 0.4. Their distance is $0.1\,n$. It grows like a way. The widths grow like roots. So sooner or later the gap wins.

::: figure fig:ppr-two-hills {fig=a3-08-two-hills-part width=1}
Two colours with the shares 0.4 and 0.5 after 50, 100 and 390 steps. The hills get wider, and still they part.
:::

How many steps are enough? Let us call a gap clean when the distance of the two middles is twice the sum of the two scatters. Then the two hills touch only with their thin feet.

::: example ex:ppr-how-many-steps (How many steps for a clean gap?)
*Two colours have the shares 0.5 and 0.4. How many steps do they need?*

*Solution.* We want $n\,\Delta p = 2(\sigma_1 + \sigma_2) = 2\sqrt{n}\left(\sqrt{0.5 \times 0.5} + \sqrt{0.4 \times 0.6}\right)$. The two roots are 0.500 and 0.490. Divide by $\sqrt{n}$ and by $\Delta p = 0.1$, and $\sqrt{n} = 19.8$. So $n$ is about 390.

*Check.* After 390 steps the gap is 39 cups and the scatters are 9.9 and 9.7. Twice their sum is 39. After 100 steps the gap is only 10, and twice the sum is 20.
:::

What if the shares were 0.50 and 0.45? The gap is half as large, so four times as many steps are needed, about 1600. Small differences are expensive. This one sentence explains why the columns of Chapter 9 are so long.

## What is a step? {#sec:ppr-what-step}

There are no cups in a filter. A step is a piece of paper that is long enough for the molecules to make up their minds: some hold on, some float, and the two groups come into balance. If that happens quickly, the pieces are short and there are many of them in a centimetre.

Can you count them? Yes, backwards. Measure how far a spot has gone and how wide it has become, and ask how many steps give this pair of numbers. For a spot like ours the answer is a few hundred on 60 mm. You will do it in @exr:ppr-how-often.

Archer Martin and Richard Synge brought this way of thinking to chromatography. In 1941 they published a new form of the method with two liquids, one of them held fast in a solid [@martinsynge1941]. They cut the column in their minds into plates, a word from the tall towers in which liquids are distilled [@wikipediatheoreticalplate2026]. In 1944 paper took the place of the column [@consden1944], and in 1952 the two men shared the Nobel Prize in Chemistry for it [@nobelchemistry1952].

::: figure fig:ppr-story {fig=a3-08-martin-and-synge width=1}
From a word to a prize, in half a century.
:::

One warning. The cups foretell the best that a strip can do. The spot had a width before it moved at all, because the drop was not a point. Wide drops give wide spots, whatever the paper can do. That is why a drop should be small, and why the second drop waits until the first one is dry.

::: figure fig:ppr-check-steps {fig=a3-08-check-more-steps width=1}
Two strips of the same length with the same two colours, a model, for @chk:ppr-steps.
:::

::: check chk:ppr-steps
1. Both strips in @fig:ppr-check-steps are 60 mm long. Which one had more steps? How do you see it?
2. A colour has $p = 0.2$. Where is it after 100 steps, and how large is $\sigma$?
3. For which share $p$ is the hill widest after $n$ steps? And for which shares does it not widen at all? Say in words why.
4. You take a strip of twice the length, with the same paper. By which factor does the gap between two colours grow, and by which factor the width?
:::
