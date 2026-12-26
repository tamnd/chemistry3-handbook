---
title: Percent of what?
---

A baker says "38 percent of this bread is water". A scientist looks at the same loaf and says "it has 61 percent of water". Nobody has made a mistake. They mean two different wholes.

## Wet and dry {#sec:ucf-wet-and-dry}

The baker divides the water by the *whole loaf*. The scientist divides it by the *dry bread*, which is everything in the loaf that is no water. The first way is called *wet basis*, the second one *dry basis*.

::: example ex:ucf-wet-bread (One loaf, two numbers)
*The question.* A loaf weighs 1.000 kg, and 38 percent of it is water. How much water is there for each kilogram of dry bread?

*The parts.* The loaf has 0.380 kg of water and 0.620 kg of dry bread.

*The dry way.*
$$ \frac{\qty{0.380}{kg}}{\qty{0.620}{kg}} = \qty{0.613}{} $$
So there are 0.613 kg of water for each kilogram of dry bread, or "61 percent on a dry basis".

*Look back.* With the wet way you can never come to more than 100 percent. With the dry way you can: a slice of melon with 90 percent of water has 9 kg of it for each kilogram of dry melon. That is 900 percent. The 38 percent are our round number for a fresh loaf.
:::

::: figure fig:ucf-percent-of-what {fig=t1-02-percent-of-what width=1}
One loaf and two bars. The water is the same in both. The upper bar compares it with the whole loaf, the lower one with the dry bread.
:::

Why would anybody use the odd dry way? Because the dry bread *stays*. When the loaf dries on the shelf, its water goes and its whole mass shrinks, too. In the wet way both numbers of the fraction move at once. In the dry way only the water moves, and the number under the stroke stands still. That makes a sum easy, as you will see in @sec:ucf-what-stays.

If $w$ is the share of the water in the whole, then the water for each kilogram of dry substance is
$$ \frac{w}{1-w} . $$ {#eq:ucf-dry-basis}
Try it with $w = 0.38$ and you get the 0.613 again.

## A wet gas and a dry gas {#sec:ucf-wet-gas}

The same thing happens with gases, and there it is easier to miss. The gas in the chimney of a boiler has a lot of steam in it. Many instruments cannot stand water, so the gas is cooled and dried before it is measured. The instrument then sees a gas *without* its water, and all shares are larger.

::: figure fig:ucf-wet-and-dry-gas {fig=t1-02-wet-and-dry-gas width=1}
Sixty-two molecules of a chimney gas, and the same gas after its ten molecules of water are taken out. The two molecules of oxygen are still two.
:::

Count in @fig:ucf-wet-and-dry-gas. In the wet gas 2 of 62 molecules are oxygen, which is 3.2 percent. In the dry gas it is 2 of 52, which is 3.8 percent. No oxygen came in. A rule may say "at most 3.5 percent of oxygen". Is this boiler in order? You cannot say until you know which gas the rule means. In a report the small word "dry" beside a percentage is worth money.

## Parts in a million {#sec:ucf-ppm}

Percent means parts in a hundred. For something rare there is a finer unit, *ppm*, parts per million. One percent is 10,000 ppm.

::: figure fig:ucf-ppm-square {fig=t1-02-ppm-square width=1}
A square of a thousand times a thousand points has a million of them. One point is 1 ppm. The small window on the right shows one corner of it, much larger.
:::

Dry air has about 420 ppm of carbon dioxide [@nasaearthfacts2026]. Again you have to ask: parts of what, in a million of what? In a gas it is molecules in a million molecules. In water it is almost always mass: 1 mg in a kilogram of water is 1 ppm. A litre of water weighs about a kilogram, so 1 ppm in water is about 1 mg in a litre.

A small number of parts is not the same as "nothing". How much 1 ppm matters depends on the substance, and no unit can tell you that.

## When the sum is not a hundred {#sec:ucf-not-a-hundred}

You add the shares of a table, and you get 103. What now? Do not make the largest one smaller until it fits. First ask why. There are three usual reasons, and @fig:ucf-sum-is-not-hundred shows them.

::: figure fig:ucf-sum-is-not-hundred {fig=t1-02-sum-is-not-hundred width=1}
A label for a loaf, made for this book, and three reasons why the shares of a list do not add up to a hundred.
:::

- *Something is counted twice.* "Starch and sugar 44, of which sugar 3" is one number and a part of it. If you add both, the sugar is in your sum twice. On this label that is the whole fault: without it the sum is 100.
- *Two wholes stand in one list.* The water is a share of the whole loaf and the fat is a share of the dry part. Such numbers must not be added at all.
- *The numbers are rounded, or measured one by one.* Three equal parts are 33 percent each, and their sum is 99. The page of NASA with the numbers for air says it openly: they do not add up to exactly 100 [@nasaearthfacts2026]. A gap of this kind is small. It is honest, and you leave it as it is.

A fourth case is a sum *below* a hundred. Then something is there that nobody has named. This can be the most useful line in the table, and Chapter 3 makes a tool of it.

::: figure fig:ucf-check-wet-dry {fig=t1-02-check-wet-dry width=1}
For question 1 below. A load of grass before and after some days in the sun. The water is given as a share of the whole each time.
:::

::: check chk:ucf-percent-of-what
1. Look at the grass and the hay in @fig:ucf-check-wet-dry. How much dry grass was in the load on the first day? How much is in it at the end? What does the hay weigh?
2. A wood dealer sells wood "with 25 percent of water, dry basis". How much water is in 100 kg of this wood?
3. A gas has 5 percent of steam. Is the share of oxygen larger in the wet gas or in the dry one?
4. A list says: 60 percent of the workers come by bus, 30 percent by car, and 25 percent of those in cars share a car. The sum is 115. What is wrong?
:::
