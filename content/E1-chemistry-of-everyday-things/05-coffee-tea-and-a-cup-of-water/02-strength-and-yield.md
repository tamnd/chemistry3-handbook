---
title: Strength and yield
---

"The coffee is too weak," says the father, "so I will leave it on the powder longer." "No," says the daughter, "you need more powder." Both would make the cup stronger. Do they do the same thing?

They do not, and you need two numbers to see it. One is about the cup, the other is about the powder.

::: definition def:tea-strength (Strength) {lean="none: a definition, with nothing to prove"}
The strength of a coffee or a tea is the part of the drink that is not water:
$$ \text{strength} = \frac{\text{mass that is dissolved in the cup}}{\text{mass of the drink in the cup}}. $$ {#eq:tea-strength}
:::

::: definition def:tea-extraction-yield (Extraction yield) {lean="none: a definition, with nothing to prove"}
The **extraction yield** is the part of the dry coffee or tea that has come into the water:
$$ \text{yield} = \frac{\text{mass that is dissolved}}{\text{mass of the dry powder}}. $$ {#eq:tea-yield}
For a filter one counts what is in the cup.
:::

The same mass stands on top both times. Only the mass below the line is different. Strength asks what you drink, and yield asks what the powder gave.

## Three weighings {#sec:tea-weighings}

To know both numbers you need a scale and patience (@fig:tea-weighings). First the dry powder is weighed, then the drink. Then a small part of the drink is dried in a laboratory oven until only a brown crust is left, and the crust is weighed as well.

::: figure fig:tea-weighings {fig=e1-05-three-weighings width=1}
Three weighings: the dry powder, the drink, and what is left of 50 g of the drink when all water is gone. The numbers are those of @ex:tea-yield.
:::

::: example ex:tea-yield (From three weighings to two numbers)
Somebody makes filter coffee from 15.0 g of powder. The drink weighs 250 g. A sample of 50.0 g of it leaves a crust of 0.63 g.

**What is the strength?** The crust is what was dissolved in the sample:
$$ \frac{\qty{0.63}{g}}{\qty{50.0}{g}} = \qty{0.0126}{} = \qty{1.26}{%}. $$

**How much is dissolved in the whole cup?** $0.0126 \times \qty{250}{g} = \qty{3.15}{g}$.

**What is the yield?** $\qty{3.15}{g} / \qty{15.0}{g} = 0.21 = \qty{21}{%}$.

**Where is the rest?** In the filter: 11.85 g of the powder, and the water that it holds, about 2.5 g for each gram of coffee [@liang2021]. So about 285 g of water must go in for 250 g of drink.
:::

Look at the first number once more. A cup of good strong coffee is almost 99 percent water. This is why the water matters so much, and the next section is about it.

Nobody in a coffee shop waits for a crust. They put a drop on a small instrument that measures how much the drink bends light, and it bends light a little more for each gram that is dissolved.

## Two people, two knobs {#sec:tea-two-knobs}

Back to the father and the daughter. @fig:tea-plane has strength on one axis and yield on the other. Every cup in the world is a point in this plane.

::: figure fig:tea-plane {fig=e1-05-strength-and-yield width=1}
Four invented cups as points, each with 250 g of drink. A, B and D have the same yield and different masses of powder. A and C are made with the same powder, and C came off too early.
:::

More time moves a cup up and to the right, because the powder gives more. This works until it has nothing more to give, and then time does nothing. More powder with the same water moves the cup to the right only. The cups C and D are almost equally thin, and for two reasons: C had too little time, and D has too little powder. So the father can repair cup C and not cup A, and the daughter can make any cup stronger. She pays with more powder.

Is it true that more powder leaves the yield where it was? In a laboratory in California coffee stood in hot water until its strength did not change any more. They used up to 25 times as much water as coffee [@liang2021]. The strength fell from 4 percent to less than 1 percent, as anyone would expect. The yield is the surprise (@fig:tea-near-21).

::: figure fig:tea-near-21 {fig=e1-05-yield-stays-near-21 width=1}
The same coffee with little and with much water. The strength falls, and the yield stays near 20 percent. Computed from the strengths in [@liang2021].
:::

@fig:tea-near-21 has five of the brews, and each powder gave about a fifth of its mass. Over all their brews with at least 3 times as much water as coffee the mean was 20.7 percent. The authors explain it like this. What can dissolve is partly in the water and partly on the walls of the rooms, and it goes to and fro. At the end as much sits down in each second as goes off.

On the website you can turn the two knobs yourself (@fig:tea-planner).

::: figure fig:tea-planner {fig=e1-05-brew-planner width=1 interactive=brew-planner}
A pot of coffee on its powder, after a long wait. More coffee, or less water, moves the strength along the curve. The yield stays at 20.7 percent [@liang2021].
:::

## "Strong" means three things {#sec:tea-strong}

You now have one exact meaning of the word *strong*: much is dissolved. Somebody who says "strong" may also mean bitter and dark. Or the speaker means that the cup keeps you awake. @fig:tea-three-meanings has four cups and the three meanings.

::: figure fig:tea-three-meanings {fig=e1-05-strong-means-three-things width=1}
Three questions to four cups. Caffeine from [@efsacaffeine2015], and for the coffee without caffeine from [@fdacaffeine2024]. The taste is our own judgement and not a measurement.
:::

The espresso wins two of the three columns, the taste and the caffeine in each millilitre. In the third one, the caffeine of the whole serving, the large and mild filter coffee is ahead. The coffee without caffeine tastes as strong as its neighbour and has almost nothing of it. So the tongue cannot count caffeine. It is bitter, that is true, but many other molecules in the cup are bitter as well.

::: pitfall pit:tea-strong (The same word for two numbers)
A packet says "strong: 5 of 5". This is the maker's word for the taste of the roast. It says nothing about @eq:tea-strength, because the strength of your cup is decided by your spoon and your water. And it says nothing about caffeine.
:::

## Early and late {#sec:tea-early-late}

There is a rule that many people who love coffee will tell you: first the sour comes out, then the sweet, and the bitter last. So a cup that is taken off too early is sour, and one that is left too long is bitter.

Researchers in California caught drip coffee in portions, a new cup each 30 seconds, and let trained people taste each portion [@batali2020]. @fig:tea-early-late shows what they reported.

::: figure fig:tea-early-late {fig=e1-05-early-and-late width=1}
What people tasted in drip coffee that was caught in portions [@batali2020]. The early portions had more of everything, and so they were more sour and also more bitter.
:::

The first portions were more sour, and they were more bitter too. They were much stronger, so they had more of both. The late ones tasted sweeter and more like flowers, although nobody could have tasted the little sugar that was in them. So the rule of sour first and bitter last does not hold for this coffee. What remains of it is plain: the end of the filter gives you mostly water.

We read only the summary of that paper. It is one coffee and one machine, and another cup may behave differently.

::: check chk:strength-and-yield
1. Cup A: 10 g of powder, 2.0 g dissolved, 160 g of drink. Compute strength and yield.
2. Somebody adds water to a finished cup until it is twice as much. What happens to the strength, to the yield and to the caffeine in the cup?
3. A cup is strong and has a low yield. How was it made?
4. Which of the three meanings of *strong* can you find with a scale and an oven?
:::
