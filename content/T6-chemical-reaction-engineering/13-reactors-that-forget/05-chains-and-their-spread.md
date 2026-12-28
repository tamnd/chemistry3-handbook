---
title: Chains and their spread
---

In a tank some molecules stay for a minute and others for a day. For small molecules this costs a little conversion, and that is all. The ones that come out have either reacted or not. *But what if a molecule grows the whole time?* Then it carries its own clock in its length.

## A chain that writes down the time {#sec:fgt-chain-clock}

In some reactions a chain never dies by itself. It takes up one unit after the other as long as there are units, and all chains go at the same speed. This is a living polymerization (@def:ctl-living). Two chains that were in the vessel for the same time have nearly the same length.

Now run the same reaction in two ways. In the first, all chains start together in a closed vessel, and you stop them when 100 units are on, on average. In the second, chains start all the time in a stirred tank, and the flow is such that again 100 units are on, on average.

::: figure fig:fgt-chains-in-a-batch-and-a-tank {fig=t6-13-chains-in-a-batch-and-a-tank width=1}
Twenty chains from a batch and twenty from a tank, each drawn as a line. The mean is 100 units both times. Drawn after the two laws of this section.
:::

The mean is the same, and yet these are two different materials (@fig:fgt-chains-in-a-batch-and-a-tank). In the batch all chains look alike. The tank gives many short ones, and a few that are three times as long as the mean.

## How wide is it? {#sec:fgt-how-wide}

::: example ex:fgt-chain-spread (A batch and a tank)
*The question.* How large is the dispersity in the two cases, for 100 added units on average?

*The batch.* All chains have the same time. Only chance makes them differ, and this gives the crowd of @der:ctl-poisson. With $\nu = 100$ added units and the first one, the dispersity is
$$ 1 + \frac{\nu}{(1+\nu)^2} = 1 + \frac{100}{101^2} = 1.01 . $$

*The tank.* Look at one chain. Two things can happen to it next. It takes up a unit, or it leaves the tank. For 100 units on average, it takes up a unit in 100 of 101 cases. So the chance to get $n$ units is $\left(\tfrac{100}{101}\right)^n\cdot\tfrac{1}{101}$. Each further unit multiplies by the same factor. That is the Flory distribution (@def:flr-flory-distribution), and its dispersity is
$$ 1 + \frac{\nu + \nu^2}{(1+\nu)^2} = 1 + \frac{100}{101} = 1.99 . $$

*Look back.* 1.01 against 1.99, from the same chemistry at the same mean. In the batch 96 percent of the chains have between 80 and 120 units. In the tank 9.5 percent have fewer than ten, and 5 percent have more than 300.
:::

::: figure fig:fgt-two-spreads {fig=t6-13-two-spreads width=1}
The share of the chains with each length. The batch is a narrow hill around 100, the tank a long slope that begins at its highest point. Computed from the two laws of @ex:fgt-chain-spread.
:::

Do you know the long slope? It is the curve of residence times of a stirred tank (@der:rtd-tank-curve), and here somebody has *printed it into matter*. If you could measure the length of each chain, you would have a measurement of the vessel, without any dye. In between lie the tanks in series. For $N$ of them the dispersity is
$$ 1 + \frac{\nu + \nu^2/N}{(1+\nu)^2} , $$ {#eq:fgt-tanks-spread}
and with $\nu = 100$ this gives 1.99, 1.50, 1.34, 1.21 and 1.11 for 1, 2, 3, 5 and 10 tanks. You derive it in @exr:fgt-spread-in-a-row.

## What a narrow crowd needs {#sec:fgt-narrow}

So who wants narrow chains takes a batch or a tube. And the tube must be a good one. If the middle runs faster than the wall, the chains at the wall grow longer. In a narrow tube a molecule wanders from the middle to the wall and back often enough, and the difference averages out (@sec:rtd-layered).

A group in Illinois did this in tubes less than a third of a millimetre wide [@walsh2020]. The dispersities at the exit were 1.02 to 1.11. In a batch the same reaction gives 1.03. There was one condition. The reaction must be slower than the mixing at the entrance. Otherwise the first chains are already long when the last ones start.

Then they turned the matter around. They changed the flow step by step, so that the tube made chains of one length after another, and they collected all of them in one flask. By the programme of the pumps they could draw the shape of the distribution, even a square or a triangle. *A vessel that forgets nothing can be used to write.*

## When the tank does not matter {#sec:fgt-short-lives}

All of this holds for chains that grow as long as they are in the vessel. Many plastics are made by a different kind of chain. A radical starts, takes up a thousand units in about a second and dies (@ex:rdc-thousand). Its whole life is far shorter than its stay in the tank.

For such a chain the tank is a room in which nothing changes while it lives. How long it stays afterwards is of no importance, for it is dead. Its crowd has the width that the chemistry gives it. In a batch the same chains can even come out wider. The units become fewer from hour to hour, so the late chains are shorter than the early ones, and both end in the same drum. *In the steady tank all chains grow in the same soup.*

So the question to ask is once more a question of two clocks. How long does a chain live, and how long does it stay?

- *It lives longer than it stays*: the vessel prints its times into the lengths. Take a batch or a good tube.
- *It lives much shorter than it stays*: the vessel only sets the soup. A tank gives an even one.

You met this pair at the beginning of the chapter, where a grain lived for years and a molecule stayed for seconds. It is the same comparison, with the parts swapped.

::: check chk:chains-and-their-spread
1. In a tank with living chains the flow is doubled. What happens to the mean length, and what happens to the dispersity?
2. A sample of living chains has a dispersity of 1.35, and the chemist swears that no chain died. The chains are long. How many equal tanks in a row would explain it?
3. Why do chains in the tank have the length "one unit only" more often than any other length?
:::
