---
title: An egg from 60 to 80 °C
---

"An egg sets at 70 °C." You can read such sentences in many places. They leave out two things. An egg is not one protein, and a temperature without a time says little.

## Three proteins, three temperatures {#sec:egg-three-proteins}

The white has more than a dozen proteins. Two of them make the net.

*Ovotransferrin* is about 12 percent of the protein of the white, and it opens first. When a machine heats egg white slowly and measures the heat that goes in, the first peak comes at 61 °C. *Ovalbumin* is 54 percent, and its peak is at 77 °C. The stiffness of the sample follows them. It begins to rise at 59 °C, and at 75 °C it rises a second time, much more [@kuang2023].

So the white sets in two steps. Between the two the net of ovotransferrin holds a crowd of balls of ovalbumin that are still folded. That is the weak jelly of 68 °C.

The *yolk* has other proteins. They sit together with the fat in small grains, and we take them as one thing here. The yolk gets thick at about 65 °C and firm at about 70 °C [@wikipediaboiledegg2026].

::: figure fig:egg-three-temperatures {fig=e3-04-three-proteins-three-temperatures width=1}
What opens where. The dots are the middles of the peaks when egg white is heated slowly. The two bars are the ranges in which the white and the yolk go from liquid to firm.
:::

The numbers of @fig:egg-three-temperatures are not fixed like a boiling point. Another team found 80 °C for ovalbumin by itself, and between 78 and 82 °C when they heated it more slowly or faster [@wang2025ovalbumin]. This is a first sign that time belongs to the answer.

*An old egg is another egg.* While an egg lies in the cold, its ovalbumin changes slowly into a form that is harder to open, called *S-ovalbumin*. On the day of laying it is 5 percent of the ovalbumin, and after half a year in the cold it can be 80 percent [@wikipediaeggwhite2026]. Its peak is at 83.5 °C, seven degrees higher [@kuang2023]. The hen has nothing to do with it any more. The change happens in the egg on its shelf.

::: figure fig:egg-old-new {fig=e3-04-old-egg-new-egg width=1}
The ovalbumin of a new egg and of one that lay in the cold for half a year. The same amount of protein, but most of it has to be heated seven degrees higher before it opens.
:::

## A temperature is not a switch {#sec:egg-clock}

What does "opens at 77 °C" mean? Not that nothing happens at 70 °C. At each temperature some balls open in each second, and the warmer it is, the more. A team in Naples measured this for white and yolk and described it with a rate constant $k$ [@dilorenzo2025]. From their numbers we computed how long it takes until 95 percent of the protein that can set has set.

| Temperature, the same everywhere in the egg | Yolk | White |
| --- | --- | --- |
| 60 °C | 3 h | 3 days |
| 65 °C | 28 min | 7.7 h |
| 70 °C | 5 min | 52 min |
| 75 °C | 50 s | 6 min |
| 80 °C | 9 s | 49 s |

The table is a calculation from a fit. The small times at the end are good only as "at once", and nobody has watched an egg for three days at 60 °C for this fit. But look at the steps. Ten degrees more, from 60 to 70 °C, and the yolk sets about 37 times faster, the white about 80 times faster. Most reactions in a glass get two to four times faster in ten degrees.

Why is the egg so touchy? To open a ball, dozens of weak holds have to let go *together*. One hold by itself is no hurdle. But all of them at once is a high one, and high hurdles feel the temperature most. For the same reason, one degree matters. From 63 to 64 °C the yolk gets 1.4 times faster, and the white 1.6 times.

## Heat has to walk in {#sec:egg-walk}

So far the whole egg had one temperature. A real egg in hot water does not. Its shell is hot at once, and its middle knows nothing about it for minutes. Heat goes through food by being handed from molecule to molecule, and it does this slowly.

How slowly is said by one number, the *thermal diffusivity* $\alpha$. For water it is $1.4 \times 10^{-7}$ m²/s [@wikipediathermaldiffusivity2026]. The numbers of the team in Naples give 1.3 to $1.6 \times 10^{-7}$ m²/s for yolk and white between 25 and 80 °C. Most wet food is close to this, because most wet food is mostly water.

::: law law:egg-time-goes-as-square (The time goes with the square) {lean="none: read off the solution of the heat equation for a flat piece; the units are a problem of this chapter"}
A flat piece of food of thickness $d$ has the same temperature on both sides. The time after which its middle has gone nine tenths of the way to this temperature is about

$$ t = \frac{d^2}{4\alpha} $$ {#eq:egg-square}

Twice as thick takes four times as long. (More exactly, the middle has gone 89 percent of the way.)
:::

The law says nothing about how hot the water is. Hotter water does not make the walk shorter. It only makes the goal higher, so the middle gets past 65 °C sooner.

::: figure fig:egg-heat-goes-in {fig=e3-04-heat-goes-in width=1 interactive=heat-goes-in}
A flat piece from the fridge, 5 °C, lies in water of 60 °C. The model takes the skin as hot at once. The curves are the temperature halfway in and in the middle. The dot is the time of @eq:egg-square. In the interactive figure you choose the thickness: watch how the dot moves away with the square.
:::

::: example ex:egg-how-long (How long does an egg need?)
An egg of 60 g is nearly a ball with a radius of 2.4 cm. How long does heat need to its middle?

*A scale first.* For a ball of radius $R$ the solution of the same equation has one time in it that rules everything after the first minutes:

$$ \tau = \frac{R^2}{\pi^2 \alpha} = \frac{(\qty{0.024}{}\ \text{m})^2}{\pi^2 \times \qty{1.4}{} \times 10^{-7}\ \text{m}^2/\text{s}} = 420\ \text{s} $$

This is 7 minutes. In each $\tau$ the distance to the goal falls to about a third. So minutes are the right scale: not seconds, not hours.

*Then the middle.* After the first few minutes the distance still to go is $2\,e^{-t/\tau}$ of the whole. An egg of 20 °C goes into boiling water. After 6 minutes the model gives $2\,e^{-360/417} = 0.84$; with the smaller terms of the full solution it is 0.78. So the middle has $100 - 0.78 \times 80 = 38$ °C. After 12 minutes 0.35 is left, and the middle has 72 °C.

*Look at it.* A soft egg takes about 6 minutes and a hard one about 12 [@dilorenzo2025]. At 38 °C the yolk is liquid. At 72 °C it sets within a few minutes. The scale fits.

*What it is not.* It is no recipe. The model has no shell, one $\alpha$ for all, and water that never cools. And it says nothing about germs.
:::

## A map for eggs {#sec:egg-map}

Now both halves come together: how fast a protein sets at each temperature, and how the temperature gets in. When the water is only a little warmer than the setting point and the egg stays in it for long, the walk of the heat is over early, and the whole egg has the temperature of the water. Then a map with two axes is enough: how warm, and how long.

::: figure fig:egg-slow-egg {fig=e3-04-slow-egg width=1}
A map for eggs that are equally warm all through. Right of a line, 95 percent has set. The two lines are computed from measured rates. The time is drawn so that each step to the right is ten times longer.
:::

Between the two lines of @fig:egg-slow-egg lies a strange country. There the *yolk has set and the white has not*. An hour at 65 °C lies in it: the yolk needs 28 minutes there and the white nearly 8 hours. If you open such an egg, a thick yolk lies in a milky, loose white. Only the ovotransferrin of the white has made its net.

In boiling water it is the other way round, and this has nothing to do with the proteins. The white is outside. It has long passed 80 °C while the yolk is still on its way. So an egg can come out in two orders:

- *Hot and short:* firm white, soft yolk. The walk of the heat decides.
- *Warm and long:* thick yolk, loose white. The proteins decide.

Was your second prediction right?

A cook who wants a firm white *and* a creamy yolk has a problem, because no single point of the map gives both. The team in Naples solved it with physics: they moved the egg again and again between boiling water and water of 30 °C. The white outside felt each change. The yolk inside felt only the mean, about 67 °C [@dilorenzo2025].

## Setting and killing germs are two questions {#sec:egg-two-questions}

An egg can carry bacteria of the kind *Salmonella*, also when its shell is clean and whole [@fdaeggs2026]. Heat kills them, but this has a clock of its own, with other numbers. Nothing on the map above is about it. A firm white does not tell you that the germs are dead, and a loose one does not tell you that they are alive. How one counts them is the subject of Chapter 11 of this volume.

So this page gives you no time and no temperature to cook by. The food authority of your country does. In the United States it asks people to cook eggs until yolk and white are firm, and dishes with egg to 71 °C [@fdaeggs2026]. Small children, old people, pregnant women and people who are ill get the most out of following such rules.

::: figure fig:egg-check-map {fig=e3-04-check-egg-map width=1}
For the check below. Three eggs, each equally warm all through.
:::

::: check chk:egg-map
Look at the three eggs P, Q and R of @fig:egg-check-map.

1. Say for each egg whether the yolk has set and whether the white has set.
2. Egg R stays at its temperature. About how long would its yolk need?
3. Egg Q is taken out and cooled. Which way does its point move on the map, and does the white get liquid again?
4. A flat piece of 2 cm needs 12 minutes after @eq:egg-square. What does a piece of 6 cm need?
:::

**Look back.** The white sets in two steps, the yolk in between. At each temperature there is a clock, and it runs many times faster ten degrees higher. The heat itself has a second clock, and this one goes with the square of the thickness. Next we look at the net that comes out, and at the water in it.
