---
title: Lower
---

## Which box sets the limit? {#sec:det-which-box}

You want a lower limit. The formula has two handles, less scatter and more slope. But an instrument has five boxes, and in each of them somebody offers to sell you something. Which one do you pay for first?

Take the easiest wish: more light. In a spectrophotometer the blank lets all the light through, and the sample takes a small share of it away. So if there is ten times as much light, the *signal* of the same sample is ten times larger. The slope has grown. What has the noise done?

It depends on where the noise comes from, and you know three kinds from Chapter 2.

- *The noise of the electronics* does not care about the light. It stays as it is. Ten times the light gives a limit that is ten times lower.
- *The noise of the count* grows with the root of the light (@law:noi-count). Ten times the light gives a limit that is $\sqrt{10} = 3.2$ times lower.
- *The flicker of the lamp* grows with the light itself. Ten times the light gives nothing at all.

Each instrument has all three, and one of them is the largest (@fig:det-light). With little light it is the electronics, then the count, and at the end the lamp.

::: figure fig:det-light {fig=a3-03-which-box-sets-it width=1}
The detection limit against the light, with steps of ten on both axes. The slope of the curve tells you which kind of noise is in charge. A model: the electronics tremble by 100 electrons, and the lamp by one part in a thousand.
:::

This picture is worth more than its numbers. It says that *the same money buys a great deal in one place and nothing in another.* On the left a brighter lamp is the best thing that you can buy. On the right it is wasted. There you need a second beam, which takes the flicker away (@sec:noi-two-beams).

So before you buy, do a small experiment. Take half of the light away, for example with a grey filter, and read twenty blanks. If the limit doubles, the electronics are in charge. If it gets 1.4 times worse, it is the count. If it hardly moves, look at the lamp or at the blank.

## A blank that is not clean {#sec:det-dirty-blank}

Now to a case in which none of the five boxes is guilty.

The method of the United States for metals in water has two tables of limits [@epamethod2001]. The first one has estimated limits of the *instrument*, a plasma of hot argon. They are three times the scatter. The second table has the limits of the whole *method*. Here the water first goes through beakers, acid and a hot plate, and on this way it is made twice as strong.

| Metal | Instrument, µg/L | Whole method, µg/L |
| --- | ---: | ---: |
| Calcium | 30 | 10 |
| Magnesium | 30 | 20 |
| Copper | 5.4 | 3 |
| Manganese | 1.4 | 1 |
| Iron | 6.2 | **30** |

For four metals the whole method is better than the instrument, as it should be, since the water got stronger. For iron it is five times *worse*. Why?

There is a small letter at the 30, and below the table stands the reason: the value is high because the fume hood was not clean. A fume hood is a cupboard with a fan, and beakers stand in it on their hot plates. It is built of metal. A little of its iron found the way into the beakers, into the blanks as well as into the samples.

It is easy to say: "So subtract the blank." You can subtract the *mean* of the blanks. But rust does not fall into each beaker in the same amount. One gets a grain, and the next one gets none. This makes a scatter, and a scatter cannot be subtracted (@fig:det-dirty).

::: figure fig:det-dirty {fig=a3-03-dirty-blank width=1}
Four ways to run a model laboratory for iron. Each bar has a part for the scatter of the instrument and a part for the scatter of the iron in the blank. The number is the detection limit.
:::

Take numbers for a model. The instrument scatters by 2 µg/L, and the iron of the blanks by 3 µg/L from beaker to beaker. Together this is $\sqrt{2^2 + 3^2} = 3.6$ µg/L, and the limit is 11.9 µg/L.

- Buy an instrument that is twice as quiet: $\sqrt{1^2 + 3^2} = 3.2$, and the limit is 10.4 µg/L.
- Clean the hood, so that the blanks scatter by 1 µg/L: $\sqrt{2^2 + 1^2} = 2.2$, and the limit is 7.4 µg/L.

The second way costs a bucket of water and an afternoon. *Squares add, and so the largest part is the only one that is worth your money* (@der:bud-share).

This is why a clean room, clean acid and clean beakers are half of the art of traces. And it is why a blank has to make the whole journey. Pure water that goes straight into the instrument would have shown 6.2 µg/L, and nobody would have known about the hood.

::: check
Three laboratories complain about their limit (@fig:det-check-helps). For which one is a brighter lamp the right answer? What do you tell the other two?

::: figure fig:det-check-helps {fig=a3-03-check-what-helps width=1}
Three laboratories. For each one you see the scatter of the blank, cut into its parts.
:::

::: answer
A brighter lamp helps B, where the count of the light is the largest part. In A most of the scatter comes from what is in the blank, so clean the beakers. C has a wandering lamp, and more light would make both signal and wandering larger. It needs a second beam, or a blank before and after each sample.
:::
:::

## Low enough {#sec:det-low-enough}

How low should a limit be? The seller of the next instrument has an answer: lower. Ask a better question: *low enough for what?*

Iron in tap water makes brown stains and a taste of metal. The guide value of the United States for this is 0.3 mg/L [@epasecondary2026]. It is no question of health, says the page, but of colour, taste and laundry.

::: example ex:det-iron-in-tap-water (Is the plasma good enough for iron?)
The estimated limit of the instrument is 6.2 µg/L, and the limit of the whole method with the dirty hood was 30 µg/L [@epamethod2001]. The guide value is 0.3 mg/L. Do we need a better instrument?

First the same units: 0.3 mg/L is 300 µg/L. The guide value is $300/6.2 = 48$ times the limit of the instrument, and still $300/30 = 10$ times the limit of the method.

*What does it mean?* At the guide value the reading is far above the limit of quantification, too, which is about three times the detection limit. Even with a dirty hood there is a good number at the place where the decision is made. A limit that is ten times lower would help nobody with this question.
:::

::: figure fig:det-need {fig=a3-03-limit-against-need width=1}
What the plasma can see, and what is asked, for three metals in tap water. The scale has steps of ten. Data: [@epamethod2001] and [@epasecondary2026].
:::

A rule of thumb for this: *the limit should be about ten times lower than the value at which you have to decide.* Then the limit of quantification is still three times lower than this value. It is a habit and no law.

Is an even lower limit at least harmless? Not always. When the limit falls, more and more samples cross the line. Water in which "nothing" was found for twenty years suddenly has "traces of" something. Nothing in the water has changed. The instrument has. Anybody who compares the new report with the old one has to know this, and the report has to tell it. The word "traces" says that somebody could see it. How much there is, and how much matters, are two other questions.

*Where the volume goes from here.* In @lab:det-twenty-blanks you find the smallest amount that your own phone can see. The spectrometer of Chapter 4 gets its limit in the same way. In Chapter 12 you look for the place where the iron gets into a blank, and in Chapter 13 the limit is one of the columns in which you compare instruments.
