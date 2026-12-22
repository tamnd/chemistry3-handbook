---
title: The price of washing
---

The crystals lie on the filter, white and wet. The liquid between them is mother liquor, with the last of the dirt. So a chemist washes them with clean, cold water. And because clean is good, once more, and again, and a sixth time to be sure.

Then comes the balance, and some of the product is gone. Nobody has spilled anything. Where is it?

## Each wash takes something {#sec:cry-price}

It has dissolved. Fresh water holds none of the product, and it takes what its curve allows. That is little when the water is cold, and it is taken each time.

::: example ex:cry-cold-wash (What one wash costs)
1.915 g of benzoic acid lie on the filter with 3 g of mother liquor between them, and in this liquid are 0.006 g of dirt. They are washed with 10 g of water of 0 °C. What is gained, and what is lost?

If the water mixes with the old liquid, the share of the dirt that stays is $3/(3 + 10) = 0.23$. So 0.0014 g of dirt stay, and 0.0046 g are gone.

At 0 °C 100 g of water hold 0.170 g of the acid. So the 10 g take 0.017 g at most, 0.9 percent of the product. With water of 25 °C it would be 0.034 g, twice as much.
:::

Look at the two masses once more. The first wash carries away more product than dirt. That is no reason to leave it out, because the dirt was the reason for all this work. But there is a point where you should stop. The second wash costs the same 0.017 g again and takes only 0.001 g of dirt. The third takes 0.0002 g. The price stays, and what you buy gets smaller each time.

@fig:cry-wash-or-lose has six washes in a row, with water of three temperatures. The dirt does not care much whether the water is warm. The product does: six washes with water of 60 °C, as it comes from a hot tap, take more than a third of it.

::: figure fig:cry-wash-or-lose {fig=f2-07-wash-or-lose width=1 interactive=wash-or-lose}
Washing 1.915 g of benzoic acid with 10 g of water, again and again. (a) The dirt that is left, in percent of what was there. (b) The product that is left, in percent. After two or three washes (a) has nearly nothing more to give, and (b) goes on falling.
:::

So the rules are few. The wash is the same solvent as before, ice cold. It is small, so that it covers the crystals and not much more. And two or three times are enough.

## Many small ones {#sec:cry-small-washes}

You have 30 g of ice water for the washing. Do you pour it all at once or in portions? @fig:cry-check-which-wash has three ways to spend it. Choose one before you read on.

::: figure fig:cry-check-which-wash {fig=f2-07-check-which-wash width=0.9}
Three ways to use 30 g of water: all at once at 0 °C, three times 10 g at 0 °C, and three times 10 g at 25 °C. The dark bar is the dirt that is left, and the light one is the product that is lost.
:::

One large wash leaves $3/33$, 9 percent of the dirt. Three small ones leave $(3/13)^3$, 1.2 percent, and they cost no more product, since the water is the same. The third way is as clean as the second and loses twice as much. This is @law:mak-rinse again, with one thing new: here the wall that you rinse can dissolve.

On a suction filter it goes even better than the law says, if the chemist does one thing right. The vacuum is broken first, so that the wash can cover the cake without running off. Then the suction comes on, and the clean liquid pushes the old one down in front of it, as in @fig:cry-displace. Stirring the crystals up in the funnel would only mix the two.

::: figure fig:cry-displace {fig=f2-07-displace-not-dissolve width=1}
A wash on a suction filter. (a) Mother liquor between the crystals. (b) The suction is off, and clean cold liquid stands on top. (c) The suction is on, and the clean liquid drives the old one out.
:::

One more loss is easy to avoid. When you tip the crystals out of the flask, some of them stick to the glass. Fresh water would bring them out and dissolve a part of them. The filtrate brings them out as well, and it cannot dissolve them. Do you see why? It is mother liquor, and it is full already. So a chemist rinses the *flask* with the filtrate first, and washes the *crystals* with fresh cold liquid at the end.

## Pure or plenty {#sec:cry-pure-or-plenty}

Each step of the last two sections cost product: the mother liquor kept 0.085 g, two washes took 0.034 g, and some hangs in the paper. There is no way to get everything back *and* get it clean. A solid with a yield of 85 percent that is pure is good work. One with 99 percent makes a chemist ask what else is in it.

And how do you know that it is pure? Not from its white colour, for table salt is white too. You need a property that dirt changes, and the best one is the melting point. Chapter 10 is about it.

::: simulation sim:cry-crystallize (Again and again) {sim=crystallize}
The program follows the raw solid of @ex:cry-dirt-left through several rounds, with benzoic acid as the product. After one round 6 mg of the 100 mg of dirt are left, after two rounds 0.4 mg, and each round costs about 4 percent of the product.

Then the dirt becomes a little like the product: a gram of crystal has one hundredth of the dirt that comes with a gram of the product in the mother liquor. That sounds like nothing. But nearly all of the product is in the crystals, and so 18 mg of dirt are now inside them, where no wash reaches. Five washes bring the dirt from 23 mg down to 18 mg and not further. A second round brings it to 5 mg. The dirt is invented, and the program knows nothing of time.
:::

::: check chk:cry-wash
1. Why is the washing liquid cold, and why is it the same liquid from which the crystals came?
2. Crystals of benzoic acid hold 2 g of mother liquor. A chemist washes them twice with 6 g of water of 0 °C. What share of the dirt is left, and how much product is lost at most?
3. A friend washes table salt with ice water, "because cold water dissolves less". Look at the curve of salt. Is that a good plan?
4. Why can you rinse the last crystals out of the flask with the filtrate, but not wash the cake with it?
:::
