---
title: Adding water
---

The soup is too salty, so you add water. It tastes better now. But where did the salt go?

Nowhere. The pot has as much salt as before. It only has more room.

## The same dots in a larger glass {#sec:mlr-same-dots}

@fig:mlr-pour-and-keep shows a glass three times. Each time there is more water in it. Count the dots.

::: figure fig:mlr-pour-and-keep {fig=s15-09-pour-and-keep width=1 interactive=pour-and-keep}
You add water, and the 24 dots stay 24. The small window always has the same size, and it holds fewer and fewer of them. On the web you pour the water yourself.
:::

Two questions look alike, but they have two answers. *How many dots are in the glass?* The number is 24 each time. *How crowded is it?* It is less crowded each time. The first question asks for $n$, and the second one asks for $c$.

::: figure fig:mlr-same-moles {fig=s15-09-same-moles width=1}
Before and after. The moles are equal, the volume is five times as large, and the concentration is a fifth.
:::

From $c = n/V$ you get $n = cV$. Use this once before the water comes, and once after.

::: law law:mlr-dilution (The moles stay) {lean="none: it says that no particle leaves the glass and none is added, with nothing to prove"}
When you add only water, the moles of the dissolved thing are the same before and after. Books call this *dilution*.
:::

$$ c_0 V_0 = c V $$ {#eq:mlr-dilution}

The small zero means "before the water came". On the left are the moles before, and on the right are the moles after. If you forget the formula, say the sentence. It is easier to remember, and it tells you when the formula is wrong.

::: example ex:mlr-dilute (From strong to weak)
You have 20 mL of a solution with 0.50 mol/L. You fill it up with water to 100 mL. What is the new concentration?

*Guess.* The volume becomes five times as large.

*In words.* Moles before: $0.020\ \text{L} \times 0.50\ \text{mol/L} = 0.010$ mol. Moles after: 0.010 mol, too. Now they are in 0.100 L:
$$ c = \frac{\qty{0.010}{}\ \text{mol}}{\qty{0.100}{}\ \text{L}} = \qty{0.10}{}\ \text{mol/L}. $$

*Look back.* Five times the room, a fifth of the crowd. $0.50/5 = 0.10$. It fits.
:::

::: figure fig:mlr-dilute-by-five {fig=s15-09-dilute-by-five width=1}
Fill up from 20 mL to 100 mL. The dots spread, and none is lost.
:::

## Fill up, or add? {#sec:mlr-fill-or-add}

Two sentences sound nearly the same. "Fill up *to* 80 mL" and "add 80 mL" are two different orders. @fig:mlr-add-water-or-fill-up shows both. You begin with 20 mL each time. In the first glass you end with 80 mL, so the volume is 4 times as large. In the second glass you end with about 100 mL, so it is 5 times as large.

::: figure fig:mlr-add-water-or-fill-up {fig=s15-09-add-water-or-fill-up width=1}
Two orders and two results, from the same 20 mL. Always ask for the volume at the end.
:::

Here "strong" only means that much is in each litre. For acids chemists use the word in another sense, so in a report they write "concentrated" and "dilute".

We said "about 100 mL". When you mix a weak solution with water, the volumes nearly add up. For strong solutions they do not always add up. That is one more reason to fill up to a mark.

## Ten times, and ten times again {#sec:mlr-ten-times}

Take 1 mL of a solution and fill it up to 10 mL. The concentration is a tenth. Take 1 mL of the new solution and do the same again. Now it is a hundredth. Each step puts one more zero into the number.

::: figure fig:mlr-ten-times-each-step {fig=s15-09-ten-times-each-step width=1}
Six steps, and each cup has a tenth of the cup before it. After six steps the concentration is a millionth.
:::

With six small cups you come from 1 to one millionth. Nobody could weigh the same small amount on a kitchen scale. This is how laboratories make weak solutions. In the lab at the end of this chapter you do it with a red colour, and your eye is the judge.

::: check chk:adding-water
1. @fig:mlr-check-dilution shows windows of the same size from four glasses. One glass was made from glass A by adding the same volume of water. Which one is it?
2. You have 10 mL with 0.30 mol/L. To which volume do you fill it up to get 0.050 mol/L?
3. Salt water stands in the sun, and half of the water dries up. No salt falls out. What happens to $n$, to $V$ and to $c$?
4. Somebody takes 50 mL with 0.10 mol/L, adds a gram of salt *and* 50 mL of water, and writes $c = 0.050$ mol/L. Which sentence did they forget?
:::

::: figure fig:mlr-check-dilution {fig=s15-09-check-dilution width=1}
For question 1. Each window shows the same small volume. The dots are the dissolved particles.
:::
