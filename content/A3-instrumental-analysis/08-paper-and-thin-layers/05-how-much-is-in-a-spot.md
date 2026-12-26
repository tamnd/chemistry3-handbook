---
title: How Much Is in a Spot?
---

The place of a spot says *who might it be*. Can the spot also say *how much*?

## A row of steps for the eye {#sec:ppr-row}

::: figure fig:ppr-row {fig=a3-08-spot-and-standards width=1}
One plate with four known amounts and one unknown, a model. The drops had the same size and differ in what was in them.
:::

Look at @fig:ppr-row and place the unknown spot in the row. It is darker than 4 and lighter than 6. So you write $5 \pm 1$, and you have made a measurement. Your eye cannot say how dark a spot is, but it is good at saying which of two is darker. This is the trick of the whole section: *do not ask for a value, ask for a neighbour*.

All five spots stand on *one* plate. A row from yesterday's plate would not do, for you know from Section 8.2 how much a strip can change.

## Why darkness bends {#sec:ppr-bends}

A machine can measure the light that comes back from a spot. It shines on the plate and compares the spot with a clean place beside it. Will twice the amount look twice as dark?

::: figure fig:ppr-bend {fig=a3-08-area-of-a-spot width=1}
How dark a spot is against the amount in it, from the equation of Kubelka and Munk. The dashed line is what one might expect.
:::

It does not, as @fig:ppr-bend shows. The first bit of colour takes away much light. The next bit finds less light to take. Eight times the amount makes the spot only 1.7 times as dark.

You know such a bend from Chapter 3 and from the law of Beer and Lambert (@law:bee-beer-lambert). But a spot is no cuvette. In a clear liquid light goes straight through. In white powder it is thrown from grain to grain, goes in at one place and comes out at another. Paul Kubelka and Franz Munk described this in 1931, for paint [@wikipediakubelkamunk2026]. If $R$ is the share of the light that comes back, then
$$ \frac{K}{S} = \frac{(1 - R)^2}{2R} , $$ {#eq:ppr-kubelka}
and $K/S$ grows in a straight line with the amount: $K$ stands for taking up light, and $S$ for throwing it about.

::: example ex:ppr-straight (From a bend to a line)
*Three spots send back 0.54, 0.42 and 0.30 of the light. The amounts are 1, 2 and 4. Show that @eq:ppr-kubelka makes a line of them.*

*Solution.* The left side is $0.46^2/1.08 = 0.196$ for the first spot, $0.58^2/0.84 = 0.400$ for the second, and $0.70^2/0.60 = 0.817$ for the third. Divided by the amounts that gives 0.196, 0.200 and 0.204.

*Check.* The three quotients agree within the rounding of $R$. The darkness itself, $1 - R$, gives 0.46, 0.29 and 0.175 per unit of amount, and that is no line at all.
:::

The equation holds for a thick, dull and even layer. A spot on a plate is thin, and its edge is paler than its middle. So nobody should trust the formula without a test. The test is the row of standards.

::: example ex:ppr-amount (An amount with a ±)
*Four standards with 2, 4, 6 and 8 units give the signals 0.41, 0.79, 1.22 and 1.58. Each signal is the sum of $K/S$ over the whole spot. The unknown gives 1.00. How much is in it?*

*Solution.* The best line through the four points is $0.015 + 0.197\,m$ (@sec:cal-read-down shows how one gets it). So $m = (1.00 - 0.015)/0.197 = 5.0$. The points miss the line by 0.020, and @eq:cal-read-back turns this into an error of 0.11 units. We write $5.0 \pm 0.1$.

*Check.* By eye we had $5 \pm 1$. The row and the machine agree, and the machine is ten times as sure. But this ± contains the scatter of the line and nothing else. The size of the drops is not in it, and no two drops are equal.
:::

What about the camera of your phone? It would like to help. But a value in a picture is not a share of the light, as Chapter 1 has shown, and the phone changes its curve when it likes. Without the curve of your phone, stay with the neighbour in the row.

## Dark spots on a green glow {#sec:ppr-lamp}

Most substances have no colour. How do you see a spot of caffeine?

::: figure fig:ppr-lamp {fig=a3-08-plate-under-a-lamp width=1}
A plate in a closed box of a laboratory. The layer glows green under a lamp that you cannot see. Where caffeine takes up the light, the layer stays dark.
:::

The layer of such a plate contains a powder that glows under ultraviolet light (@sec:tlc-seeing). Caffeine takes up that light, so the powder under it stays dark. The spot is a *shadow*. Such a lamp harms eyes and skin, so it sits in a closed box, and people look through a window that holds the light back. This is a scene from a laboratory and nothing for a kitchen.

And here comes the question of this volume: what would you see if the substance were not there? A bright green place. And if the substance is there but takes up none of this light? A bright green place as well. An empty plate is not proof of an empty sample. It says that this lamp and this layer have found nothing.

How small may a spot be? That depends on the substance, the layer and the machine, and it is the question of Chapter 3 again. You need the blank, its scatter and a slope. A number that somebody else found on another plate is not yours.

::: figure fig:ppr-check-sure {fig=a3-08-check-how-sure width=1}
Three rows of standards with one unknown each, a model, for @chk:ppr-sure.
:::

::: check chk:ppr-sure
1. In @fig:ppr-check-sure the three unknowns all come out as 5. Which one may be written as 5, which as 5.0, and which as 5.00?
2. Two spots send back 0.50 and 0.25 of the light. How do the amounts compare if @eq:ppr-kubelka holds?
3. The unknown is darker than all four standards. A friend wants to go on with the line. What do you say?
4. A plate shows no spot under the lamp. Write one honest sentence for the report.
:::
