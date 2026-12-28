---
title: How Much, for How Long
---

## A lion and a small dog {#sec:jdg-hazard}

A lion in a cage can kill. A small dog in the street can do little. Which one would you rather have on your way to school? Most people take the lion, if the cage is good.

::: figure fig:jdg-hazard {fig=e2-14-hazard-and-risk width=1}
What it *can* do goes up. How often you *meet* it goes to the right. The lion in its cage stands high and far to the left. The small dog on the road stands low and far to the right. Risk grows towards the upper right corner. A drawing without numbers.
:::

Two questions hide in the word "dangerous". What can this thing do? That is the hazard, and it belongs to the thing. How likely is it that it does this to *me*, here, in this year? That depends on the cage.

::: definition def:jdg-risk (Risk) {lean="none: a definition"}
A **risk** is a harm together with the chance that it happens, to a named group of people in a named time.
:::

So a risk without a group and a time is not finished. "The risk is one in 10,000" says nothing yet. One in 10,000 *people*? In a *year*, or in a whole life? For a life of 70 years the second is 70 times smaller for each year than the first.

This is also why a list of "dangerous substances" cannot tell you what to do. It is a list of lions. It does not say which cages are open.

## A glass becomes a number {#sec:jdg-dose}

For a substance in water the meeting has a number. It is called the *dose*: how much gets into a body, for each kilogram of this body, in a day.

$$ \text{daily dose} = \frac{\text{concentration} \times \text{water drunk in a day}}{\text{body mass}} $$ {#eq:jdg-dose}

::: figure fig:jdg-three-views {fig=e2-14-three-views-dose width=1}
Three views of one glass. What you see: clear water. The particles: among countless water molecules a few that carry arsenic, far more thinly spread than any drawing can show. The symbols: a concentration, a volume and a mass, and what follows.
:::

::: example ex:jdg-two-glasses (Two people at one table)
In Lower Linden a woman of 60 kg drinks 2 L of water in a day. Her son of 15 kg drinks 1 L. The water has 11 µg/L of arsenic. Who gets more?

A guess first. She drinks twice as much, so her dose is twice his?

The sum.
$$ \frac{11 \times 2}{60} = \qty{0.37}{}\ \text{µg}\ \text{for each kg in a day}, \qquad \frac{11 \times 1}{15} = \qty{0.73}{}\ \text{µg}\ \text{for each kg in a day}. $$

*What this means:* she swallows more, and he has the higher dose. Children drink more for each kilogram than adults do. A limit that is made for a grown man of 70 kg does not know this by itself. Somebody has to think of the child when the limit is made.
:::

::: figure fig:jdg-glasses {fig=e2-14-dose-from-a-glass width=1}
The two people of @ex:jdg-two-glasses. The drops show the arsenic of one day, one drop for each 2 µg: 22 µg in 2 L, and 11 µg in 1 L. The bars show the dose for each kilogram. Computed.
:::

The dose of one day is not the whole story. For arsenic the harm that people argue about comes after decades (@sec:hgm-people). A glass on a holiday and a glass each day for forty years have the same concentration and the same dose for that day. So the question "how much?" needs a second one: "for how long?" We say nothing here about your own water or your own health. If you have a question of that kind, the public health office of your town is the place to ask.

## Straight or bent? {#sec:jdg-line-or-slope}

Now comes the hardest question of the chapter, and it is a question of chemistry and biology. We know what happened to people with a *high* dose, because there were enough of them to count. What happens at a tenth of this dose? At a hundredth?

Take 11 µg/L again. EPA, the office for the environment in the United States, estimated the risk of water with 10 µg/L in 2001. The answer was between 0.6 and 3 cancers in 10,000 people, for a whole life [@epaarsenicrule2001]. To see so few cases among all the cancers that people get anyway, you would have to compare many millions of people for decades. Nobody has done this. Nobody can. The number was *calculated*, from people who drank water with several hundred micrograms in a litre.

To get from there to here you must draw a line through a region without points. And you have to choose its form.

::: figure fig:jdg-line-or-slope {fig=e2-14-line-or-slope width=1}
The same four points, invented, and three ways to go on to the left. Straight to zero: half the dose, half the harm. A flat piece first: below a certain dose the body repairs everything. Bent the other way: the first steps do the most. The points cannot choose. A dot is a point, a line is a model.
:::

- *Straight to zero.* If one molecule can start the harm in one cell, then half the molecules start half as many. People often take this line for substances that change the genes.
- *A flat piece first.* A body has repair and it has reserves. If the harm starts only when the repair cannot follow, there is a dose below which nothing happens.
- *Steep first.* At low doses each step can do *more* than the same step higher up. That sounds wrong, and in the next section you will see it measured.

::: figure fig:jdg-both-ends {fig=e2-14-both-ends-of-a-curve width=1}
Some substances have harm at both ends. Without salt no nerve works, and too much of it is bad as well. So for a substance that the body *needs*, "less is better" is wrong. Arsenic and lead are not on this list: no use of lead in the human body is known. A drawing without numbers.
:::

For arsenic the committee of 2001 did not know which line is the right one. So the office took the straight one and set the *goal* for drinking water at zero [@epaarsenicrule2001]. Remember this step. It is no measurement. It is a rule for the case that nobody knows, and @sec:jdg-precaution comes back to it.

::: check chk:jdg-dose
@fig:jdg-check-dose shows three people and three glasses.

1. Put the three in order by the dose.
2. The water of one of them has twice the concentration of the others. Does this person have the highest dose?
3. A friend says: "Give all three the same water, and they all have the same risk." Name two things that he leaves out.
:::

::: figure fig:jdg-check-dose {fig=e2-14-check-dose width=1}
For @chk:jdg-dose. Three people, their body mass, their water of one day, and what is in it. Invented.
:::
