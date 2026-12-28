---
title: How Much Warmer?
---

## If nothing else changed {#sec:ghg-no-feedback}

Now the push must become degrees. Here physics ends and quarrel begins, some say. That is not so. The first step is a short sum.

The earth takes in more than it sends. It gets warmer until it sends as much more as the push is. Near 255 K, how many watts more does a body send when it is one degree warmer? The answer is the slope of $\sigma T^4$, which is $4\sigma T^3$ (@eq:ghg-balance).

::: example ex:ghg-no-feedback (One bare degree)
How much warmer does the earth get by one W/m², and by a doubling of the CO₂, if nothing else changes?

A guess first. A doubling pushes with 3.7 W/m², and that is 1.5 percent of 240. So 1.5 percent of 255 K, about 4 degrees?

The sum.
$$ 4\sigma T^3 = 4 \times \qty{5.67e-8}{} \times 255^3 = \qty{3.76}{}\ \mathrm{W\,m^{-2}\,K^{-1}}. $$
So 1 W/m² gives $1/3.76 = 0.27$ K, and a doubling gives $3.71/3.76 = 1.0$ K.

*What this means:* the guess forgot the fourth power. A little warmth sends out much light, and this makes the earth steady. One degree for a doubling is the answer of the bare physics. A full calculation, with the real air, gives 3.2 W/m² for each degree in place of 3.76 [@sherwood2020], and so 1.2 degrees.
:::

If this were all, the chapter could end here. But the earth is not a ball of iron. When it gets warmer, other things change, and some of them push as well.

## Water comes along {#sec:ghg-water}

Water vapour takes more infrared light than CO₂. So why do we not blame the water?

Because water cannot begin anything. The amount of vapour in the air has a limit, and the limit depends on the temperature. If you put more vapour into the air than the limit allows, it rains out. Its residence time is about nine days [@vanderent2017]. If you take vapour out, the sea gives it back. So the vapour of the air *follows* the temperature. CO₂ does not rain out. It can lead.

But following counts too. For each degree the limit goes up by 6 to 7 percent. That is the steep vapour curve of water. So when CO₂ has made the air a little warmer, more water goes into it, and the water takes more infrared light, and it gets warmer still. Then a bit more water comes, and so on, each step smaller than the last. This is called a *feedback* (@fig:ghg-water-follows).

::: figure fig:ghg-water-follows {fig=e2-06-water-follows width=1}
CO₂ leads and water follows. More CO₂ gives a push. The air gets warmer, it can hold more water vapour, and this pushes again. Each round is smaller than the one before, so the chain comes to an end. In the lower row the water is put in first: it rains out within days, and all is as before. A drawing.
:::

Without CO₂ and the other gases that do not rain out, this chain would run backward. The air would cool, lose water, and cool more. So the vapour does most of the work, and the CO₂ is the hand on the knob.

There are more feedbacks:

- *Ice.* Less snow and ice throw less light back. The ground is darker and takes in more. This pushes in the same direction.
- *Air at height.* When the air warms, the high air of the tropics warms more than the ground. Warm air up there sends more light to space. This holds back a part of what the vapour does, so the two are counted together.
- *Clouds.* They do both (@fig:ghg-clouds). A low, thick cloud is white from above and warm on top. It throws sunlight back and lets the earth send nearly as much as before, so it cools. A high, thin cloud lets sunlight in and is cold on top, so it warms. What counts is which clouds get more and which get less.

::: figure fig:ghg-clouds {fig=e2-06-clouds-both-ways width=1}
Two clouds that do the opposite. Left, a low and thick one throws much sunlight back, and its warm top sends much infrared light. Right, a high and thin one lets the sun through, and its cold top sends little. The numbers are temperatures of the cloud top, invented and typical. A drawing.
:::

## The range for a doubling {#sec:ghg-range}

::: definition def:ghg-climate-sensitivity (Climate sensitivity) {lean="none: a definition"}
The **climate sensitivity** is the warming of the mean temperature at the ground by a doubling of CO₂, when the earth has come into balance again.
:::

In 2020 a group of 25 people, with Steven Sherwood first, put all they could find side by side [@sherwood2020]. They used three lines of evidence that do not lean on each other: how the single feedbacks work, how the earth has warmed since the 19th century, and how warm it was in the cold and warm ages of the past. This is their first line, as an account:

| When it gets one degree warmer | Change in the light that leaves, W/m² |
| ------------------------------------ | ---: |
| the warmer earth sends more | 3.2 |
| more water vapour, and the warm air at height | −1.15 |
| less ice and snow | −0.30 |
| clouds | −0.45 ± 0.33 |
| together | 1.30 ± 0.44 |

A doubling pushes with 4.0 ± 0.3 W/m² in their account. So the first line gives $4.0/1.30 = 3.1$ K. See how the number is made. The physics of light gives 3.2, and what comes after takes more than a half of it away. A small error in the clouds then becomes a large error in the end, because one divides by what is left.

With all three lines together the group got 2.6 to 3.9 K. By their account the true number lies in this range with a chance of two in three. When they changed what they had put in, it still lay between 2.3 and 4.5 K. Less than 2 K does not fit any of the three lines well, and more than 4.5 K is rather unlikely [@sherwood2020] (@fig:ghg-feedback).

::: figure fig:ghg-feedback {fig=e2-06-without-and-with-feedback width=1}
What a doubling of CO₂ gives. On top the sum without any feedback. Below it four answers: Arrhenius 1896, Plass 1956, Manabe and Wetherald 1967, and the group of 2020 with its range. The thick line holds two of three chances, and the thin line is what they got when they changed their suppositions [@arrhenius1896; @plass1956; @manabe1967; @sherwood2020].
:::

Notice how old the question is. Svante Arrhenius, whom you know from the rate of reactions (@law:war-arrhenius), did the sum by hand in 1896. He used the numbers of another man, who had measured the heat rays of the moon for another purpose, and he got 5 to 6 degrees [@arrhenius1896]. That was too much, but it was the right question. In 1967 Syukuro Manabe and Richard Wetherald let the water vapour follow the temperature and got about 2 [@manabe1967]. More than fifty years later the range is 2.6 to 3.9. So the number has not become sharp. But it has not moved away either.

## So far {#sec:ghg-so-far}

What did thermometers find? Take the mean of 1850 to 1900 as zero. The ten years from 2016 to 2025 were 1.26 °C warmer, with a range from 1.13 to 1.36, and the year 2025 by itself 1.39 ± 0.13 °C [@forster2026] (@fig:ghg-so-far).

::: figure fig:ghg-so-far {fig=e2-06-warming-so-far width=1}
The mean temperature at the ground of the whole earth, against the mean of 1850 to 1900. Dots: each year as measured. Line: the part that is calculated to come from people. The teeth of the dots are the weather of the sea and the dust of volcanoes. Data: Indicators of Global Climate Change [@forster2026].
:::

The thermometers do not say *why*. That is calculated, in three ways, and all three compare the course of the warming with what each cause would do. For the year 2025 they give 1.37 °C from people, with a range from 1.1 to 1.7. The greenhouse gases taken by themselves gave 1.52, and haze and the rest took 0.28 away. Sun and volcanoes together gave 0.04 [@forster2026]. So the best answer to "how much of it is from us?" is: about all of it.

Now put the two sides together. The forcing of 2025 was 3.10 W/m². If the earth had come into balance with it, at 1.30 W/m² for each degree, it would be $3.10/1.30 = 2.4$ degrees warmer. Measured are 1.4. Where is the rest? The sea is large, and it takes long to warm. It still takes heat in. So a part of the warming has been bought already and not yet delivered. How much of it comes depends on what the gases do from now on, and on the haze: if the haze goes, its cooling goes with it.

What this chapter does *not* tell you is what one degree does to a harvest, to an island or to a child in a hot city. A mean over the earth is a poor picture of any place. Land has warmed by 1.81 °C and the sea by 1.03, both in the mean of 2016 to 2025 [@forster2026]. And no spectrum can say what people should do. Chemistry can say what each choice changes in the sum. To choose is the work of all of us.

::: check chk:ghg-feedback
1. What would the sensitivity be if the clouds did not change at all? Take 4.0 W/m² for a doubling and the table of @sec:ghg-range.
2. Somebody says, "Water vapour is the strongest greenhouse gas, so CO₂ does not matter." What is true in the sentence, and what is missing?
3. Which kind of cloud should get more so that the earth warms less?
:::
