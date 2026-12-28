---
title: Which Number Matters?
---

You have a result, 4.26 kg. Now the best part begins, and many reports leave it out. How much of this number would change if you had made a mistake? And in which place would a mistake hurt?

## One change at a time {#sec:lca-one-at-a-time}

Take the account of the shirt. Make one input 25 percent smaller, then 25 percent larger, and compute the sum each time. All other inputs stand still. Then put the input back and take the next one.

::: figure fig:lca-tornado {fig=t3-10-lca-tornado width=1 interactive=lca-tornado}
Six inputs of the shirt, one at a time, 25 percent down and up. The longest bar lies on top. On the screen you choose the size of the change.
:::

::: definition def:lca-sensitivity (Sensitivity analysis) {lean="none: a definition, with nothing to prove"}
A **sensitivity analysis** asks how much the result of an account moves when an input moves. In its simplest form one changes a single input and keeps all the others.
:::

The bars lie in order of length, and so the picture looks like a storm that stands on its point. People call it a tornado. One look is enough: if you have one free afternoon to make this account better, spend it on the cloth. Do not look for the exact distance of the lorry. With 500 or with 2000 km the sum is still 4.3 kg.

Why are the bars so different? The sum is made of pieces that are added. An input moves the result as much as the piece in which it sits. The factor of the cloth sits in 3.35 kg, so 25 percent of it are 0.84. The factor of the grid sits in the washes and in the dryer, in 0.82 kg together, so 25 percent of it are 0.21. You could have seen the order without a new computation, in @fig:lca-by-parts.

## Two at once {#sec:lca-two-at-once}

The simple form has a blind spot. Suppose the dryer takes twice as much as we thought. This adds 0.66 kg. Or suppose that the grid has twice our factor. This adds 0.82 kg. And if both are true? The sum of the two would be 1.49 kg. But the real answer is 2.15 kg. The new kilowatt hours of the dryer now meet the new factor, and two times two is four.

This happens whenever two inputs are *multiplied*. So change the two largest inputs together at least once, if they stand in the same product. The cloth and the grid are only added in our account, and there one at a time is enough.

## Long bar, or badly known? {#sec:lca-lever}

A change of 25 percent for each input is a rough tool. The mass of the shirt is known to one percent, from any kitchen scale. The factor of the cloth comes from one old study, and it could be wrong by half. An input deserves your time when two things come together. It must be *large*, and it must be *badly known*.

How well do we know our own inputs? The washing machines and dryers of real homes were measured in the United Kingdom: 0.54 kWh for a wash and 1.41 kWh for a turn of the dryer, on average. The labels of the same machines had promised 1.07 and 3.60 kWh [@hes2014]. The survey gives two reasons. The labels are for a full machine, and in life it is seldom full. And the label of a washing machine is for 60 °C, while most washes ran at 40 °C or less. The makers' own papers give 1.4 to 2.1 kWh for a full load in a dryer with a heat pump, and 4.5 to 5.5 kWh in one that heats with a wire [@nea2024]. These are promises too, and nobody measured them in a home. So the 0.50 kWh for a kilogram in our account can be too large by a factor of two or more, and too small by about a third.

## A hill in place of a point {#sec:lca-hill}

Let us be honest and give each input a range. For the cloth we allow 0.7 to 1.6 times its factor, for the wash 0.07 to 0.14 kWh, and for the dryer 0.20 to 0.65 kWh for each kilogram. The share of washes that end in the dryer may be anything from none to all. The grid may have 0.13 to 0.25 kg. These ranges are our choice too. Now a computer draws one number from each range, computes the sum, and does this a thousand times.

::: figure fig:lca-range {fig=t3-10-range-not-a-point width=1}
A thousand accounts of one shirt, simulated. Each has other inputs from our ranges. Nine of ten lie in the dark part.
:::

Nine of ten sums lie between 3.0 and 5.8 kg, and the middle is 4.4. So what do we know? "About four kilograms, and hardly less than three or more than six." That is one good digit. Whoever prints 4.26 for a reader without these words prints two digits of noise. We go on writing 4.26 in this chapter only so that you can follow the sums.

But do not become a sceptic too fast. The two brothers did not ask how much a shirt counts. They asked *what differs* between the line and the dryer. The cloth is the same for both. If its factor is wrong, it is wrong for both of them, and in the difference it falls out. What stays is the dryer, 0.66 kg on this grid. Whatever our ranges say, the dryer adds something and the line adds nothing. So a comparison can be sure when both numbers are not. It works only when the two accounts share their inputs, and that is a strong reason to make both of them yourself, with one table.

## Two accounts of one shirt {#sec:lca-two-shirts}

::: example ex:lca-two-shirts (Who is right about the shirt?)
Three accounts, each about one cotton shirt.

| Account | From where to where | kg CO₂e |
| ------------------------------- | ---------------------------------- | ---: |
| ours, factors of 2025 | field to shop | 3.35 |
| a study of 2021, a shirt of 154 g [@schmutz2021] | field to finished shirt | 3.0 |
| the same study | with 44 washes, dried in the air, electricity of Switzerland | 3.7 |
| a study of 2026, usual factories [@feichtinger2026] | making only | 5.5 to 7.1 |

The last number is nearly twice as large as the first. Who made a mistake?

*Do not answer yet.* Ask first what differs. The study of 2021 is open, and its numbers stand in it for everybody. Of the study of 2026 we read only the abstract, so for it we can only ask.

*Is it the same thing?* Our shirt weighs 150 g and theirs 154. We do not know the mass in the study of 2026. A shirt of 250 g would explain a good part of the gap.

*Is it the same line?* Ours stops at the shop. The study of 2021 has the way to the shop as a step of its own, and it is less than 5 percent.

*Is it the same grid?* A mill that spins with electricity from coal counts more than a mill with water power. The study of 2026 compares places, and for factories with nearly no handwork it finds 1.5 to 3.8 kg.

*Is it the same year and the same table?* Our factor for clothes is an old one.

*Look back.* Nobody has to be wrong. The range of the studies is a fact about shirts too: some are made with 2 kg and some with 7. "How much does a T-shirt count?" has no answer. "How much does *this* one count, from this mill?" has one, and for most shirts nobody can look it up.
:::

The study of 2021 also asked what the owner can do. With the same shirt they let it go to the bin after 11 washes, not 44. For the same service, one then needs four shirts in place of one, and the climate sum rose by 261 percent. The dryer added 8 percent [@schmutz2021]. This is another shirt, another country and another team. The order of the levers is the one that you found with a pencil.

## No meter anywhere {#sec:lca-no-meter}

::: remark rem:lca-model-not-meter (The result is modelled)
A mass is *measured*, and a scale shows it to everybody who looks. An atom economy is *computed* from an equation, and everybody finds the same. The result of a life cycle assessment is *modelled*. It follows from a service, a line, a table and a set of factors that somebody chose, and other choices give another number. So it never stands without them. Two results may only be compared when they have the same unit, the same line and the same factors.
:::

Is it then worth nothing? The opposite is true. A map is not the land either, and nobody would like to walk through a strange town without one. An account shows you where the large pieces lie. It keeps you from worrying about the lorry for years while the cloth goes into the bin after one summer. Only do not measure with the map.

::: figure fig:lca-check-lever {fig=t3-10-check-find-the-lever width=1}
Four inputs of an invented product, with the kilograms that hang on each and how well each one is known.
:::

::: check chk:lca-lever (Check yourself)
1. You may measure *one* of the four inputs in @fig:lca-check-lever better. Which one do you take, and why not P?
2. Give the sum with a rough range, if all four could be wrong in the same direction.
3. A rival product has a sum of 9.0 kg. Could it be better? What would you do before you print an answer?
:::
