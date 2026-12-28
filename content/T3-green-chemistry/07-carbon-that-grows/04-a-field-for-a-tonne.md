---
title: A Field for a Tonne
---

A drilling rig stands on a spot as large as a playground. Under it lies the sunlight of many millions of years, already collected. A field has to collect its light anew each year, and light is thin. So the price of young carbon is paid in square metres.

## From the field to the tonne {#sec:cgr-from-field-to-tonne}

Four numbers lead from a field to a product. The harvest $q$ says how many tonnes grow on a hectare. The share $s$ says how much of the harvest is sugar. The best yield $w$ says how much product the sugar can give (@thm:cgr-best-mass-yield). The yield $Y$ says which part of this a real plant reaches. Multiply all four, and you have the tonnes of product from one hectare. Turn it over, and you have the area for one tonne in each year:
$$ h = \frac{1}{q\, s\, w\, Y}. $$ {#eq:cgr-hectares}

::: example ex:cgr-field-for-a-tonne (A field for one tonne of ethene)
Take 75 tonnes of cane on a hectare, 14 percent of sugar in it, and a plant that reaches 85 percent of the best yield. These are our round numbers. In Brazil the harvest was between 72 and 78 tonnes in the years 2018 to 2024 [@owidcropyields2026], and a tonne of cane gives about 135 kg of sugar [@wikipediasugarcane2026].

*Sugar on one hectare.* $75 \times 0.14 = 10.5$ t.

*Ethene from it.* $10.5 \times 0.328 \times 0.85 = 2.93$ t.

*Area for one tonne.* $h = 1/2.93 = 0.34$ hectares, or 3400 m².

*Look back.* A football pitch of 105 m by 68 m has 0.71 hectares [@wikipediafootballpitch2026]. So the answer to the question on the first page is: *half a pitch*, and again half a pitch in each year. How close was your guess? And one kilogram, or fifty thin bags of 20 g, needs 3.4 m². This is a small bathroom.
:::

::: figure fig:cgr-field-to-tonne {fig=t3-07-field-to-tonne width=1}
One hectare in a hundred squares of 10 m by 10 m. The crop of 34 of them gives one tonne of ethene in a year. The heaps beside it are to scale with each other.
:::

Is half a pitch much? For one tonne it is little. But people do not make one tonne. Ethene is made in amounts of the order of 100 million tonnes a year, our round number. From cane this would take 34 million hectares, or 2.2 percent of all the cropland of the world [@owidcropland2026]. And all plastics together were 460 million tonnes in 2019 [@owidplastic2026]. If each tonne needed as much land as ethene from good cane, this would be one field in ten.

The land in use is far smaller. A review of 2020 repeats the count of a trade group of the makers: 0.79 million hectares for all plastics from plants, or 0.016 percent of the farmland of the world [@siracusa2020]. The review does not say for which year. Both statements are right. One speaks about what is, and the other one about what a promise would cost.

## Fields and years {#sec:cgr-fields-and-years}

A yield is not a constant of nature. It has a place and a year.

::: figure fig:cgr-yields {fig=t3-07-yields-of-crops width=1}
Harvest of cane, beet and maize on one hectare, from 1961 to 2024. The scale goes up by factors, so that equal steps are equal factors. The curves are the numbers of the Food and Agriculture Organization in the table of Our World in Data [@owidcropyields2026].
:::

Two things stand in this figure. The first is the climb. Beet in Germany went from 30 to 84 tonnes. So the area for one tonne of ethene fell from 0.67 to 0.24 hectares. The second is the teeth of the saw. Thailand cut 75 tonnes of cane on a hectare in 2018 and 44 in 2020. A factory that had counted on the first number stood there with little more than half of its sugar. An oil well has no dry summer.

The curves are far apart, but do not read a winner from them. A tonne of cane is mostly water, and a tonne of maize is mostly starch. You have to go the whole way to the product first.

::: figure fig:cgr-area {fig=t3-07-cgr-area-for-a-year width=1 interactive=cgr-area-for-a-year}
The area for a year against the tonnes of ethene, for three crops. On the screen you change the harvest and the yield of the plant. In the book both are at their round values.
:::

| | harvest $q$ in t/ha | share $s$ | sugar or starch in t/ha | $w$ | ethene in t/ha at $Y = 0.85$ | $h$ in ha for 1 t |
| --- | --- | --- | --- | --- | --- | --- |
| cane | 75 | 0.14 sugar | 10.5 | 0.328 | 2.93 | 0.34 |
| beet | 63 | 0.18 sugar | 11.3 | 0.328 | 3.16 | 0.32 |
| maize | 5.8 | 0.60 starch | 3.5 | 0.346 | 1.02 | 0.98 |

The harvests are near the means of the world. The share of sugar in beet is a value of modern sorts [@wikipediasugarbeet2026]. Dry maize has about 70 percent of starch [@wikipediawetmilling2026], and we take 60 for a grain that is not dry. Cane and beet are nearly level here, though one grows in the heat and one in the rain of northern Europe. On good soil in the United States maize gives 11 tonnes, and then it needs half a hectare. So "maize needs three times as much land as cane" is a sentence about two fields, and not about two plants.

## What stood there before {#sec:cgr-loan}

Now comes the number that the four factors do not know.

::: figure fig:cgr-what-grew-before {fig=t3-07-what-grew-before width=1}
Two fields of cane with the same harvest. One was a field before. The other one was a forest, and most of its carbon is in the air now.
:::

::: definition def:cgr-land-use-change (Land use change) {lean="none: a definition, with nothing to prove"}
**Land use change** is a change in what an area is used for, for example from forest or grass to field. It changes how much carbon the plants and the soil of this area hold. It is *direct* if the new crop stands on the changed area. It is *indirect* if the new crop takes an old field, and the food of that field is then grown on new land somewhere else.
:::

A forest is a store. If it is cleared, a large part of this store goes to the air at once or in a few years. After that the new crop saves a little each year, because its plastic replaces plastic from oil. Let $D$ be the debt, in tonnes of CO₂ on one hectare. Let $a$ be the saving of one hectare in one year. Then the loan is paid back after
$$ t = \frac{D}{a}. $$ {#eq:cgr-payback}

::: example ex:cgr-payback (How long is the loan?)
Let each tonne of plastic from cane save 2 tonnes of CO₂ against one from oil. This is our round number, and before Chapter 10 we cannot do better. A hectare gives 2.93 t in a year, so it saves about 6 t.

*Forest.* Let 480 t of CO₂ leave one hectare: $t = 480/6 = 80$ years.

*Grass.* Let 90 t leave: $t = 90/6 = 15$ years.

*An old field.* $D = 0$, and the saving begins in the first year, *if* nobody clears new land for the food that grew there.

*Look back.* The same bottle, the same chain, the same label. One is a gain from the first year. The other one is a loss for the whole life of the person who buys it.
:::

::: figure fig:cgr-payback {fig=t3-07-years-to-pay-back width=1}
The account of one hectare over 100 years, with our round numbers. A line below zero means that the air has more carbon dioxide than without the plastic from cane.
:::

Our round numbers are not wild ones. A group computed the debt for fuels from crops on cleared rainforest, peat, savanna and grass. It was 17 to 420 times the saving of one year [@fargione2008]. Another group asked what happens if maize for fuel takes a field in the United States and farmers elsewhere clear land for the missing food. Their model of the world's farming gave 167 years [@searchinger2008]. This is a model with many guesses inside, and people still argue about the number. Nobody argues about the question.

And for polyethylene? Two researchers in Sweden compared the plastic from cane with the one from oil. The change of land decided the result. In their worst case it more than doubled the climate number of the plastic from cane [@liptow2012]. Even where no tree falls, the ground can lose. In Brazil a study compared old pasture with fields where cane had taken its place. Over 20 years the soil under the cane lost 1.3 tonnes of carbon on a hectare each year [@franco2015].

::: figure fig:cgr-check-field {fig=t3-07-check-field-or-forest width=1}
Two invented projects on one hectare each. The curves show the sum of what was lost and won.
:::

::: check chk:cgr-field
1. In which year has project A of @fig:cgr-check-field paid its loan? And project B?
2. From which year on has B won more than A?
3. A firm promises to be "better for the climate from the first day". Which of the two may say so?
4. The harvest of a field falls by one third. By which factor does the area for one tonne change?
:::
