---
title: The same stage elsewhere
---

Nothing in the box of @sec:eqs-what-a-stage-does speaks of boiling. So take it back to the shirt, and settle the question of the bucket.

## The shirt against the water {#sec:eqs-shirts}

A wet shirt that you have pressed still holds some water, always about the same amount. Call this amount *one volume*. The soap is in this water. You have three volumes of clean water for each shirt.

*All at once.* One volume in the cloth and three in the tub make four. They agree, you press, and one of the four stays. So a quarter of the soap stays.

*In three parts.* One volume in the cloth and one in the tub: a half stays. Do it three times, and $\frac12\times\frac12\times\frac12 = 12.5$ percent stays.

*And the third way?* Look at the water of the last part. It has gone over a shirt that was nearly clean, and it is nearly clean itself. You pour it away. That is the same mistake as the leftovers in the pots.

So stand three tubs in a row and let many shirts come, one after the other. Each shirt goes from the first tub to the third. The water goes the other way: clean water comes into the third tub, then it goes to the second, then to the first (@fig:eqs-buckets-against-the-shirt). The cleanest water meets the cleanest shirt. We say that shirt and water go in *counter-flow*.

::: figure fig:eqs-buckets-against-the-shirt {fig=t2-08-buckets-against-the-shirt width=1}
Three tubs. The shirts go to the right and the water goes to the left. The numbers are the soap in each volume, in percent of what the dirty shirt brings. In each tub shirt and water agree. Computed.
:::

::: theorem thm:eqs-counter-wash (Washing in counter-flow) {lean="none: balances of a model, summed by hand"}
In a row of $n$ stages let each shirt carry one volume of liquid, and let $r$ volumes of clean water come for each shirt from the other end. When the row has run for a long time, the share of the soap that leaves with the shirt is
$$ \frac{1}{1 + r + r^2 + \dots + r^n} . $$ {#eq:eqs-counter-wash}
:::

::: derivation der:eqs-counter-wash (Drops that grow by a factor) {for=thm:eqs-counter-wash lean="none: the steps are balances of a model"}
1. Number the tubs from the dirty end. Let $c_i$ be the soap in one volume that leaves tub $i$, in the cloth and in the water alike. The dirty shirt brings $c_0$.
2. Balance of tub $i$: the shirt brings $c_{i-1}$ and the water brings $r\,c_{i+1}$. Out go $c_i$ with the shirt and $r\,c_i$ with the water. So $c_{i-1} - c_i = r\,(c_i - c_{i+1})$.
3. In words: *each drop is $r$ times as large as the drop behind it.*
4. The last water is clean, so $c_{n+1} = 0$, and the last drop is $c_n$ itself. The drops before it are $r\,c_n$, $r^2c_n$, and so on up to $r^nc_n$.
5. All drops together lead from $c_0$ to zero: $c_0 = c_n\,(1 + r + \dots + r^n)$. Divide.
:::

::: example ex:eqs-buckets (One amount of water, three orders)
Three volumes of water for one volume that stays in the cloth. How much of the soap stays?

- *At once:* $1/(1 + 3) = 25$ percent.
- *In three parts:* $1/(1 + 1)^3 = 12.5$ percent.
- *In three tubs in counter-flow:* $1/(1 + 3 + 9 + 27) = 1/40 = 2.5$ percent.

*Look back.* The third way is five times better than the second with the same water and the same number of tubs. It has two conditions. There must be many shirts, one behind the other, and somebody must carry the water from tub to tub. For a single shirt the second way is the best that you can do.
:::

::: figure fig:eqs-wash-curves {fig=t2-08-wash-curves width=1}
What stays, for one to five stages and three volumes of water for each shirt. Each step of the scale upward is a factor of ten. In parts, the points come to rest near 5 percent. In counter-flow they fall and fall. Computed.
:::

The points for "in parts" stop at a limit (@fig:eqs-wash-curves). However many parts you make out of three volumes, never less than 5.0 percent stays. The counter-flow has no such limit as long as $r$ is larger than 1.

Now you see the bucket and the column as one. The reflux at the top of a column is the clean water, and it meets the vapour that is nearly clean.

## Two liquids that do not mix {#sec:eqs-two-liquids}

Shake a watery liquid with an oily one, and a dissolved substance goes over until both agree. Then let them settle. That is a stage, too (@fig:eqs-two-liquids-a-stage). Volume F2 did it with a dye in a kitchen (@def:dis-extraction), and it found that many small portions take out more than one large portion (@law:dis-many-portions). You have now met the same law with a shirt. Only the liking for one of the two liquids is new: here they do not agree on the *same* concentration, but on a fixed *ratio*.

::: figure fig:eqs-two-liquids-a-stage {fig=t2-08-two-liquids-a-stage width=1}
Before, during and after. The dots are the dissolved substance. While you shake, the drops are small and the ways are short. After settling there are two streams that agree.
:::

A plant puts such stages in a row, too, and it lets the two liquids go in counter-flow. Chapter 10 does this with a gas and a liquid, and Chapter 11 washes a cake of crystals.

## What is a stage, and what is only like one? {#sec:eqs-plates}

::: note {for=everyone}
**A plate is a length, a stage is a place.** Paper with a colour spot, or a tube with a gas in it, also takes mixtures apart. Chemists say that such a column has "a thousand plates". But if you cut the tube open, you find none. Nothing in it waits until two streams agree.

What the word means there is this. One asks: *how many stages would do the same work?* Then one divides the length of the tube by this number and gets the length of one plate (@fig:eqs-plate-of-a-chromatogram). It is a way of speaking about how much a spot spreads. In the tower of this chapter you can put your hand on a tray and count the trays.
:::

::: figure fig:eqs-plate-of-a-chromatogram {fig=t2-08-plate-of-a-chromatogram width=1}
On the left a tower with trays: each tray is a thing. On the right a tube without any floor: the lines are drawn by the one who computes.
:::

A packed column, full of rings or saddles, stands between the two. It has no floors, and vapour and liquid never part in it. Chapter 9 gives it a number of stages all the same, and Chapter 10 has a better way to count.

::: check chk:the-same-stage-elsewhere
1. You have two volumes of water for each shirt. What stays after one wash, after two washes in two parts, and after two tubs in counter-flow?
2. Why does the counter-flow not help with a single shirt?
3. In @fig:eqs-buckets-against-the-shirt, which stream leaves the first tub, and how soapy is it?
4. A tube of 30 m has 100 000 plates. How long is one plate? Can you see it?
:::
