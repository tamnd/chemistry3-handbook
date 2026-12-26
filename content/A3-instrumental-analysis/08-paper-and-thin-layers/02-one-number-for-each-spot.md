---
title: A Number for a Spot
---

A share of time is a fine idea, but you hold a wet strip in your hand. How do you get a number from it, and how much is the number worth?

## Three pencil lines and a ruler {#sec:ppr-ruler}

::: figure fig:ppr-ruler {fig=a3-08-measure-a-strip width=1}
Three ways to measure: from the start line to the middle of each spot, and from the start line to the front.
:::

You need the start line, the front, and the middle of the spot. Then $R_\mathrm{f} = d_\mathrm{s}/d_\mathrm{f}$ (@eq:tlc-retention-factor). The start line is easy, for you drew it. The front is a wet edge that dries. And the middle of a spot is a matter of opinion.

Give each of the two lengths an error of 1 mm. You may do better on a good day, and you will do worse with a long spot. What does this do to the result? For a quotient, the *relative* errors add as squares (@sec:sca-squares-add), so
$$ u(R_\mathrm{f}) = R_\mathrm{f}\,\sqrt{\left(\frac{u}{d_\mathrm{s}}\right)^{2} + \left(\frac{u}{d_\mathrm{f}}\right)^{2}} . $$ {#eq:ppr-rf-error}

::: example ex:ppr-two-spots (Two spots with their errors)
*Two spots stand at 24 mm and 48 mm, and the front at 60 mm. Each length is good to 1 mm. How large are the two values of $R_\mathrm{f}$?*

*Solution.* The first one is $24/60 = 0.400$. Its error is $0.400\sqrt{(1/24)^2 + (1/60)^2} = 0.018$. The second one is 0.800, with $0.800\sqrt{(1/48)^2 + (1/60)^2} = 0.021$. So we write $0.400 \pm 0.018$ and $0.800 \pm 0.021$.

*Check.* The error of the spot by itself would give $1/60 = 0.017$ in both cases. The front adds a little, and it adds more for the spot that stands near to it.
:::

Three digits after the point would be two too many here. The second digit is already a guess.

Would a longer strip help? Yes. With a front at 120 mm the same ruler gives half the error. But the front slows down as it climbs, and twice the way takes about four times as long (@exr:ppr-slow-front). A good number costs an afternoon.

## Three strips instead of one {#sec:ppr-three-strips}

A ruler knows nothing about paper. So one does what you learned in Chapter 2, and measures three strips instead of one.

::: figure fig:ppr-bars {fig=a3-08-rf-with-error width=1}
Two spots from three strips each, a model. The thin bars are the errors of the ruler, and the grey bands show the scatter of the three strips.
:::

The three values of the lower spot in @fig:ppr-bars are 0.41, 0.38 and 0.43. Their mean is 0.41 and their standard deviation 0.025. The ruler promised 0.018. So something else moves the spot, and it is about as large as the error of the ruler. What could it be?

::: figure fig:ppr-late {fig=a3-08-front-too-high width=1}
The same strip with two marks for the front. The dashed one was made too late.
:::

*The late mark.* The strip comes out of the water, you look for a pencil, and meanwhile the wet edge has crept on (@fig:ppr-late).

::: example ex:ppr-front-counts (A front that is read too high)
*The front was at 60 mm, but the mark stands at 63 mm. What happens to a value of 0.400?*

*Solution.* The spot has nearly stopped, so you compute $24/63 = 0.381$.

*Check.* Each value of this strip shrinks by the same factor, $60/63 = 0.952$. So 0.800 becomes 0.762. The *ratio* of the two spots is 2 before and after. An error of the front hits all spots of a strip together, and you can see it when a known colour is on each strip.
:::

::: figure fig:ppr-lid {fig=a3-08-lid-on-lid-off width=1}
Two strips in their cups. Without a lid water leaves the strip on the way.
:::

*The missing lid.* In the open cup of @fig:ppr-lid, water evaporates from the strip all the time. New water must climb past the spots to replace it. So the spots are carried on, while the front hardly gains. We put this into a small model: a front that needs 15 minutes for 60 mm, and a strip that loses 3 percent of its water per minute. In this model the values 0.40 and 0.80 become 0.49 and 0.86, and the run takes 20 minutes. A lid of card costs nothing.

*The rest.* The paper is not the same everywhere, the drop was larger, the room was warmer. You met a list like this in F2, together with its cure: put what you want to compare on the *same* strip (@law:tlc-same-day).

## When are two spots different? {#sec:ppr-different}

Your friend measures the same strips and gets 0.44 where you have 0.40. Is one of you wrong?

::: example ex:ppr-friend (Two people, two values)
*You and a friend each measure with a standard deviation of 0.02. How far apart may your two values be, before you should worry?*

*Solution.* Errors of a difference add as squares, so the difference has the standard deviation $\sqrt{2} \times 0.02 = 0.028$. In 95 of 100 cases it is smaller than 1.96 times this, which is 0.055. The two values 0.40 and 0.44 differ by 0.04. That means nothing.

*Check.* With 0.01 for each of you the border is 0.028, and with 0.03 it is 0.083. The better you measure, the smaller the difference that you may take seriously.
:::

::: figure fig:ppr-same {fig=a3-08-same-or-not width=1}
How often two honest people differ by how much, when each has a standard deviation of 0.02. A difference in the grey part of the hill says nothing.
:::

Now ask the more interesting question. Two spots on one plate stand at different heights, farther apart than @fig:ppr-same allows. Then they are two substances. And two spots at the same height? Then you have *not found a difference*. Two people who sit equally long on benches need not be twins.

So a separation can say "these two are different" with a good conscience. It can never say "these two are the same" without help. Help comes from a second liquid, as you will see in Section 8.4, or from an instrument that asks another question, such as the one in Chapter 10.

::: figure fig:ppr-check-same {fig=a3-08-check-same-spot width=1}
Three pairs of values, for @chk:ppr-same.
:::

::: check chk:ppr-same
1. For each pair in @fig:ppr-check-same, compute the border as in @ex:ppr-friend. Which pair shows a real difference?
2. A spot stands at 6 mm and the front at 60 mm. Give $R_\mathrm{f}$ with its error. How large is the error in percent of the value?
3. Which spots have the largest relative error, the low ones or the high ones?
4. A friend reads the front too low by 3 mm on *all* strips. Will your repeats find this mistake? What will?
:::
