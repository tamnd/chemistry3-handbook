---
title: Layers with holes
---

If each accident needs several faults at once, a plant can use this. It can put several things in the way of harm, one behind the other. How far does this help? And when does it only look like help?

## Five layers {#sec:rtk-five-layers}

::: figure fig:rtk-layers-with-holes {fig=t4-14-layers-with-holes width=1}
Five layers between a danger and a house. Each has holes. Harm gets through when one straight line finds a hole in every layer. The picture goes back to James Reason [@reason2000].
:::

You know such layers from the bench (@def:rsk-layers). Around a plant they have five names (@fig:rtk-layers-with-holes).

1. *Less in store.* What is not there cannot come out.
2. *Walls and pipes.* The vessel, its valves, the wall round the tank.
3. *Alarms and gauges.* Somebody or something sees that a number is wrong.
4. *People and rules.* A shift that is trained, rested and large enough, and a rule that asks before a change.
5. *A plan for the town.* A siren, a leaflet, a fire brigade that knows the place.

Go back to the four places. At Bhopal the third layer was not reliable, and the walls and pipes of the second had lost their helpers. At Flixborough the hole was in the fourth: a change without a check. At Seveso and in West the last layer was missing, and it is the one that people outside the fence can see.

No layer is perfect. A gauge drifts, a person gets tired, a siren is heard by nobody at three in the morning. This is why there are several.

## How much do four layers help? {#sec:rtk-four-layers}

::: example ex:rtk-layers (Four layers, one in ten)
*The question.* A plant has four layers. Each fails once in ten times when it is needed. How often does a danger get through all of them?

*The plan.* If the layers fail independently of each other, the chances are multiplied (@sec:cha-chance).

$$ P = \qty{0.1}{}\times\qty{0.1}{}\times\qty{0.1}{}\times\qty{0.1}{} = \qty{0.0001}{} . $$ {#eq:rtk-independent}

One danger in ten thousand gets through. Four poor layers make one good wall.

Now let there be a common cause. In 1 case of 100 one single event takes all four layers away, for instance a cut in the budget or a night without power. The other 99 cases are as before.

$$ P = \qty{0.01}{} + \qty{0.99}{}\times\qty{0.0001}{} = \qty{0.0101}{} . $$ {#eq:rtk-common}

*Look back.* One danger in a hundred gets through, and not one in ten thousand. The common cause is rare, and still it gives nearly the whole result. A fifth layer of the same kind would change almost nothing. *Layers help as much as they are different.*
:::

In real plants the layers are often not independent. At Bhopal five things were off, too small or out of order in the same night (@sec:rtk-five-off). Such a thing is hard to believe of five layers that fail by chance, each for itself. A firm that saves money, or a shift that is too small, touches all the layers at once. @fig:rtk-turn-the-layers lets you try this with numbers.

::: figure fig:rtk-turn-the-layers {fig=t4-14-turn-the-layers width=1 interactive=rtk-turn-the-layers}
One closed hole is enough to stop the line. In the moving figure 10,000 dangers meet the layers. Choose how many layers there are, how much each lets through, and how many dangers have one common cause.
:::

Set the common cause to zero and add layer after layer. The number that arrives falls by the same factor each time. Then give the common cause 1 percent. From now on new layers hardly help. What helps is another *kind* of layer: one that needs no power, no money each month, or nobody who is awake.

## The first layer is less {#sec:rtk-less}

Four of the five layers have to work on the day. The first one does not. A substance that is not there needs no alarm. So this layer comes first in every good plan (@fig:rtk-less-is-the-first-layer).

::: figure fig:rtk-less-is-the-first-layer {fig=t4-14-less-is-the-first-layer width=1}
Three ways to have less danger from the start: store less, store it further away, or use something else.
:::

The third way needs the most thought. Chlorine cleans drinking water, and as a gas it burns the lungs [@njchlorine2015]. A waterworks can use the solution of a salt of chlorine in its place. Then there is no tank with a gas in the middle of the town. The first way has a price. A plant that stores less needs more lorries, and lorries drive through the town. One of the problems puts numbers on this.

Which layer costs least? A leaflet and a tried siren cost less than any wall. That is no reason to do *only* this. The last layer does not stop the leak. It only stops people from walking into it.

## Ten quiet years {#sec:rtk-ten-quiet}

A manager says: "For ten years nothing has happened here. Our layers hold." Is this right? For one plant with a rare accident you cannot say much from ten years. For a whole industry you can at least compute.

::: proposition prop:rtk-rare-events (Quiet years) {lean="none: it is the law for rare events with the count zero, which Volume F1 proves"}
Let accidents come by chance, on average $\lambda$ in a year. No accident knows of the one before, and the mean does not change. Then the chance that $t$ years pass without one is

$$ P(\text{none in } t \text{ years}) = \mathrm{e}^{-\lambda t} . $$ {#eq:rtk-none}
:::

This is the law for rare events with the count zero (@eq:cha-poisson). In $t$ years you expect $\lambda t$ accidents, and the first bar of the law has the height $\mathrm{e}^{-\lambda t}$. A problem at the end of the chapter lets you find it without that law.

::: example ex:rtk-ten-quiet-years (Is the industry safer?)
*The question.* A study counted the large accidents with ammonium nitrate from 1916 to 2022. In 25 of them people died. The mean is about 0.23 a year, one in 4.4 years [@sin2026]. How likely are ten years without one, if nothing has changed?

*The plan.* Put the numbers into @eq:rtk-none.

$$ \mathrm{e}^{-\qty{0.23}{}\times10} = \mathrm{e}^{-\qty{2.3}{}} = \qty{0.10}{} . $$

So 1 in 10. This is the solution of the question from the beginning. For twenty years it is $\mathrm{e}^{-4.6} = 0.01$, 1 in 100.

*Another list.* The same study has 39 accidents when those without deaths are counted too. That is 0.36 a year, and ten quiet years have a chance of 2.6 percent.

*Look back.* Ten quiet years come about once in ten tries by luck. They are no proof of safety, and they are no proof against it. Twenty quiet years begin to say something. And the answer depends on what you count, so a claim about quiet years must say which list it uses.
:::

The study itself looked for a change over the hundred years and found no sign of one [@sin2026]. With so few accidents a small change could hide in the scatter.

::: example ex:rtk-years-with-none (Ten decades)
*The question.* With 0.23 deadly accidents a year, how many of ten decades should have none, one, two or three of them?

*The plan.* The mean for a decade is 2.3. The first bar of the law is $P(0) = \mathrm{e}^{-2.3} = 0.100$. Each next bar is the one before times $2.3/k$ (@der:cha-rare).

| Accidents in a decade | 0 | 1 | 2 | 3 | 4 or more |
| :------------------ | --: | --: | --: | --: | --: |
| chance | 0.100 | 0.231 | 0.265 | 0.203 | 0.201 |
| of ten decades | 1.0 | 2.3 | 2.7 | 2.0 | 2.0 |

*Look back.* One quiet decade in a century is what chance gives. So is a decade with four or more, and there you expect even two. A bad decade needs no special story, and neither does a good one. @lab:rtk-quiet-years puts a real list beside such a table.
:::

> **What the small law leaves out.** It says "by chance", and accidents have causes. How do the two go together? The causes are many, they are spread over hundreds of plants, and they do not know of each other. The sum of many such stories looks like chance. For *one* plant with a broken gauge the law says nothing. There you look at the gauge.

So a quiet time cannot tell you if the layers hold. What can? Look at the layers themselves. How many alarms were switched off last month? How old is the oldest hose? Who has done the test, and where is the sheet? These things happen each week, and one can count them long before an accident.

::: figure fig:rtk-check-which-layer {fig=t4-14-check-which-layer width=1}
For the check: five measures of an invented plant.
:::

::: check chk:layers-with-holes
1. Use @fig:rtk-check-which-layer. Which of the five layers does each measure belong to?
2. Three layers each fail once in twenty times, independently. How often does a danger get through?
3. Both the pump for the cooling and the siren run on the same power line. Why is this a hole in the count of layers?
4. A firm had one accident in every ten years. Now it has had none for ten. How likely is this by luck?
:::
