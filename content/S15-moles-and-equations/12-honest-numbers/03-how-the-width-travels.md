---
title: How the width travels
---

**One step further.** You can leave out this section and still read the rest of the volume. It asks what happens to the widths when you do a sum with them. In the end you know where to spend your money when you want a better result.

## Subtract, and the widths add {#sec:sig-difference}

The cup stands on a scale with steps of 0.1 g. Before the bubbles it shows 118.4 g, and after them 115.8 g. The loss is 2.6 g. How wide is it?

Think of the worst case. The first mass can be 118.45 g, and the second one 115.75 g. Then the loss is 2.7 g. Or the first is 118.35 g and the second is 115.85 g, and the loss is 2.5 g. So it is 2.6 g, give or take 0.1 g.

::: figure fig:sig-difference-adds-widths {fig=s15-12-difference-adds-widths width=1}
Two readings with their half steps, and the longest and the shortest difference between them.
:::

You subtract the numbers, but you add the widths. A width never helps to make another one smaller.

This has a sharp consequence. The masses of the two readings are large, and their difference is small. The width does not care. Imagine that somebody wants to weigh a captain in this way: weigh the ship with him, weigh it without him, and subtract.

::: figure fig:sig-small-difference-of-large {fig=s15-12-small-difference-of-large width=1}
A ship of 20,000 tonnes and a captain of 80 kg. Say that a scale for ships is good to one part in a thousand. Then its half width is 20 tonnes, and the captain is lost in it. The numbers are invented.
:::

::: example ex:sig-small-difference (Half a percent of what?)
A reader uses a kitchen scale with steps of 1 g. The cup has 118 g before the bubbles and 115 g after them. The reader writes: "The scale is good to 0.5 g in 118 g. That is less than 0.5 percent. So my loss of 3 g is good to 0.5 percent too." Where is the mistake?

**In words.** The percent belongs to the mass on the scale. The loss is a new number, and it needs its own percent.

**The widths.** Each reading has a half width of 0.5 g. The loss has 0.5 g + 0.5 g = 1 g.

**In percent.** 1 g of 3 g is 33 percent, and not 0.5 percent.

**Check by estimate.** The loss is about 40 times smaller than the cup. So its percent must be much larger than that of the cup.
:::

## Divide, and the percents add {#sec:sig-percents}

When you multiply or divide, grams and millilitres meet, and you cannot add 0.05 g to 0.05 mL. But you can add percents.

Take the piece of metal from @ex:sig-density again. The 24.0 g have a half width of 0.05 g, and this is 0.2 percent. The 8.9 mL come from two readings of the cylinder, with 0.05 mL for each. So they have a half width of 0.1 mL, and this is 1.1 percent. In the worst case the mass is too large and the volume is too small. Then the density is too large by both, 1.3 percent together.

::: figure fig:sig-percents-add {fig=s15-12-percents-add width=1}
The bars of doubt of the mass and of the volume, laid end to end. The volume gives most of the length.
:::

::: law law:sig-widths (The worst case) {lean="none: a rule of thumb for small widths; Volume F3 has the full rule and its reasons"}
1. *Add or subtract:* the half widths add.
2. *Multiply or divide:* the half widths in percent add. This holds well for widths of a few percent.
3. A counted number has the width zero.

The rule gives the *worst case*. It takes all widths as if they pushed to the same side. This is rare, and the result is mostly better than the rule says.
:::

::: example ex:sig-one-drop (One drop, or a hundred)
A drop of water falls into a cup on a pocket scale with steps of 0.01 g. The scale shows 0.05 g. Then a hundred drops fall, and it shows 5.00 g. What do you know about one drop?

**In words.** The empty cup and the full cup are two readings, so the half width is 0.01 g, for one drop and for a hundred. Divide by the number of drops, and the width is shared like the mass.

**One drop.** 0.05 g ± 0.01 g. This is give or take 20 percent.

**A hundred drops.** 5.00 g ± 0.01 g. For one drop it is 0.0500 g ± 0.0001 g, or 0.2 percent.

**Check by estimate.** The hundred is counted and has no width. So the percent of one drop is the percent of all, and it is a hundred times smaller than before.
:::

This is the trick of Chapter 1 once more. There you counted by weighing. Here you weigh by counting. In @lab:sig-hundred-drops you do it yourself.

::: example ex:sig-burette (A glass tube with a tap)
In the titration of Chapter 11 a glass tube with a tap, the burette, gives out 20 mL. Its marks are 0.1 mL apart. How good is the volume?

**In words.** You read the tube at the start and at the end. Each reading has half a step, and the two add.

**The width.** 0.05 mL + 0.05 mL = 0.1 mL. In 20 mL this is 0.5 percent.

**And with 2 mL?** The width is still 0.1 mL, and now it is 5 percent. So chemists plan a titration in such a way that much of the tube is used.
:::

## Which step hurts? {#sec:sig-which-step-hurts}

Now back to your list with the numbers 1 to 5. Each thing in the list has a width. Which one is the longest bar?

::: figure fig:sig-which-step-hurts {fig=s15-12-which-step-hurts width=1 interactive=which-step-hurts}
The doubt of the grams of gas that you foretell. In the middle bar the calculator got more digits, and in the lowest bar the scale got finer steps.
:::

- **The scale** has 0.05 g in 5.0 g. This is 1 percent, and nearly all of the bar.
- **The molar masses** have about 0.01 percent each. You can hardly see them in the picture.
- **The jug** gives nothing to this sum. With 100 mL of vinegar there is acid left over, and also with 75 mL. The soda runs out, and only the soda counts.
- **The clock** is not in the sum at all. It matters in the lab, because gas needs time to leave.
- **The calculator** has a width of less than a billionth.

So the scale gets the 1. A better calculator would change nothing, and a scale with steps of 0.01 g makes the doubt about nine times smaller. Always begin with the longest bar.

## The thing that was not in the list {#sec:sig-budget}

The prediction is good to 1 percent. The loss on a pocket scale is good to 0.4 percent. And still the cup of a careful reader can lose 2.4 g. Why?

@fig:sig-budget-of-the-milestone puts all that we know into one picture. Chapter 6 has met these things one by one.

::: figure fig:sig-budget-of-the-milestone {fig=s15-12-budget-of-the-milestone width=1}
What can move the loss of the cup, in grams. Bars to the left make the loss smaller, and bars to the right make it larger. The vapour has no number here, because the blank cup measures it.
:::

- **The two readings:** 0.01 g to each side.
- **Gas in the liquid:** up to 0.15 g stays in 100 mL, because water holds some of the gas [@ligerbelair2021].
- **Gas over the liquid:** up to 0.24 g, when 400 mL of the gas lie in the cup in place of air.
- **Water that evaporates:** this makes the loss larger. The blank cup shows how much.

The two bars of gas are the longest ones, and together they can take 15 percent. They were not in the list of five. No display shows them, and no rule for digits finds them. You find them when you think about the cup. This is why the milestone page asks for a low, wide cup, a slow swirl and a wait of ten minutes. It does not ask for a more expensive scale.

These two are not a "give or take". They push to one side only. A finer scale does not make them smaller, and neither do ten more cups.

## How bad is the worst case? {#sec:sig-worst-case}

Two readings, each wrong by up to 0.005 g. The worst case for the loss is 0.01 g. How often does it come?

::: figure fig:sig-worst-case-or-likely {fig=s15-12-worst-case-or-likely width=1}
Eleven errors for the first reading and eleven for the second one make 121 pairs. Each column counts the pairs with one result. The edge of the worst case is reached by 2 pairs of the 121.
:::

Cut the half step into thousandths of a gram: −5, −4 and so on up to +5. That gives 11 errors for each reading and 121 pairs. Only one pair gives +10, and one gives −10. But 91 of the 121 pairs lie between −5 and +5. So three times out of four the loss is off by no more than half of the worst case.

That is why chemists use a finer rule when much depends on the number. Volume F3 has it in Chapter 6. The rule of this chapter promises too little, and never too much, as long as you have found all the bars.

::: check chk:how-the-width-travels
1. @fig:sig-check-travel has three sums with half widths. What is the half width of each result?
2. Somebody has 200 equal screws and a kitchen scale with steps of 1 g. How can one find the mass of a single screw to about 0.01 g?
3. For a concentration you divide moles by litres. The moles are good to 0.5 percent, and the volume is good to 4 percent. Which tool should get better first?
:::

::: figure fig:sig-check-travel {fig=s15-12-check-travel width=0.95}
Three sums for the first question.
:::
