---
title: On a run
---

The example person stands up and runs. In one second the muscles need much more ATP than before. The heart needs a minute to follow. Who pays until then, and who pays after an hour?

## Three payers {#sec:bdy-three-payers}

You know all three from earlier chapters.

1. *Phosphocreatine* gives its phosphate to ADP in one step (@def:adp-phosphocreatine). It is there at once, and it is gone after some seconds.
2. *Glycogen to lactate* needs no oxygen. It wakes up in seconds and gives little ATP for each unit of glucose.
3. *Oxygen* burns sugar and fat to the end. It gives most, and it comes last, because breath and heart need time.

Let us make a model of it. A runner starts from rest and keeps one pace. The need for ATP is the same in each second, and we call it 1. We choose two rules. The share of phosphocreatine falls as $e^{-t/\tau_1}$. The share of oxygen grows as $1 - e^{-t/\tau_2}$. What is left over must come from glycogen that ends as lactate:

$$ s_\text{lactate} = 1 - e^{-t/\tau_1} - \left(1 - e^{-t/\tau_2}\right) = e^{-t/\tau_2} - e^{-t/\tau_1}. $$ {#eq:bdy-three-shares}

For the picture we take $\tau_1 = 10$ s and $\tau_2 = 40$ s. These two times are our choice and no measurement. A study of cyclists in a sprint uses rules of the same form, with times that were found for each rider [@dunst2026].

::: figure fig:bdy-who-pays {fig=b2-14-who-pays-on-a-run interactive=who-pays-on-a-run width=1}
Who pays on a run at one pace. A model with chosen inputs: 10 s for phosphocreatine, 40 s for oxygen, and a quarter of the oxygen goes to fat. One step of the time axis is a factor of ten. Computed with @eq:bdy-three-shares.
:::

Read the graph from left to right.

- *At 1 second* phosphocreatine pays 90 percent.
- *At 18 seconds* lactate has its top, with nearly half of the whole.
- *At one minute* oxygen pays 78 percent.
- *After three minutes* the first two payers are gone. From now on only fires burn.

One point is easy to miss. The payers do not wait for each other. All three begin in the first second.

## Sugar or fat {#sec:bdy-sugar-or-fat}

What does the oxygen burn? The gas tells (@sec:nut-mixture). Take the nine runners of @sec:bdy-one-missing-enzyme. In the morning they ran for an hour at a fast and steady pace. On average they took up 2.60 L of oxygen in a minute and gave off 2.40 L of $\ce{CO2}$ [@iwayama2021]. With all digits of the table the ratio is 0.925. With @eq:nut-share the sugar has $(0.925 - 0.70)/0.30 = 0.75$ of the oxygen, and fat has the other quarter.

At the tenth minute the ratio was 0.928, and at the sixtieth it was 0.922. So in this hour the shares moved hardly at all. In a run of many hours, when glycogen gets low, the share of fat grows [@braunsperger2026].

*Why not all from fat?* The store of fat is so much larger. But fat needs more oxygen for the same ATP. Glucose gives 32 ATP with 6 $\ce{O2}$, which is 5.3 for each. Palmitic acid gives 106 with 23, which is 4.6. When oxygen is what limits a fast run, sugar gives about 16 percent more ATP for each $\ce{O2}$. There is a second limit: fat can be burned only so fast. In one study the top was near 0.4 g in a minute, on a bicycle at half of the full power [@braunsperger2026]. In a slow walk most of the oxygen goes to fat, and on a fast run most of it goes to sugar.

And the doors? A muscle that works brings GLUT4 into its wall by itself, without the message of insulin [@wikipediaglut42026]. This is good, because on a run insulin is low.

In the hour of the run the glycogen in the calf fell from 88 to 59 mmol/L, a third. In the liver it fell from 185 to 130 [@iwayama2021]. The muscle paid with its own store, and the liver paid for the blood.

## The circle of the Coris {#sec:bdy-cori}

What becomes of the lactate? Most of it is burned in muscles and in the heart (@sec:fer-it-travels). The rest goes to the liver, and there it becomes glucose again.

::: definition def:bdy-cori-cycle (Cori cycle) {lean="none: a definition of a road through two organs"}
In the *Cori cycle* glucose becomes lactate in one organ, the blood carries the lactate to the liver, the liver builds glucose from it, and the blood carries the glucose back.
:::

It has its name from Carl and Gerty Cori, who found it in the 1920s [@wikipediacoricycle2026].

::: figure fig:bdy-cori {fig=b2-14-cori-circle width=1}
The circle through two organs. The muscle gains 2 ATP for each glucose, and the liver pays 6 phosphates. The carbon comes back complete.
:::

::: example ex:bdy-cori (Who pays for the round?)
One glucose goes once around the circle. What do the muscle, the liver and the body gain or lose?

*Muscle:* glucose → 2 lactate, plus 2 ATP.

*Liver:* 2 lactate → glucose. The two electrons of each lactate fill a tray, and the way up needs just these 2 NADH. The price is 4 ATP and 2 GTP, so 6 phosphates.

*Body:* $2 - 6 = -4$. Each round costs 4 ATP.

*Who pays?* The liver burns fat for it. One palmitic acid gives 106 ATP. That pays the 6 phosphates of $106/6 = 17.7$ rounds.

*Check.* Six carbon atoms go out and six come back. No sugar is won, and none is lost. If it were a machine that makes ATP from nothing, the sum would be positive. It is negative, as it must be.
:::

Is it not foolish to pay six for two? The muscle gets its 2 ATP *now*, when it needs them, and without oxygen. The liver pays later, with fat. Seen from the whole body, *fat paid for the sprint, and sugar only carried the money*.

In a red blood cell the same circle runs all the time. It takes a glucose, gives two lactate, and the liver makes a glucose of them. So the sugar that the red cells need is used again and again.

::: figure fig:bdy-run-map {fig=b2-14-on-a-run-map width=1}
The map on a run. Open are the way from glycogen down, the way to lactate, the circle and the chain, and the fire of fat.
:::

::: check chk:bdy-run
@fig:bdy-check-run shows three curves for a runner with other times than ours.

1. Which curve is phosphocreatine, which one is oxygen, and which one is lactate?
2. At which time do the first and the last of these three pay the same share?
3. This runner has a slower heart than ours or a faster one? How do you see it?
:::

::: figure fig:bdy-check-run {fig=b2-14-check-run width=1}
For @chk:bdy-run. The shares of three payers in a second model.
:::
