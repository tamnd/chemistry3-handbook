---
title: The Year When Bread Runs Out
---

## A sum with four numbers {#sec:brd-sum-of-crookes}

What does one need to know, to say how long bread will last? Crookes needed four numbers. How many people eat bread? How much wheat does one of them need in a year? How much wheat does an acre give? And how many acres are there?

He had looked for all four in the reports of governments and grain traders, and he knew how poor these reports were. The more closely such estimates are examined, he said, "the more defective are they found" [@crookes1899, page 32]. Then he did what a good chemist does with poor data. He used them, and he told everybody how.

His units are those of an English farmer. A bushel of wheat has a mass of 27.2 kg. An acre is a little more than half a football field, 0.405 hectare.

::: example ex:brd-bread-eaters (Is there enough in 1898?)
In 1898 there are 516.5 million bread-eaters, and each needs 4.5 bushels a year, with the seed for the next harvest [@crookes1899, pages 9 and 13]. Wheat stands on 163 million acres, and an acre gives 12.7 bushels in an average year [@crookes1899, pages 33 and 41]. Is this enough?

*The need.* $516.5 \times 4.5 = 2324$ million bushels.

*The harvest.* $163 \times 12.7 = 2070$ million bushels.

*What is missing.* $2324 - 2070 = 254$ million bushels, or 11 percent of the need.

*In acres.* The need would take $2324/12.7 = 183$ million acres. There are 163.

*Look back.* 4.5 bushels are 122 kg a year, or 335 g of grain a day. This is grain for a small loaf each day, babies counted too. Is it a need, or is it what people bought? His table shows that it had been 4.15 bushels in 1871. So the number is a habit, and a habit can change.
:::

So by his sum there was already too little. Why was nobody hungry for bread in the hall? Ten good harvests lay behind them, he answered, and the stores were still being eaten [@crookes1899, page 33]. An average year would show the hole.

::: figure fig:brd-bread-eaters {fig=f6-12-bread-eaters width=1}
The table of Crookes as a graph [@crookes1899, page 13]. The filled dots are years that lay behind him, the open ones lay ahead. The left scale counts people, the right one the acres that their wheat needs. The dashed line is all the land he could find.
:::

## A year comes out {#sec:brd-a-year-comes-out}

How much new land was there? Crookes went through the world in his speech, country by country, from Canada to Siberia. He was hard on each of them. At the end he had about 100 million acres that could still be turned into wheat fields [@crookes1899, page 33].

::: example ex:brd-why-1931 (Why 1931?)
How long do 100 million new acres last?

*The land.* $163 + 100 = 263$ million acres.

*The growth.* His table has 516.5 million bread-eaters in 1898 and 746.1 million in 1931. In 33 years the number grows by the factor 1.445. A year has the 33rd root of this, 1.0112, so the growth is 1.12 percent a year.

*The years.* The need starts at 183 million acres. It reaches 263 million when $1.0112^{\,n} = 263/183 = 1.437$. This gives $n = \ln 1.437/\ln 1.0112 = 32.6$ years.

*The answer.* $1898 + 32.6$ falls in 1930. His table says 264 million acres for 1931, and he prints the year 1931.

*Look back.* Did you get 1941? Then you started from 163, the acres that were sown. The mouths do not wait for the plough. The need of 1898 is where the growth begins, and it was already ahead of the land.
:::

So here is the year from the opening question: 1931. It is no prophecy, and he never called it one. It is what comes out *if* nothing changes. In that sense nobody has ever shown it to be wrong.

::: check chk:brd-year
@fig:brd-check-year shows the same sum for another world, which we have invented. Its bread-eaters grow by 2 percent a year instead of 1.12. Will the land last half as long, less than half or more than half as long? Say it first, and then read the graph.
:::

::: figure fig:brd-check-year {fig=f6-12-check-year width=0.85}
For @chk:brd-year. The land that is needed, with two rates of growth. Both lines start in 1898 at 183 million acres.
:::

## The number that carries the rest {#sec:brd-weakest-number}

Four numbers went into the sum. Which of them would you have doubted? One can ask the sum itself. Change one number by a tenth, keep the others as they were, and look how far the year moves.

Many people doubt the growth first, or the land. His critic Edward Atkinson of Boston doubted the land [@crookes1899, page 51]. So take a tenth more *new* land: 110 million acres and not 100. The year moves from 1931 to 1934. Now take the land as it was and let each acre give a tenth more: 14.0 bushels and not 12.7. The year moves to 1939. In @sec:brd-year-of-hunger you can do this with all four numbers, and find out which of them is the strongest.

The sum says: look at the acre. And a tenth is little for it. In the same year an acre in Denmark gave 41.8 bushels, an acre in the United Kingdom 29.1 and an acre in Russia 8.6 [@crookes1899, page 12]. The average of 12.7 is no law of nature. It is what farmers did.

::: figure fig:brd-move-the-yield {fig=f6-12-move-the-yield width=1 interactive=brd-move-the-yield}
Move the yield of an acre and see the year move. At 12.7 bushels the line of the need meets the line of the land in 1931. In print you see three yields: 12.7, 14 and 20 bushels.
:::

This is where the speech was going. Of the four numbers one can be changed by people who want to change it, and Crookes knew by whom.

## Two strips in England {#sec:brd-two-strips}

At Rothamsted, north of London, John Lawes and Henry Gilbert had grown wheat on the same field for decades. For thirteen years a strip got no manure and gave 11.9 bushels to the acre on average. For the next thirteen years it got saltpetre, and it gave 36.4 [@crookes1899, page 41].

::: figure fig:brd-rothamsted {fig=f6-12-rothamsted-strips width=0.85}
The two numbers of Rothamsted, and between them the average of the world and the 20 bushels that Crookes wanted.
:::

Saltpetre here is *Chile saltpetre*, sodium nitrate, a white salt. What the root takes from it is the nitrate ion, $\ce{NO3-}$, and what the plant needs in it is the nitrogen.

::: example ex:brd-the-nitrate (How much saltpetre would do it?)
Each bushel more had taken 22.86 pounds of saltpetre at Rothamsted. Crookes wants 20 bushels from each acre of the world instead of 12.7. How much saltpetre is this in a year?

*For an acre.* $20 - 12.7 = 7.3$ bushels, and $7.3 \times 22.86 = 167$ pounds.

*For the world.* $163$ million acres times 167 pounds are 27,200 million pounds. A ton of that time has 2240 pounds, so this is 12 million tons.

*Compare.* In 1900 Chile sent 1.45 million tons to the whole world [@crookes1917, page 63]. He asks for eight times as much, each year.

*Look back.* He multiplied the 24.5 bushels of one good field down to 7.3 bushels on all fields. This takes for granted that half the salt gives half the gain. And the strip with the salt had also got "other mineral constituents". So two things were changed at once, and they were changed in other years, with other weather. A field trial of today would put both strips side by side in the same summer.
:::

Twelve million tons a year: at this rate, he said, the beds of Chile would not last more than four years [@crookes1899, page 43]. So the cure needs a second cure. Where is there nitrogen without end? Over each field, in the air. Burning it to nitrate was possible, but nobody had done it at a price that a farmer could pay.

> The fixation of atmospheric nitrogen therefore is one of the great discoveries awaiting the ingenuity of chemists.
>
> [@crookes1899, page 45]

## Whose bread? {#sec:brd-whose-bread}

So far this is a story that chemists like to tell, and most books stop here. Read on. Who are the "bread-eaters"?

Wheat, says Crookes, is the food "of the great Caucasian race". He counts the peoples of Europe and the white inhabitants of America, Australia and the colonies [@crookes1899, page 8]. All others he names in one sentence. They are "vastly superior to us in numbers", but they differ "in material and intellectual progress", and they eat corn, rice and millet [@crookes1899, page 34]. Without the new discovery, he warns, his own race "will cease to be foremost in the world" [@crookes1899, page 46].

::: figure fig:brd-whose-bread {fig=f6-12-whose-bread width=1}
Whom does he count? The words are his. The people in the right column are not in the sum of 1898.
:::

This is racism, and it stands in the middle of the speech and not at its edge. One can explain it by the time, for many in the hall talked like this. But an explanation is not an excuse, and his own listeners could know better. He says himself that people in India ate seven eighths of the wheat that grew there, some 160 million bushels a year [@crookes1899, pages 30 and 31]. They ate bread, and they are not among his bread-eaters.

Does it change the sum? The arithmetic stays right. The *question* changes. "When will the bread run out?" was asked for one part of the people of the earth, and whoever only copies the year 1931 copies this too, and does not see it.

## And what happened in 1931? {#sec:brd-what-happened}

"Those present who may attend the meeting of the British Association thirty years hence will judge how far my forecasts are justified" [@crookes1899, page 34]. Let us do this.

On 1 February 1931 the four large selling countries, the harbours of Britain and the ships at sea together held 973 million bushels of wheat for which buyers were still looking [@usdawheat1932]. By his sum there should have been none, and 17 million should have been missing [@crookes1899, page 33].

Where was the fault? The land was nearly as he had said: in the crop year 1930 to 1931 wheat stood on 260 million acres, without Russia and China [@usdawheat1934]. We have not found good numbers for the other three. So we know that the year was wrong, and not which number was to blame. And a full store does not mean that nobody was hungry. The table counts bushels that wait for a buyer. It does not count people who cannot pay.

::: remark rem:brd-today-yield (What we know today)
In 2024 the wheat fields of the world gave 3.64 tons to the hectare [@owidwheat2026]. The 12.7 bushels of 1898 are 0.85. So an acre gives 4.3 times as much, twice what Crookes had dared to ask for. Nitrogen has a large part in this. New kinds of wheat, water and machines have the rest.
:::

So the chemists got their task in 1898, before a full hall. Until somebody solved it, the world went on digging the white salt out of a desert. Who dug it?
