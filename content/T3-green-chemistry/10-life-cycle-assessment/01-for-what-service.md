---
title: For What Service?
---

Before you compute anything, you have to say what you compute it *for*. This sounds like a formality. It is the choice that turns most results over.

## One turn of the dryer {#sec:lca-one-turn}

Begin small, with the shirt in the dryer. What is there to see?

::: figure fig:lca-three-views {fig=t3-10-three-views-a-kilowatt-hour width=1}
One turn of the dryer in three views. The third one is a sum, and nothing in it was seen or weighed at the dryer.
:::

You see a warm drum and damp air. The particles do something that you know from the clothes line too: water molecules leave the fibres and go into the air. The heat only makes it faster. And the account says 0.013 kg of carbon dioxide. Where is this gas? Not in the room. It came out of the chimneys of power stations, somewhere, while the drum went round.

So the third box has another nature than the first two. You can look into the drum. You could look at the fibres with a good instrument. But the 0.013 kg are a product of three numbers, and each of them came from somebody. The 0.15 kg are from a kitchen scale. The 0.5 kWh for a kilogram of clothes is our round number. The 0.177 kg for a kilowatt hour is a number that a government prints for its country and for one year [@ukfactors2025].

Such an account has four words, and this chapter takes them one after the other.

::: figure fig:lca-look-here {fig=t3-10-look-here-first width=1}
Look here first. Service, line, table, factor, and only then a result. The numbers are those of the shirt.
:::

## Four doors {#sec:lca-four-doors}

A scale has one display. An account has four doors, and somebody has to go through each of them before the first number is there.

::: figure fig:lca-four-choices {fig=t3-10-four-choices width=1}
Four questions, and under each two answers that a careful person could give.
:::

Two honest people can go through different doors and come out with different results. Neither of them has made a mistake. That is why a result without its four choices says nothing, and why the most useful page of such a report is the first one and not the last.

We begin at the first door.

## Two paints {#sec:lca-two-paints}

Two paints, A and B, stand in a shop. For one kilogram of A, 2.0 kg of carbon dioxide go into the air, for one kilogram of B 3.0 kg. (The paints and their numbers are invented.) Which one does less?

::: example ex:lca-two-paints (One wall for ten years)
A wall needs 3.0 kg of paint A or 2.0 kg of paint B, because B covers better. Paint A looks good for 5 years and paint B for 10. Compare them in three ways.

*By the kilogram.* 2.0 against 3.0. Paint A wins.

*By the wall, painted once.* $3.0 \times 2.0 = 6.0$ kg for A, and $2.0 \times 3.0 = 6.0$ kg for B. Nobody wins.

*By the wall, good for ten years.* A has to be painted twice, which gives 12.0 kg. B is painted once, 6.0 kg. Paint B wins by a factor of two.

*Look back.* No paint has changed, and no number was wrong. The *question* has changed. Who buys paint does not want a kilogram. He wants a wall that looks good.
:::

::: figure fig:lca-one-kilogram {fig=t3-10-one-kilogram-is-not-fair width=1}
The two paints under three units. One kilogram is the easiest unit, and here it is the one that nobody needs.
:::

::: definition def:lca-functional-unit (Functional unit) {lean="none: a definition, with nothing to prove"}
The **functional unit** of an account is the service that it is about, with a number, a quality and a time: *how much* of *what*, *how good* and *for how long*. All things that are compared must give the same functional unit.
:::

"One litre of paint" is no service. "One square metre of wall, covered so that the old colour does not show, for ten years" is one. You can test your own unit with a short question: could something *of another kind* give it too? For the wall this could be a wallpaper, or a wall that needs no paint at all. If a unit lets only your own product in, it is not a unit but an advertisement.

## A pair of dry hands {#sec:lca-towel}

What gives you dry hands? A paper towel, a stream of warm air, a towel of cloth. A kilogram of paper, an hour of air and one towel have nothing in common. But they all do one job: one pair of hands is dry.

::: figure fig:lca-towel {fig=t3-10-unit-for-a-towel width=1}
One service and three ways to it. The numbers under the boxes hang on our habits: two sheets, twenty seconds, ten pairs of hands for each wash.
:::

Where do the three numbers come from? Two sheets weigh 4 g, and new paper counts 1.35 kg for a kilogram, so 5.4 g. Warm air takes 1.5 kW for 20 s, which is 0.0083 kWh, so 1.5 g. The cloth towel is the interesting one. It weighs 100 g, we wash it after ten pairs of hands and dry it on a line, and it lives for a thousand. So each pair of hands carries a thousandth of the *making* and a tenth of a *wash*. That gives 2.2 g and 0.2 g.

Is the air the winner? For our habits, yes. Somebody who takes one sheet gets 2.7 g for paper. Somebody who stands under the air for 40 s gets nearly 3 g. Then the paper has won against the air, and the towel of cloth with 2.4 g is ahead of both. Each of the numbers is small, and the habit decides.

One more thing is hidden in the word "service". Some people say that a towel must also leave no germs, and others that it must make no noise. These are parts of the quality. If you leave them out, write it down.

## On the short path: the E factor in one box {#sec:lca-e-in-a-box}

You did not read Chapter 3? This is what you need from it. The E factor is the mass of waste for one kilogram of product (@def:cta-e-factor). PMI is all the mass that goes in for one kilogram, and it is $E + 1$ (@thm:cta-pmi-is-e-plus-one). The *atom economy* is the share of the reagents that has a place in the product, on paper (@def:cta-atom-economy). It is computed from the equation, and the yield is measured.

These numbers are accounts too. Their unit is always "one kilogram of product", and their line is the fence of the plant. This chapter makes both of them free: another unit, another line, and not only mass.

::: figure fig:lca-check-unit {fig=t3-10-check-write-the-unit width=1}
Four pairs that somebody wants to compare. The right column is yours.
:::

::: check chk:lca-unit (Check yourself)
1. Write a functional unit for each pair in @fig:lca-check-unit. It needs a number, a quality and a time, or a reason why one of them is not needed.
2. For which of the four pairs would "one piece" be a trap?
3. In the paint example, B is a little dearer, and somebody paints his room in a new colour every three years. What is his functional unit, and which paint wins?
:::
