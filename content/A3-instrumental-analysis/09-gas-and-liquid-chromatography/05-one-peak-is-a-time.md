---
title: One Peak Is a Time
---

The screen says 3.4 minutes, and the program says "caffeine". What did the instrument see, and what did somebody put into the program?

## When, and not what {#sec:clm-when}

The detector saw that *something* came at 3.4 minutes and took up light. Not more. The name comes from a list: a known sample of caffeine came at 3.4 minutes this morning. So the honest sentence is "Something that behaves like caffeine in this column came out." You know this kind of sentence from the spots of Chapter 8.

::: figure fig:clm-two-under {fig=a3-09-two-under-one-hill width=1}
Two substances and their sum, a model. The thick line is all that the detector shows.
:::

How bad can it be? Look at @fig:clm-two-under. The thick line has one top, and it is smooth. Under it stand two substances with a resolution of 0.40. Nobody could tell from this line that there are two, and the second one brings a third of the area.

What helps? *Ask another question.* That can be a detector that knows more, or a second column with another chemistry.

::: figure fig:clm-another {fig=a3-09-another-column-tells width=1}
The hill of the first column becomes two on a second column with another filling, a model.
:::

If two substances sit equally long in the first column, there is no reason why they should do so in the second one, too (@fig:clm-another). If the hill stays one hill, your sentence has become stronger. It has not become a proof. So what does one peak prove? It proves *what is not there*. If caffeine comes at 3.4 minutes and the sample shows nothing at this time, then the sample has no caffeine, down to the smallest amount that the instrument can see. This is a strong sentence, and many tests of food live on it.

## The area counts {#sec:clm-area}

How much is it? The *area* of a peak grows with the amount, as long as the detector does so. Why not take the height? Because a peak that comes later is lower and wider, and holds the same amount. The area does not care.

For a normal hill the area is $1.064$ times height times width at half height. The furan peak of @ex:clm-furan has a height of 117,340 units, so this gives $1.064 \times 117{,}340 \times 0.0907 = 11{,}300$. Adding up all readings gives 11,700. The difference of 3 percent is no slip. The peak has a tail, and the simple rule knows nothing of it.

::: figure fig:clm-tail {fig=a3-09-area-with-a-tail width=1}
One peak with a tail and two base lines, a model. The hatched strip is 6 percent of the area.
:::

Where does a peak end when it has a tail? A program must draw a base line somewhere (@fig:clm-tail). One of the two lines in the picture cuts off a strip at the foot, and the answer changes by 6 percent. No line is the right one. But there is a rule: *all peaks of one day get the same treatment*, the standards and the samples. Then most of the choice cancels.

## A friend who comes along {#sec:clm-friend}

A drop is never the same size twice. If one injection is 5 percent smaller, all areas are 5 percent smaller, and nobody notices. How can one catch that?

::: figure fig:clm-standard-inside {fig=a3-09-standard-inside width=1}
Two injections of the same sample, a model. The second one was a tenth smaller. The areas changed, and their ratio did not.
:::

You know the trick from A1: an internal standard (@def:cal-internal-standard). A known amount of another substance goes into each sample at the beginning. It suffers everything that the analyte suffers. In @fig:clm-standard-inside the areas fall from 500 and 400 to 450 and 360, and the ratio is 1.25 both times. The friend must have a place of its own on the line of time, and it must not be in the sample by nature.

## When the detector shouts {#sec:clm-top}

::: figure fig:clm-real {fig=a3-09-real-chromatogram width=1}
A real chromatogram with 0.10 mg/mL of a furan, from an open record. The first giant has a flat roof, and the small hill at 4.93 minutes is the furan.
:::

This is the record from which @ex:clm-furan comes, and @fig:clm-real shows all of it [@fischer2023]. A furan is a compound with a small ring that has one oxygen in it, and this one bears the long name 3-acetamido-5-acetylfuran. The simplest compound of the family burns easily, is harmful and may cause cancer [@pubchem2026], so nobody takes a relative of it lightly. In front of it stands a giant with a flat roof.

::: example ex:clm-top-of-the-scale (A roof is no peak)
*From 2.36 to 2.88 minutes the record has 50 readings, one after the other, and each of them is 3,820,587. Is this a steady stream of one substance?*

*Solution.* No stream is so steady. In the quiet parts of this record the readings tremble by about ten units. Here they do not tremble at all, fifty times in a row. So the number does not come from the sample. It is the top of the scale of the detector.

*Check.* The furan peak is 117,340 units high. The roof is 33 times as high, and nobody knows how far the true hill goes beyond it.
:::

An area under a roof is worth nothing. The missing part is not small, it is *unknown*. What one can do is send in less.

## From an area to a cup {#sec:clm-cup}

::: example ex:clm-tea-in-a-cup (Caffeine in green tea)
*A study in Istanbul bought tea of six kinds and measured caffeine with a liquid column. The means of twelve green teas lay between 11 and 28 mg in 200 mL, depending on the heat of the water and the time. The detection limit of the method is 0.13 mg/L [@ayakdas2025]. Is the limit a problem?*

*Solution.* A litre is five times 200 mL, so the means are 55 to 140 mg/L. Even the lowest mean is about 420 times above the limit.

*Check.* $55/0.13 = 423$. Such a tea could be watered down a hundred times and would still be seen.
:::

Then what limits the answer? The same study made each tea twice, and the two infusions differed with a scatter of 13 percent. From one green tea to the next the scatter was 64 percent, with water of 80 °C and two minutes. The machine is much better than that. So it is the *leaves* that decide how good the number is. You have met this in A1: the largest error stands in front of the instrument, and it wears an apron.

::: figure fig:clm-check-proves {fig=a3-09-check-what-it-proves width=1}
One chromatogram of a drink, with the time of a known substance, a model, for @chk:clm-proves.
:::

::: check chk:clm-proves
1. The known substance X comes at 5.0 minutes. Which of these sentences about @fig:clm-check-proves are allowed? (i) "The drink contains X." (ii) "The drink may contain X." (iii) "Substance Y, which comes at 7.0 minutes, is not there, down to the limit of the instrument."
2. How could you make sentence (i) more certain?
3. A peak has 100 units of height and is 0.20 minutes wide at half height. Give its area. The same amount then comes later and is 0.40 minutes wide. How high is it?
4. The analyte has the area 330 and the internal standard 300. In a second injection the standard has 270. What do you expect for the analyte?
:::
