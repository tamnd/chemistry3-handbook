---
title: A climate that stays
---

A room has one stove, and somebody turns it down by a quarter. The room gets cold. The Earth has one stove, too, and three and a half billion years ago it burnt nearly a quarter weaker. The seas did not freeze. Who shut the window?

## A weak young Sun {#sec:lng-young-sun}

A star like the Sun slowly turns hydrogen into helium. Its middle gets denser and hotter by this, and the star shines brighter. This is one of the safest results on stars, and a simple formula sums it up [@feulner2012]: 3.5 billion years ago the Sun gave 77 percent of the light of today.

::: figure fig:lng-young-sun {fig=e4-13-a-weak-young-sun width=1}
What the ground should have been, with the air of today and a weaker Sun. The bar shows what the rocks say. The light of the Sun and the bar are from [@feulner2012], and the curve is our sum.
:::

::: example ex:lng-too-cold (Too cold for a sea)
*Question.* How warm was the ground 3.5 billion years ago, if only the Sun was different?

*Work.* In @ex:ghg-bare-ball the Earth without its air has 255 K, and the air adds 33 K. The energy that a warm ball sends out goes with the fourth power of its temperature. So the bare ball had
$$ T = \qty{255}{K}\times 0.765^{1/4} = 255\times 0.935 = \qty{238.5}{K} . $$
With the 33 K of today it makes 271.5 K, which is about $-2$ °C on average.

*Check.* In a small step, one percent less light gives a quarter of a percent less temperature. The light is 23.5 percent less. So one expects some 6 percent of 255 K, which is 15 K. The sum gives 16.5 K.

*What it means.* The mean would lie under the freezing point. And ice is white and sends light back, so once there is much ice, it gets colder still. The seas should have been frozen.
:::

They were not. Rocks of that time were laid down under liquid water, and nothing in them tells of ice all over the Earth. So the air of those days must have held the warmth better. More carbon dioxide would do it, and the brake says why it should have been there: on a cold Earth silicates weather slowly, volcanoes go on, and the gas piles up until there is liquid water and rain again. As the Sun got brighter, the gas went into limestone, step by step.

That is a good story, and it is not proven. How much carbon dioxide the air had then is hard to read from rocks that old. Other gases may have helped, and the author of the review that we used writes that the problem cannot be regarded as solved. What stands is the riddle itself, and that something held the temperature.

## What the brake does to a push {#sec:lng-push}

A thermostat in a house works within minutes. How long does this one need? Take the simplest model that has a brake. Air and sea are one store with the content $C$. The volcanoes give a constant flow $F$. The rock takes the same flow as long as the store has its old content $C_0$, and more when it has more:
$$ \frac{\Delta C}{\Delta t} = F - F\left(\frac{C}{C_0}\right)^{n} . $$ {#eq:lng-brake}

The number $n$ is the *strength* of the brake. It sums up everything between the gas and the rock: how much warmer it gets, how much more rain falls, how much faster silicates dissolve. With $n = 0$ there is no brake. With $n = 5$, one percent more carbon in the store makes the rock take five percent more.

::: example ex:lng-time-of-the-brake (The time of the brake)
*Question.* The store is one percent too full. In which time does the brake take that back, if it goes on as at the start?

*Work.* The surplus is $0.01\,C_0$. The rock takes $n$ percent more than the volcanoes give, so $0.01\,n\,F$ each year. The time is the surplus divided by the flow:
$$ \tau = \frac{0.01\,C_0}{0.01\,n\,F} = \frac{C_0}{n\,F} . $$ {#eq:lng-brake-time}
With 39,120 billion tonnes and 0.0738 billion tonnes a year, $C_0/F$ is 530,000 years. For $n = 5$ the time is 106,000 years.

*Check.* The size of the push has dropped out, as it should for a small one. And without a brake, $n = 0$, the time is infinite: nothing ever takes the push back.

*What it means.* This is the time in which the surplus shrinks to 37 percent and not to zero, because the brake gets weaker as the surplus gets smaller.
:::

Which $n$ is right? Nobody has measured it. We chose 5, because then the time agrees with the 100,000 years that come out of models with rain, rivers, sea and rock in them [@kaufhold2025]. Older models had weaker brakes and needed longer.

::: figure fig:lng-brake-after-a-push {fig=e4-13-brake-after-a-push interactive=lng-brake-after-a-push width=1}
One push of 5 percent, and four brakes. On the screen you can choose the brake, the push and the time. Try a push below zero, too: a cold Earth.
:::

A push of 5 percent is about 2000 billion tonnes, a few times what people have burnt so far. After 100,000 years 37 percent of it is left, and after half a million years less than one percent. Two remarks belong to this picture. The model has one store only, so it does not see the first thousands of years, when the sea takes up its share (@ex:wea-one-year-of-coal). And look at the axis again. The brake works in *hundreds of thousands of years*.

::: misconception mis:lng-it-repairs-itself (The Earth repairs its climate, so nothing can happen)
*"The climate has always come back. So it will come back this time."* It will, and @fig:lng-brake-after-a-push says when. The brake is real, but its time is a hundred thousand years. A person lives for eighty, and people have written for some 5000 years. A fire brigade that comes after a hundred thousand years is no fire brigade. "Slow brake" and "fast rise" are both true, and they are true on two different clocks (@sec:lng-push).
:::

## When it slipped {#sec:lng-slips}

A brake that needs so long can be overrun. The rocks know at least three cases from the last billion years.

::: figure fig:lng-slips {fig=e4-13-when-the-brake-slips width=1}
Above, the last 800 million years. Below, how long each thing lasted. Dates from [@wikipediasnowballearth2026; @rogger2025], and the time of the brake from [@kaufhold2025].
:::

*Too cold.* Between 717 and 660 million years ago, and again between 650 and 635, there were glaciers in the tropics. Many geologists think that nearly the whole Earth was white, others think that a belt of open water stayed. If the first are right, the story of the way out is a fine test for the slow wheel. Under ice nearly no rock weathers. The volcanoes do not care about ice, and they go on. So the gas piles up for 4 to 30 million years, by the estimates, until it is warm enough and the ice melts. The brake let go, and the same brake pulled the Earth out again.

*Too hot.* Some 56 million years ago several thousand billion tonnes of carbon got into the air and the sea. Where they came from is not settled. The Earth warmed by 5 to 6 degrees. It took about 200,000 years until it was over [@rogger2025]. That is two times $\tau$ in our model, and so the two fit. It also shows what "comes back" means: animals and plants had to live through it, or move, or die out.

Compare the longest bars with the shortest one. People have burnt coal in large amounts for less than 200 years.

## Oxygen on the same wheel {#sec:lng-oxygen}

Carbon goes into stone in two ways, as limestone and as black mud. The second way does something for you. A leaf that makes sugar gives off one molecule of oxygen for each atom of carbon (@eq:rbd-leaf). When the leaf is eaten or rots, the oxygen is used again, and nothing is gained. But a leaf that gets buried does not rot. Its oxygen stays in the air.

::: figure fig:lng-oxygen {fig=e4-13-oxygen-on-the-same-wheel width=1}
Oxygen stays only when carbon is buried. Right: the two amounts, drawn to scale by area.
:::

So you can compute how much oxygen ever came with the black mud in the crust. Each 12 tonnes of buried carbon left 32 tonnes of oxygen. For 15 million billion tonnes of carbon this makes 40 million billion tonnes of oxygen. The air has 1.2. So 33 of 34 parts are not in the air. They went into rust and into sulfate, as @fig:rbd-where-oxygen shows.

And when a mountain lifts the black shale up again, the air takes its carbon back, slowly, and loses the same oxygen. So the oxygen that you breathe hangs on two slow flows, the burying and the weathering of black mud. They have been near each other for long. Sulfur turns on the same wheel, as sulfate and as pyrite, and salt does as well: it dries out of old seas, lies in beds under the ground, and rain brings it back.

*Will we run out of oxygen when we burn coal and oil?* No. All fossil fuel that is known has 4130 billion tonnes of carbon. To use up the oxygen of the air one would have to burn 445,000. The trouble is the carbon dioxide and not the oxygen: the air has 500 molecules of oxygen for one of carbon dioxide, so what is a small change for one is a large one for the other.

::: figure fig:lng-check-signs {fig=e4-13-check-sign-of-an-arrow width=1}
A brake in four arrows.
:::

::: check chk:lng-a-climate-that-stays
1. It is a cold time, and there is much ice. Write "more" or "less" for each question mark in @fig:lng-check-signs, beginning with arrow 2.
2. Why does the push in @eq:lng-brake stay for ever if $n = 0$?
3. A brake has the strength 2. What is its time?
4. A friend says "The Earth came out of the ice age by itself. So it will handle our carbon dioxide as well." What is right about it, and which number is missing?
5. Peat is young black mud. Somebody drains a bog, and the peat rots. What happens to the oxygen that once came with it?
:::
