---
title: Answers
---

## The checks

::: answer chk:trc-blanks
1. Trip A: only the field blank is high, so the dirt got in at the river bank. Trip B: the trip blank is high too, and nobody opened it. So it was the bottle, the box or the car. Trip C: all three are high by the same amount. The dirt is in the laboratory, in its water or in a reagent.
2. Perhaps. The blanks say that the bottle, the box, the hands and the bench were clean on that day. They would not catch a zinc coat on the bridge or the pole that drips into the river just above the bottle. Nor would they catch one single grain that fell into this bottle only.
3. "We may not do that." The blank says that 0.5 of the 0.7 may have come from us. It does not say that it was the same 0.5 in each bottle. The result is not good enough to report, and somebody has to find the dirt and go again.
:::

::: answer chk:trc-limit
1. Q lies above both lines and gets a number, 0.85 µg/L. P lies between them and gets the word "found". R lies below both, "below 0.28 µg/L".
2. "In sample P the pesticide was found, less than 0.5 µg/L (detection limit 0.28 µg/L)."
3. In half of the cases. The hill of the sample then stands with its middle on the line, so half of its readings fall to the left.
4. Nothing. The scatter doubles, and so does the slope. In $3s/\text{slope}$ the factor falls out. A louder instrument does not hear better.
:::

::: answer chk:trc-plans
1. Plan C fits. She asks which half of the field is worse, and both halves have the same grid. Plan A misses the floods, and much of a year can go by in a flood. In plan B all three bottles come from one end of the pond. In plan D five days of six are not looked at, so a bad day can pass unseen.
2. "In three bottles from the west end of the pond there was less than ... µg/L, on this day." About the rest of the pond she knows nothing.
3. In $\mathrm{e}^{-3}$, or 5 percent of the cases.
:::

::: answer chk:trc-gaps
1. The five numbers add up to 27. With zeros the mean is $27/8 = 3.4$, and with the limit it is $33/8 = 4.1$. So it is between 3.4 and 4.1 µg/L.
2. Sorted, the list is < 2, < 2, < 2, 3, 4, 5, 6, 9. The middle lies between 3 and 4. So the median is 3.5, whatever the hidden ones are.
3. "You see a better laboratory and not a worse water." In the second list 1.1 and 0.8 have numbers. In the first list such values would have been typed in as zeros. The rest did not change.
4. The number of values of 2 µg/L or more (five in each list), the highest value (9 in each) and the median (3.5 in each). By all three nothing has changed.
:::

::: answer chk:trc-sensors
1. "The forty are of one kind, so they make one mistake forty times." On a humid evening such boxes read about double. The station is the one that differs, and that is why it counts. With the correction for the humidity the boxes would probably come near 15.
2. You know that they scatter little, by about 1 µg/m³. You do not know if the true value is 12, or 6. For this you need a station.
3. They can say which of two places has more dust, if they first hung side by side. They cannot say how much dust there is, and so they cannot say if a limit was broken.
:::

## First steps

::: answer exr:trc-five-blanks
1. 0.14 and 0.044. 2. At 0.27; the limit is 0.33 µg/L. 3. For 0.30. 4. See below.
:::

::: solution exr:trc-five-blanks
1. The sum is 0.70, so the mean is 0.14. The differences are −0.02, 0.06, −0.05, 0.03 and −0.02. Their squares add up to 0.0078. Divided by 4 and with the root this is 0.044.
2. The line stands at $0.14 + 3\times 0.044 = 0.27$. The limit is $3\times 0.044/0.40 = 0.33$ µg/L.
3. For 0.30, which is above 0.27. The signal 0.25 is above the mean of the blanks, and a blank can do that too.
4. For 0.25: "Not detected, below 0.33 µg/L." For 0.30: "Found, less than 1 µg/L." The place on the scale would be $(0.30-0.14)/0.40 = 0.4$ µg/L, but the laboratory does not stand behind such a number.

And remember that five blanks are few. The official recipe asks for seven.
:::

::: answer exr:trc-last-page-first
1. The blank for lead is not clean; PFOA is written as zero and without a limit; the lead has too many digits; the day of the sample is missing. 2. The nitrate. 3. For the blank.
:::

::: solution exr:trc-last-page-first
1. *The blanks:* the field blank has 1.1 µg/L of lead, and the sample has 1.4. Most of the lead may have come from the trip. *The limits:* for PFOA the line is empty, and on the first page stands 0.0 ng/L. No method can measure zero. *The digits:* 1.4372 ± 0.4 has three digits too many. It should be 1.4 ± 0.4, if it could be used at all. *The day:* nobody can say when the bottle was filled.
2. The nitrate, 12 ± 1 mg/L. Its field blank is below the limit, and the number is far above it. But one does not know of which day it speaks.
3. For the lead, with a clean bottle and a new blank. The limit for PFOA and the day may still be in a notebook of the laboratory. If not, both need a new bottle as well.
:::

::: answer exr:trc-fill-the-ledger
Measured: 1, 4. Calculated: 2, 3, 6. Still argued about: 5.
:::

::: solution exr:trc-fill-the-ledger
Number 2 is the one to think about. The box measures light. The micrograms on its screen are already a calculation, with a grain that the maker assumed. Number 4 is measured, twice and side by side. (You may say that the box part of it is calculated. Then you have read well.) Number 6 follows from @eq:trc-mean, and it takes for granted that all boxes share the shift. For number 5 nobody in our source could give an answer [@barkjohn2021].
:::

## Two ideas at once

::: answer exr:trc-grains-for-ten-percent
1. $1/\sqrt{n}$. 2. 100, and about 1100. 3. 100 g. 4. 0.1 g.
:::

::: solution exr:trc-grains-for-ten-percent
1. The scatter is $\sqrt{n}$ and the number is $n$. So the relative error is $\sqrt{n}/n = 1/\sqrt{n}$.
2. $1/\sqrt{n} = 0.10$ gives $n = 100$. $1/\sqrt{n} = 0.03$ gives $n = 1/0.0009 = 1111$. To be three times as good one needs eleven times as much.
3. For 100 flakes, 100 g.
4. Now there are 1000 crumbs in each gram. So 0.1 g has 100 of them. The mill did what no larger instrument could do. This holds only if the powder is mixed well, and if nothing sticks to the mill.
:::

::: answer exr:trc-two-laboratories
1. For 1, 2, 3 and 6. 2. For 4 and 5. 3. The low mean was made by the zeros. 4. Look at the blanks and measure what is left of the two bottles again.
:::

::: solution exr:trc-two-laboratories
1. Bottle 1: 0.8 is less than 1, so "below 1" agrees with it. Bottle 2: the bars of 2.4 ± 0.3 and 2.9 ± 0.4 overlap. Bottle 3: both say "below". Bottle 6: 3.8 ± 0.4 and 3.5 ± 0.5 overlap.
2. Bottle 4: laboratory one has 1.6 ± 0.2, and laboratory two says "below 1". It should have seen 1.6. Bottle 5: 0.6 ± 0.1 against 1.4 ± 0.2, and the bars are far apart.
3. With zeros laboratory one has a mean of $9.2/6 = 1.5$ and laboratory two $7.8/6 = 1.3$. But laboratory two has three gaps with up to 1 in each. So its mean is between 1.3 and 1.8, and for laboratory one it is between 1.5 and 1.6. There is no difference.
4. First the blanks of both. In bottle 5 somebody may have added dirt, and in bottle 4 somebody may have lost the substance on the glass wall. Then each laboratory gets the rest of the other one's bottle. If there is no rest, the two results stay as a question.
:::

::: answer exr:trc-foot-of-a-pile
1. Of the large pieces. 2. Too low. 3. No, they mend only the scatter. 4. While the pile was poured.
:::

::: solution exr:trc-foot-of-a-pile
1. The large pieces roll to the foot, and the dust stays near the middle.
2. The shovel has too little dust, so it has too little of the trace.
3. Ten shovels from the foot agree with each other better, and all of them have too little dust. This is @eq:trc-mean with a shovel in place of a sensor. The shift stays.
4. While the material fell from the lorry or ran over a belt. Then one can take a little from the whole stream again and again, and each piece has the same chance. To a pile that lies there, one can only go with many shovels from all sides and from the inside, and this is work for people with training.
:::

::: answer exr:trc-one-hot-day
1. At none, and at nine. 2. No. 3. 2.0 and 1.5. 4. See below.
:::

::: solution exr:trc-one-hot-day
1. No station had a mean of more than 35 µg/m³ on that day. Nine boxes had more, the eight of Iowa and one other.
2. No. The mean of the boxes is 10.8 too high, and the mean of more boxes would be so, too. Of the 25 boxes 20 read more than their station.
3. $49.3/24.1 = 2.0$ and $12.2/8.2 = 1.5$. The shift is a factor more than a fixed number. So it is largest where the air is worst, and there one looks.
4. "No station of the test had a mean of more than 35 µg/m³. Iowa had the most dust, with 24 on average. The cheap boxes showed twice that, and this is a fault that we know." The boxes were right about the *place*: they found Iowa. (Two of the instruments there had a little more than 35, and the two beside them had less than 30. So stations scatter, too.)
:::

::: answer exr:trc-molecules-in-a-drop
1. $2.4\times 10^{12}$. 2. $1.2\times 10^{8}$. 3. After 13 steps. 4. In 37 percent.
:::

::: solution exr:trc-molecules-in-a-drop
1. 1 ng is $10^{-9}/250 = 4.0\times 10^{-12}$ mol, or $4.0\times 10^{-12}\times 6.022\times 10^{23} = 2.4\times 10^{12}$ molecules.
2. A drop is $5\times 10^{-5}$ L, so it has $1.2\times 10^{8}$. A hundred million in one drop, of something that a report may call "not detected".
3. Each step takes away one power of ten. After 12 steps there are 2.4 molecules in a litre, and after 13 steps 0.24.
4. By the rule for rare grains it is $\mathrm{e}^{-1} = 0.37$. A molecule is a flake too, and at the end even water has a sampling error like sand.
:::

::: answer exr:trc-no-pesticide
1. For which ones did you look? With which limit? How were the 40 chosen? Were there blanks, and samples with a known amount? Who measured, and when?
2. See below. 3. One cannot say.
:::

::: solution exr:trc-no-pesticide
1. There are more good questions than five. Another is: were the apples washed or peeled before the test?
2. "In 40 samples of apples from one farm, picked in May, none of 12 pesticides was found at 0.05 mg/kg or more." This is longer, and it is worth something.
3. The second shop used a net with holes 50 times finer and looked for 40 times as many substances. With such a net the first shop might have found ten. To compare, count in both shops only the same 12 substances, and only values of 0.05 mg/kg and more.
:::

## Three stars

::: hint exr:trc-hot-spot
Do not move the spot over the grid. Move the grid over the spot. One square of the grid is enough: where must the middle of the spot lie, so that a corner is inside?
:::

::: answer exr:trc-hot-spot
2. 20 percent, with 25 samples. 3. "Most spots of 5 m would have been missed." 4. From $R = G/\sqrt{2}$ on. 5. About 200.
:::

::: solution exr:trc-hot-spot
1. A spot is hit if its middle is nearer than $R$ to a point of the grid. So around each point there is a circle with the radius $R$ of good places for the middle. To each point belongs a square with the area $G^2$. The middle can be anywhere in the square with the same chance. The good part is $\pi R^2/G^2$. If $R$ is larger than $G/2$, the circles overlap, and one would count some places twice.
2. $\pi\times 25/400 = 0.20$. There is one sample for each 400 m², and the field has 10,000 m². So there are 25. In the drawing one spot of the five is hit, the one near the upper edge.
3. "In 25 samples nothing was found. A spot with a radius of 5 m would have been missed with a chance of 80 percent." The report may say that there is no spot of 15 m or more.
4. The worst place for the middle is the centre of a square. From there to a corner it is $G/\sqrt{2} = 0.71\,G$. If $R$ is as large as this, each spot is hit.
5. $G = 5\sqrt{2} = 7.1$ m. For each sample there are 50 m², so one needs $10{,}000/50 = 200$. Eight times as many samples as before, for a spot that covers less than one percent of the field.
:::

::: hint exr:trc-eighty-below
A list with gaps can still be sorted. Put all the gaps at the bottom, and count from the top.
:::

::: answer exr:trc-eighty-below
1. 82 percent. 2. "Below 4 ng/L". 3. It lies between 5 and 8 ng/L. 4. Between 1.5 and 4.8 ng/L. 5. See below.
:::

::: solution exr:trc-eighty-below
1. $3650/4435 = 0.823$.
2. More than half are gaps, so the one in the middle is a gap too. The median is "below 4 ng/L", and this is a full and true answer.
3. One tenth of 4435 is 444 works. 627 works have 5 or more, and 290 have 8 or more. So number 444 from the top lies between 5 and 8. (In the full table it is 6.3.) Although four of five values are hidden, this number does not suffer at all.
4. With zeros $6713/4435 = 1.5$. With the limit one adds $3650\times 4 = 14{,}600$ and gets $21{,}313/4435 = 4.8$.
5. The range is wide, and two thirds of its upper end are the limit and not the water. Besides, it is a mean of *highest* values, and nobody drinks that. Better: "At 188 of 4435 works, or 4 percent, there was 10 ng/L or more at least once."
:::

::: hint exr:trc-cost-of-fifty
The two scatters are separate, so their squares add. Then divide by the root of the number of bags.
:::

::: answer exr:trc-cost-of-fifty
2. 50, 25 and 100. 3. 5.8, 8.0 and 4.7 percent. 4. Does it have a shift, and what is its limit? 5. A little: 6.1, 8.5 and 5.0 percent.
:::

::: solution exr:trc-cost-of-fifty
1. Most people take the best laboratory. It is the worst choice here.
2. One bag costs $200 + 400 = 600$ with the ordinary one, 1200 with the best one, and 300 with the simple one. So there are 50, 25 and 100 bags.
3. For one bag the scatter is $\sqrt{0.40^2 + 0.10^2} = 0.41$ with the ordinary one, 0.40 with the best one, and 0.47 with the simple one. Divided by the root of the number: $0.41/\sqrt{50} = 0.058$, $0.40/5 = 0.080$ and $0.47/10 = 0.047$. The soil makes nearly the whole scatter, so more places help more than a better machine.
4. "Does your method have a shift?" A hundred bags do not mend it. And: "What is your reporting limit?" If half the bags come back with "below", the whole gain is lost.
5. Then 45, 22 and 90 bags are left for the mean, and it gets worse by a twentieth. For this price you learn if the whole work can be trusted. It is the best money in the plan.
:::

::: hint exr:trc-one-day-is-not-enough
Compare what the box does wrong on the two days. Then look at the lower row.
:::

::: answer exr:trc-one-day-is-not-enough
1. 32.2 against 14.6 µg/m³. 2. "Take away 16", or "take half". 3. The humidity, and the amount of dust. 4. 16.7 µg/m³. 5. See below.
:::

::: solution exr:trc-one-day-is-not-enough
1. $30.9 + 1.3 = 32.2$ µg/m³. The station had 14.6. His correction made a bad number worse.
2. $30.9 - 14.6 = 16.3$, so he would have written "minus 16". On 4 March this gives less than nothing, $4.9 - 16.3$. With a factor he would have found 0.47, and on 4 March $0.47\times 4.9 = 2.3$ against the true 6.2. One day can give only one number, and here two things change.
3. The humidity in the box was 26 percent on 4 March and 61 percent on 9 March. And there was more than twice as much dust.
4. $0.524\times 30.9 - 0.0862\times 61.3 + 5.75 = 16.7$ µg/m³. This is 2.1 too much, and not 17.6.
5. For instance: "Leave the box beside the station for some months, until there have been dry days and humid days, clean days and dusty days. Then find a rule that is right for all of them."
:::

::: hint exr:trc-blank-above-the-sample
A blank is a witness. Ask what it has seen, and what it cannot have seen.
:::

::: answer exr:trc-blank-above-the-sample
1. −0.3, 0.2, −0.1, −0.4 and 5.0 µg/L. An amount less than nothing. 2. No. 3. That there is probably zinc in the river, some µg/L. 4. How much the dirt scatters. 5. See below.
:::

::: solution exr:trc-blank-above-the-sample
1. Three of five results are below zero. No river has less than no zinc. It shows that the dirt is not the same in each bottle.
2. No. One may only say that the river had not much more than the dirt. There may be 0.5 µg/L in it, and one could not see it.
3. The 6.2 is five times the blank, so dirt of the usual size does not explain it. But dirt falls in grains, and one large grain could. So: probably zinc, to be repeated.
4. With three blanks, for instance 0.3, 1.2 and 2.5, one would know the scatter as well as the mean. From the scatter follows the line, and only then can one say how far 6.2 lies above it.
5. "The field blank had 1.2 µg/L of zinc, so the values of places 1 to 4 (0.8 to 1.4 µg/L) cannot be told from what got in on the way. Place 5 had 6.2 µg/L and will be sampled again with three field blanks."
:::

::: hint exr:trc-map-of-a-country
Ask for each map: what does a white dot say?
:::

::: answer exr:trc-map-of-a-country
1. 0, 4 and 18. 2. For instance "Our water is clean", "First cases found", "Poison spreads over the country". 3. One line for all maps, or shades for the amount. 4. Nearly all dots may be dark. 5. When the limit gets worse, or when all happens below it.
:::

::: solution exr:trc-map-of-a-country
1. 0, 4 and 18 of 100. In the real table 0.09, 4.2 and 17.7 percent of the works reach 40, 10 and 4 ng/L.
2. All three headlines are about the laboratories.
3. Draw all three maps with one line, for instance at 10 ng/L. Where the limit was 40, a white dot must then become a dot with a question mark. Or give the amount with shades, and use a sign of its own for "below the limit", with the limit written beside it.
4. If a little of the substance is nearly everywhere, nearly all dots will be dark. A map on which all dots are dark tells nothing. From then on "found or not" is the wrong question, and only "how much" is left.
5. If the amount rises everywhere from 1 to 3 ng/L while the limit stays at 4, all maps stay white. And if a cheaper method with a higher limit comes in, dark dots go away, although nothing got better.
:::
