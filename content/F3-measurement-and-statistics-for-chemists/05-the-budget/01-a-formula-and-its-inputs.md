---
title: A formula and its inputs
---

Where can doubt get into a result? Only where a number gets in. So write down how the result was made, and look at each number in it. For the water in the cup that seems to be short work:
$$ \rho = \frac{m}{V}. $$

Two numbers go in, the mass and the volume. But neither of them fell from the sky. The mass comes from a display, and before that somebody had to press zero. The volume comes from five fills, each up to a line that somebody printed on plastic. Each of these numbers has a history, and the doubt sits there.

## A tree of causes {#sec:bud-tree}

Draw it as a tree, as in @fig:bud-input-tree. The result is the trunk. The branches are the inputs of the formula. The twigs are the things that can make an input wrong. Go along each branch and ask one question at each twig: could this have been different without my noticing?

::: figure fig:bud-input-tree {fig=f3-05-input-tree width=1 interactive=input-tree}
All that can move the density of the water in the cup. The trunk is the result, and the branches are the inputs. Nobody measured the temperature, and it is a branch all the same.
:::

- **The mass.** Is the zero right? What does the scale show for a real 50 g? How much hides behind the last digit? How much does the air hold up?
- **The volume.** Is the line at 10 mL in the right place? Did you stop at the line each time? Was there a bubble under the plunger?
- **The temperature.** It does not appear in the formula at all. But the 0.998 of the table belongs to water at 20 °C, and @def:val-measurand asks us to say which water we mean. Yours may have had 17 °C or 23 °C.

The last one is easy to forget, because no formula reminds you. Here is a way to find such inputs. Imagine that you give your report to a stranger in another town, who does the work again. What can be different there and still fit all that you wrote?

@fig:bud-three-views-density shows the same measurement from three sides. Each side has its own causes, and a tree should have twigs from all of them.

::: figure fig:bud-three-views-density {fig=f3-05-three-views-density width=1}
Three views of the same water. You see a syringe and a display. The particles of warm water are a little further apart than those of cold water (drawn far too strongly here). The symbols have a place for the scale, for the marks and for the temperature.
:::

## A place for what you did not know {#sec:bud-corrections}

Some twigs have a number that you can use. The air holds the water up, and we know by how much. So multiply by 1.00105.

What about the scale? It may show too much or too little, and you do not know which. You have no better value than its display. But if you leave it out of the formula, you will forget it. So put it in, with the factor 1. This looks like a joke, since multiplying by 1 changes nothing. It is meant in earnest: the *best value* of the factor is 1, and its doubt is not zero.

::: model mod:bud-inputs (A result and its inputs) {lean="none: a way to describe a measurement, with nothing to prove"}
Assume three things:

- The result is a formula of its inputs. Each effect that can change the result has a place in it.
- Each input has a best value and a standard uncertainty. An effect that you cannot correct is an input too. Its best value is 1 when it multiplies, and 0 when it adds.
- No input knows of another one. If one cause moves two of them, it gets a place of its own.

Then the best values give the result, and the uncertainties of the inputs give the uncertainty of the result.
:::

For the water in the cup, with the display $D$ and the volume $V$ by the marks, the formula becomes
<!-- chb:allow U003 the factors k have no unit -->
$$ \rho = \frac{D}{V}\; k_\mathrm{air}\, k_\mathrm{scale}\, k_\mathrm{step}\, k_\mathrm{marks}\, k_\mathrm{hand}\, k_\mathrm{temp}. $$ {#eq:bud-density}

The factor for the air is 1.00105, and the five others are 1:
$$ \rho = \frac{\qty{50.7}{g}}{\qty{50}{mL}} \times \qty{1.00105}{} = \qty{1.015}{g/mL}. $$

The number is the same as before. But now the formula has five open places, and each of them asks: how far from 1 could I be? The rest of this chapter answers this question five times and then puts the answers together.

And the doubt of the air? It has one too, because the air may be thinner or denser today. We know the factor to about 0.002 percent (@sec:tru-doubt-of-correction). You will see soon why nobody needs to write that down.

## What is inside "human error" {#sec:bud-human-error}

Many reports from school end with the sentence "The difference comes from human error." It sounds modest. But try to do something with it. Which part of the work would you repeat? How large was the error, and did it make the result too large or too small?

Open the box, as in @fig:bud-human-error-opened. There is always something else in it.

::: figure fig:bud-human-error-opened {fig=f3-05-human-error-opened width=0.95}
What may be hidden in "human error" when somebody fills a syringe of 10 mL. Each thing has a name, a size in percent of one fill, and a direction or none.
:::

Your syringe has a mark every 0.2 mL, and you read the line half a mark too high. That is 0.1 mL, or 1 percent of one fill. A bubble 5 mm wide sits under the plunger. It takes the place of 0.065 mL of water, 0.7 percent, and always in the same direction. One drop hangs at the tip and does not fall: 0.05 mL, 0.5 percent. Each of these has a name and a size, and for each you can think of a test or of a better way to work.

There is one more thing in the box. You lost count and gave only four fills. That is 20 percent of the whole, and it does not belong in a budget. It is a mistake in the sense of @def:val-error. A budget is a list of doubts about work that was done as described. The guide to uncertainty says the same about blunders: measures of uncertainty are not meant to account for them [@jcgm2008, 3.4.7]. Against a mistake you do the work again.

So here is a rule for your own reports. Do not write a cause without a size, and do not write a size without a cause. "Human error" has neither.

::: check chk:a-formula-and-its-inputs
1. You find the thickness of one sheet of paper from a pile of 100 sheets and a ruler. Write the formula and name three twigs.
2. You measure the boiling point of water with a good thermometer and get 98.3 °C. Which input is missing in the report?
3. Why does the formula of @eq:bud-density have a factor for the marks of the syringe, although we put in 1 for it?
4. Which of these belong in a budget: a scale that may show 1 percent too much; a number typed wrongly; the last digit of the display; a sample that was mixed up with another one?
:::
