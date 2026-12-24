---
title: Store and Flow
---

## The tub that stays half full {#sec:wdg-tap-and-drain}

Open the tap of a bath tub, and leave the hole at the bottom open. What happens?

At first the water rises. The tub is nearly empty, there is little water above the hole, and little runs out. The more water stands in the tub, the harder it presses, and the more runs out. After some time as much leaves as comes. From then on the level stands still (@fig:wdg-tub).

::: figure fig:wdg-tub {fig=e2-01-tap-and-drain width=1}
One tub at three moments. The tap gives the same all the time. The arrow at the hole grows with the level. In the third picture both arrows have the same width, and the level stands still. A drawing.
:::

The level stands still, but the water does not. If you drop some ink into it, the ink is soon gone. New water has taken its place. We call this a *steady state*: the store stays the same, because as much comes in as goes out. It is not rest. It is also not the equilibrium of P2, where nothing passes through at all. The difference is easy to test. Shut the tap. A store at equilibrium does not mind, and a store in a steady state begins to fall.

The account of a box fits on one line. In each day, or each year,

$$ \text{change of the store} = \text{source} - \text{loss}. $$ {#eq:wdg-store}

::: law law:wdg-store (The law of the store) {evidence=lab:wdg-wash-out lean="none: conservation of mass, stated for one box"}
What a box holds changes by the difference of what comes in and what is lost. If the source is larger than the loss, the store grows. If it is smaller, the store falls. If the two are equal, the store stays.
:::

It is nothing more than the conservation of matter, written for a box. It sounds too plain to be worth a law. But read it once more, and look for the word "source" next to the word "grows". The store does *not* grow because the source grows. It grows because the source is *larger than the loss*. The whole chapter hangs on this difference.

## How long does it stay? {#sec:wdg-residence-time}

Back to the drop. In the air there are 24 mm of water, and about 1000 mm come down in a year. In a year there are 365 days, so 2.7 mm come down on a mean day. How many days does the store last at this rate? $24/2.7$, about nine.

This is also the time that a molecule spends in the air, as a mean. Think of a waiting room. Ten people sit in it. Each minute one person comes in, and one is called. How long does a person wait? Ten minutes, as a mean, whatever the order in which they are called. If the doctor calls them by chance, some wait for one minute and some for forty. The mean is still ten.

::: definition def:wdg-residence-time (Residence time) {lean="none: a definition"}
The **residence time** $\tau$ of a substance in a box is its store divided by the flow that leaves it. In a steady state the source is as large as the loss, and so
$$ \tau = \frac{m}{S}, $$ {#eq:wdg-residence}
where $m$ is the store and $S$ is the source. It is the mean time that a molecule spends in the box.
:::

The letter is the Greek *tau*. Many papers say *lifetime* for the same thing, above all when the substance is destroyed in the box.

::: example ex:wdg-rain (From the days to the depth)
Turn the question round. The [[residence-time>|residence time]] of water in the air is 8.9 days [@vanderent2017], and about 1000 mm of rain fall in a year. How much water is in the air?

A guess first: nine days are one fortieth of a year, so it must be one fortieth of a metre, 25 mm.

The sum: from $\tau = m/S$ follows $m = S\tau$, and this is
$$ m = \frac{1000\ \text{mm}}{365\ \text{d}} \times \qty{8.9}{}\ \text{d} = 24\ \text{mm}. $$

*What this means:* all the water in all the air is as deep as a finger is wide, and a bit more. A cloudburst of 100 mm in one day is four times as much as stood above the place. The rest was carried there by the wind.
:::

::: figure fig:wdg-water-in-the-air {fig=e2-01-water-in-the-air width=1}
The store and the flow of water in the air, on one scale. Left: 24 mm, all the water in the air as a layer on the ground. Right: 1000 mm, the rain of a year. Computed from the residence time [@vanderent2017].
:::

*The mean is not the whole story.* The same study finds that one half of the water stays for less than about five days. Few molecules stay long, but they pull the mean up: five percent of the water stays for more than thirty days. Above the sea the time is about two days shorter than above land. So the drop on your hand was in the air for a few days if it was one of many, for about nine days on the mean, and for a month if it was unlucky. How do people know such a thing? They did not follow water. They took the winds, the rain and the vapour that were measured, and let a computer follow marked water through them. The stores and the rain are measured. The 8.9 days are calculated.

And here is a thing that is still argued about. One study found only four to five days for the same time. Van der Ent and Tuinenburg say that this is too short, and they show where the difference comes from. The two groups do not differ about the rain. They differ about how to follow it.

## From half a day to half a century {#sec:wdg-five-times}

Once you have the word, you can compare things that have nothing else in common (@fig:wdg-five-times).

::: figure fig:wdg-five-times {fig=e2-01-five-residence-times width=1}
Residence times in the air on a scale of powers of ten. Each step to the right is ten times as long. Sea salt, dust and sulfate from sixteen models [@textor2006], water [@vanderent2017], mercury [@streets2017], methane from our sum, CFC-11 [@wmo2022]. All of them are calculated from measured stores and flows.
:::

| Substance in the air | Residence time | Where it goes |
| --- | --- | --- |
| salt from the sea | about half a day | falls down, or rains out |
| sulfate and dust | about 4 days | rains out, or falls down |
| soot | about 7 days | rains out, or falls down |
| water | 8.9 days | rain and snow |
| mercury | about 6 months | to the ground and into the sea |
| methane | about 9 years | reacts in the air |
| CFC-11, a gas from old refrigerators and foams | 52 years | broken by light high up |

Look down the list, and you see a rule. What dissolves in water or sticks to a drop leaves with the rain, and it is gone in days. What does not dissolve has to wait for a reaction, and that takes years. Chapter 2 tells you how to know in advance which kind of substance you have.

The time also says how *far* a substance gets. A wind of 10 metres a second carries it 430 km in half a day, and 6000 km in a week. That is as wide as an ocean. In a few years it is everywhere. So salt from the sea is a matter for the coast, soot is a matter between neighbours, and CFC-11 is a matter for all states together.

::: check chk:wdg-stay
@fig:wdg-check-stay shows two boxes. Each has the same flow through it, and their stores differ.

1. In which box does a molecule stay longer, and how many times longer?
2. The store of box A doubles, and its flow doubles too. What happens to the residence time?
3. A lake holds 3 million tonnes of water, and a river takes 1 million tonnes a year out of it. A friend says: "After three years all the old water is gone." Is he right?
:::

::: figure fig:wdg-check-stay {fig=e2-01-check-stay width=1}
For @chk:wdg-stay. The height of a bar is the store, and the arrow is the flow in one day. The numbers are invented.
:::

## The account of methane {#sec:wdg-methane-account}

For water the two numbers are easy to get. What about a gas that comes from cows, swamps, rice fields, coal mines and leaking pipes at the same time?

::: figure fig:wdg-methane-account {fig=e2-01-methane-account width=1}
The account of methane in the air for the years 2010 to 2019, in million tonnes a year. Arrows with a full head are sources, arrows with an open head are sinks. In brackets the lowest and the highest result of the studies. Data: Saunois and colleagues [@saunois2025], CC BY 4.0; our drawing.
:::

A large group of scientists adds up these sources every few years [@saunois2025]. They do it twice. The first way is *from below*. They count the cows, the fields and the pipes, and multiply each with what one of them gives off. The second way is *from above*. They take the methane that was measured in the air at many places, and compute with the winds which sources would explain it. For the ten years from 2010 to 2019 the second way gives 575 [553 to 586] Tg a year as the sum of all sources. The two numbers in the brackets are the lowest and the highest result among the studies. They are not an error with a probability.

::: example ex:wdg-methane (How long does methane stay?)
Take the means of the ten years 2010 to 2019. The air held 1830 ppb, which makes $1830 \times 2.75 = 5033$ Tg. The sinks took 554 Tg a year.

A guess: five thousand divided by five hundred is ten years.

The sum: $\tau = 5033/554 = 9.1$ years. If you take the source of 575 Tg instead of the loss, you get 8.8 years. With the store of 2025 and this same source it is $5324/575 = 9.3$ years. Why do the three differ? Because methane was *not* in a steady state. Its source was larger than its loss, and the store grew. Then you must say which flow you divided by.

*What this means:* about nine years. A molecule that a cow gave off when you started school is probably gone when you finish. The models that compute the reaction in the air give 8.2 years, with a range from 6.8 to 9.7 [@saunois2025].
:::

Now add the account up for yourself. From above, 575 come in and 554 go out, and the difference is 21 Tg a year. The measured growth of the methane in the air was 20.9 Tg a year. It fits. Should it surprise you? No, and this is important. The studies from above *begin* with the measured growth. Their account must close, because it was made so.

The account from below did not begin with the growth. It has 669 Tg of sources and 633 Tg of sinks, and the difference is 36. That is not so far from 21, if you look at it as a difference of two large numbers. But the sum of its sources is 94 Tg larger than the one from above. Which one is right? That is the subject of @sec:wdg-open-budget.
