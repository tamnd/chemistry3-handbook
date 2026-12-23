---
title: When two bodies stop
---

Three things and one hand are too much for a start. Take two portions of water. A thin metal cup holds 100 g of water at 50 °C. It stands in a box of foam, and around it are 200 g of water at 20 °C. The metal lets heat through but no water. The foam keeps the room out. What happens?

You know it. The warm water cools, and the cold water warms. @fig:zer-blocks-share-heat shows both temperatures. They change fast at first, then more and more slowly, and then nothing changes any more.

::: figure fig:zer-blocks-share-heat {fig=p3-01-blocks-share-heat width=1 interactive=blocks-share-heat}
Two portions of water with a thin wall between them. The curves come from a model in which the flow of heat is proportional to the difference of the two temperatures. How many minutes it takes depends on the wall, and our wall is a guess. The end does not depend on it.
:::

::: example ex:zer-mix-two-waters (Where two waters meet)
*The system.* Both portions together. No heat crosses the foam.

*The account.* What the warm water gives, the cold water takes. Let the end temperature be $t$. One gram of water needs $c = \qty{4.18}{J/(g.K)}$ for one kelvin.
$$ \qty{100}{g} \times c \times (\qty{50}{°C} - t) = \qty{200}{g} \times c \times (t - \qty{20}{°C}) $$

*The end.* The factor $c$ stands on both sides and drops out. So $5000 - 100t = 200t - 4000$, and $t = \qty{30}{°C}$.

*A look back.* The warm water falls by 20 degrees and the cold water climbs by 10, because there is twice as much of it. Each side gives the same amount: $100 \times 4.18 \times 20 = 200 \times 4.18 \times 10 = \qty{8360}{J}$.
:::

The end is not in the middle between 20 and 50. Many people say 35 °C at first, and for equal masses they would be right.

## What is equal at the end? {#sec:zer-what-is-equal}

Now look at the two portions when they have stopped. @fig:zer-what-is-equal puts them side by side. The masses are different, and so are the volumes. The cold side has taken 8.36 kJ and the warm side has given them. Yet the larger portion still holds more. To bring it from 0 °C to 30 °C somebody would need 25 kJ, and for the smaller one 12.5 kJ. So the two do not stop because they have shared the energy in equal parts. They have not.

What is equal is the thing that you read on a thermometer. We say it the other way round. When two bodies are joined by a wall that lets heat through, and nothing changes in either of them any more, then they have something in common. We *call* it their temperature.

::: figure fig:zer-what-is-equal {fig=p3-01-what-is-equal width=0.96}
The two portions at the end. Of all the quantities that we can write down, one has the same value on both sides.
:::

::: definition def:zer-thermal-equilibrium (Thermal equilibrium) {lean="none: a definition, with nothing to prove"}
Two bodies are in **thermal equilibrium** if a wall that lets heat through joins them, and no quantity of either body changes because of the other, for as long as you wait.
:::

A wall is all that this needs. No matter crosses it, and nothing pushes. Two bodies that touch are joined by the place where they touch. If you want to know whether two bodies in different houses are in thermal equilibrium, you must bring them together, or think of it.

"Nothing changes" is what we see from outside. Inside, it never stops. The atoms on both sides of the wall shake, and they hit each other and the atoms of the wall. Each second energy goes from left to right in many small portions, and from right to left too. When the temperatures are different, more goes one way than the other. When they are equal, both ways carry the same. So thermal equilibrium means *no net flow*, and not that all is still. Keep this for Chapter 12, where a reaction does the same thing.

## What the hand feels {#sec:zer-hand}

Back to the kitchen. The spoon, the wood and the paper have lain on one table for ten hours. Each of them touches the air and the table, so each has come into thermal equilibrium with the room, and all three have 20 °C. (With two exceptions: a thing that is wet cools itself, and a thing in the sun gets heat from there. @exr:zer-body-in-a-room asks how long one must wait.)

Your hand is not in equilibrium with them. Its skin has about 32 °C, and your blood keeps it warm. @fig:zer-three-views-warm-hand shows the hand on the steel. Heat flows from the skin into the spoon, because the skin is hotter.

::: figure fig:zer-three-views-warm-hand {fig=p3-01-three-views-warm-hand width=1}
One moment in three views: what you see, what the atoms do, and what the symbols say. The atoms of the skin shake more strongly. In the drawing a longer mark stands for a stronger motion, and the sizes are not to scale.
:::

The skin tells your brain how warm *the skin* is. So we must ask what happens to the skin. When it touches something colder, the two surfaces quickly take one common temperature, somewhere between the two. Where exactly? It depends on how well each side can bring heat to the surface or take it away.

A material can do this well for three reasons. It conducts heat well. It is dense. And it takes much heat for each kelvin. If you multiply the three and take the root, you get one number for the material. Its name is [thermal effusivity]{.idx}. We call it the touch factor $\beta$.

::: model mod:zer-touch (Two bodies touch)
Two thick bodies with the temperatures $T_1$ and $T_2$ touch each other. Then the place where they touch has, from the first moment on, the temperature
$$ T_\mathrm{touch} = \frac{\beta_1 T_1 + \beta_2 T_2}{\beta_1 + \beta_2}. $$ {#eq:zer-touch}
It is a mean, and the body with the larger touch factor has more weight. The model holds as long as the heat has not reached the far side of the thinner body. It leaves out the blood and any air between the two.
:::

For a human finger a study gives $\beta = 1450$, for soft pine 331, both in $\mathrm{J/(m^2\,s^{1/2}\,K)}$ [@bhattacharjee2020]. For stainless steel we get about 7200 from its three properties [@hust1975; @robie1995]. Put them into @eq:zer-touch, with a skin of 32 °C and things of 20 °C:

| You touch | $\beta$ | The skin goes to | Heat into the thing after 1 s |
| --- | --- | --- | --- |
| stainless steel | 7200 | 22.0 °C | 0.82 W for each cm² |
| soft pine | 331 | 29.8 °C | 0.18 W for each cm² |

This is the whole riddle. Both spoons have 20 °C. But the steel pulls your skin down by ten degrees, and the wood by two. The skin reports 22 °C and 30 °C, and it reports its own temperature correctly. We make the mistake afterwards, when we say that this was the temperature of the spoon.

And the paper? It is a net of fibres with much air between them, and air is a poor conductor. Its touch factor must be smaller than that of wood. We have no measured number for a paper towel, so none is in the table.

Can the difference be tested? If the model is right, wood that is cold enough must feel like metal at room temperature. The authors of the study let 32 people touch an aluminium block at 22.5 °C and a pine block that came out of a freezer. They had measured the finger of each person, and the model told them how cold the wood must be. For a skin of 32 °C, @eq:zer-touch asks for about −16 °C. With such a pair the people confused wood and metal [@bhattacharjee2020]. The hand measures the flow of heat, and it does this well.

::: figure fig:zer-heat-leaves-the-hand {fig=p3-01-heat-leaves-the-hand width=0.77}
How fast heat leaves one square centimetre of skin, from the model of @eq:zer-touch. The steel takes 4.5 times as much as the wood, at every moment. A thin spoon warms up and then takes less, so for a real spoon the upper curve holds only for the first seconds.
:::

@fig:zer-hand-and-thermometer compares the two. A thermometer is a small body too, and at first it does what the hand does: it takes heat or gives it. But nobody keeps it warm. After a minute or two it has the temperature of the thing, and the flow stops. A thermometer that you read at this moment tells you two things: its own temperature, and that nothing changes any more.

::: figure fig:zer-hand-and-thermometer {fig=p3-01-hand-and-thermometer width=1}
Two instruments on one table. The hand never comes to equilibrium with the things. The thermometer does, if you wait.
:::

## A third body speaks for two {#sec:zer-third-body}

But so far the thermometer has only told us about itself and one spoon. We want more. It lay on the steel and showed 20.0 °C, and then it lay on the wood and showed 20.0 °C. The two spoons have never touched each other. May we say that nothing would happen if they did?

It sounds as if there were nothing to prove. If A is equal to C and B is equal to C, then A is equal to B. But "is in thermal equilibrium with" is not the word "equal". It is a statement about what happens when bodies meet, and only nature can tell us how that comes out. Here is a case where the same pattern fails. A magnet C holds an iron nail A. It also holds an iron nail B. Now lay the two nails side by side without the magnet. They do not hold each other.

For heat, the pattern has never failed. This is a law of nature.

::: law law:zer-zeroth (The zeroth law) {lean="none: a law of nature; the proofs of this volume take it as given"}
If two bodies are each in thermal equilibrium with a third body, then they are in thermal equilibrium with each other.
:::

Now the thermometer has its right to speak. The law says that all bodies fall into groups. In each group everything is in thermal equilibrium with everything else, and no body is in two groups. So we can put a label on each group, and a label can be a number. This number is the temperature. Without the law, "the temperature of the spoon" would have no meaning, because the answer could change with the thermometer that you use.

::: figure fig:zer-third-body {fig=p3-01-third-body width=0.96}
The zeroth law. The third body C is small and has a scale on it, and we call it a thermometer. For the nails and the magnet the same conclusion is wrong.
:::

The law got its name late, when the first and the second law of thermodynamics had long had theirs [@sharp2025]. People saw that both of them use the word temperature and that one step was missing below them. There was no number below one except zero.

Two warnings about real thermometers follow from the same picture.

- *It takes time.* A thermometer shows its own temperature at each moment, also when it is still on its way.
- *It takes heat.* A cold thermometer in a small cup of tea cools the tea. It shows the temperature that the two have together, and not the one that the tea had before. @exr:zer-thermometer-disturbs has the size of this.

::: check chk:when-two-bodies-stop
1. 300 g of water at 10 °C and 100 g at 90 °C are joined as in @fig:zer-blocks-share-heat. Where do they stop? Guess first if it is above or below 50 °C.
2. A cup of tea and a large pot of soup stand side by side and both have 60 °C. Which quantities are equal? Which one has more energy to give when it cools to 20 °C?
3. @fig:zer-check-ice shows two ice cubes on two boards. Which cube melts first? Say it with the flow of heat.
4. In a sauna the wooden bench and the head of an iron nail in it have the same temperature, 80 °C. Why do people take care not to touch the nail?
5. "A thermometer measures the temperature of the thing on which it lies." What does it measure, and what must be true so that the sentence is right?
:::

::: figure fig:zer-check-ice {fig=p3-01-check-ice-on-two-boards width=0.75}
For question 3. Both boards have been in the room since yesterday.
:::

The label of a group can be a number, but so far any number will do. Somebody could call the kitchen "7" and boiling water "3". Which number is the right one?
