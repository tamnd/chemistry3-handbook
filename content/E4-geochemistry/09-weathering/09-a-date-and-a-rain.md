---
title: A date and a rain
---

**Nobody has tried this page yet.** The plan is that ten readers do it with a clock before the volume is released. Until then, our times are guesses.

This is a milestone. It asks whether you can use what the first nine chapters of this volume have. It has three parts, and each one stands by itself. You can stop after each. You need paper, a ruler, a calculator with a logarithm, and about one hour for each part. No stone is touched.

> **What is real, and what is ours.** *Real:* the ratios of the meteorites [@murthy1964]. The half-life of rubidium-87 [@iaealivechart2026]. The rates of dissolving [@palandri2004]. The snow and the springs [@feth1964]. The basalt from the floor of the Atlantic [@hertogen1985]. The abundances in the oldest stony material [@lodders2025]. How strongly the elements stay in olivine and pyroxene [@arth1976]. *Ours:* the round, smooth grains of 1 mm in part B, and the mantle of part C with its recipe.

::: lab lab:wea-a-date-and-a-rain (A date and a rain) {kind=data data=E4/meteorites-rb-sr}

**Part A. How old are these meteorites?** (Chapter 7)

Fourteen samples come from five stony meteorites. The table has, for each, the ratio $x = {}^{87}\mathrm{Rb}/{}^{86}\mathrm{Sr}$ and the ratio $y = {}^{87}\mathrm{Sr}/{}^{86}\mathrm{Sr}$. Where the laboratory measured $y$ twice, we print the first value. Two values stand in brackets in the report, and we keep the brackets.

| Sample | $x$ | $y$ | Sample | $x$ | $y$ |
| :--- | ---: | ---: | :--- | ---: | ---: |
| Peace River 1 | 0.787 | 0.7478 | Orgueil IB | (0.608) | 0.7435 |
| Peace River 2 | 0.686 | 0.7400 | Orgueil IC | 0.633 | 0.7436 |
| Peace River 3 | 0.478 | 0.7267 | Orgueil II | 0.671 | 0.7435 |
| Peace River 4 | 0.656 | 0.7471 | Murray | 0.473 | 0.7300 |
| Peace River 5 | 0.720 | 0.7488 | Mokoia A | 0.2154 | (0.7129) |
| Peace River 6 | 0.709 | 0.7467 | Mokoia B | 0.2135 | 0.7146 |
| Orgueil IA | 0.650 | 0.7444 | Lancé | 0.274 | 0.7185 |

::: figure fig:wea-mile-points {fig=e4-09-milestone-fourteen-points width=1}
The fourteen samples, measured by [@murthy1964]. Open signs: a value that stands in brackets in the report.
:::

1. Lay a ruler through the points of @fig:wea-mile-points by eye. Read the slope $s$ and the height at $x = 0$. Do it twice, with two positions of the ruler that both look right to you.
2. Compute the age from $t = \ln(1+s)/\lambda$, with $\lambda = \ln 2/T$ and the half-life $T = 4.97\times10^{10}$ years.
3. Now by numbers. With $n = 14$ the sums are $\sum x = 7.7739$, $\sum y = 10.3081$, $\sum x^2 = 4.80374$ and $\sum xy = 5.75595$. The slope is $s = \left(\sum xy-\frac1n\sum x\sum y\right)/\left(\sum x^2-\frac1n\left(\sum x\right)^2\right)$. Compare with your ruler.
4. The scatter of the points about the line gives the slope an uncertainty of 0.0042. What is the uncertainty of the age?
5. What would the age be if the half-life were 2 percent shorter?

**Part B. Who goes first in the rain, and does a real spring agree?** (this chapter)

| Mineral | $\log k_\mathrm{r}$ at pH 5.6, 25 °C | $V_\mathrm{m}$, cm³/mol |
| :--- | ---: | ---: |
| Calcite | −5.55 | 36.9 |
| Andesine | −11.34 | 100.4 |
| Biotite | −12.35 | 152 |
| K-feldspar | −12.28 | 108.7 |
| Quartz | −13.34 to −13.99 | 22.7 |

1. Compute the life of a round grain of 1 mm for each mineral, and give the order.
2. One litre of the short-lived springs has gained, against the snow, 111.8 µmol of sodium, 67.6 of calcium, 21.8 of magnesium and 19.7 of potassium. Find the plagioclase, the biotite and the potassium feldspar behind it. All of them become kaolinite. One biotite has three magnesium and one potassium.
3. How much silica do you expect? Each sodium of the plagioclase, each biotite and each potassium feldspar brings two, and the calcium of the plagioclase none. Add the 2.7 µmol of the snow. The springs have 273. By how many percent do you miss it?
4. How does the answer to question 1 fit the answer to question 2? Name one mineral that fits and one that does not.

**Part C. How much of the mantle melted for this basalt?** (Chapters 4 and 5)

A basalt from the floor of the Atlantic, sample 558-29-1, has six rare earths. For the computation, all contents are divided by those of the chondrite. The mantle is ours. It holds 2.7 times the chondrite, and its minerals are 57 percent olivine, 28 percent orthopyroxene and 15 percent diopside, a pyroxene with calcium.

| Element | $K$ olivine | $K$ orthopyroxene | $K$ diopside | Chondrite, ppm | Basalt, ppm |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Cerium | 0.0069 | 0.024 | 0.070 | 0.633 | 22.6 |
| Neodymium | 0.0066 | 0.033 | 0.12 | 0.482 | 13.4 |
| Samarium | 0.0066 | 0.054 | 0.18 | 0.156 | 3.37 |
| Europium | 0.0068 | 0.054 | 0.18 | 0.0601 | 1.19 |
| Ytterbium | 0.014 | 0.34 | 0.16 | 0.170 | 2.45 |
| Lutetium | 0.016 | 0.42 | 0.13 | 0.0255 | 0.42 |

1. Divide the basalt by the chondrite for each element.
2. Compute the bulk coefficient $D$ of each element: the sum of share times $K$ over the three minerals.
3. Compute the melt from $C = 2.7/(D+F(1-D))$, in units of the chondrite, for $F$ = 3, 7 and 10 percent.
4. Which $F$ comes closest? Use this rule: take the natural logarithm of model over basalt for each element, square it, take the mean of the six squares, and take the root.
5. Another basalt of the same cruise has, over the chondrite, Ce 9.6, Nd 12.2, Sm 14.6, Eu 14.8, Yb 15.8 and Lu 17.6. Try to fit it. What does it say about *its* mantle? The distance of question 4 is a good judge here, too.

**The last question. What does each answer not prove?**

Write two sentences for each part.

:::

## Answers and points

Count honestly. There are 30 points: eight for each part and six for the last question. Our answers stand below the points. Cover them with a sheet of paper until a part is finished.

| | The way | The number | The doubt | The limit |
| --- | --- | --- | --- | --- |
| Part A | 2 for the line and the formula | 2 for an age between 4.0 and 5.2 | 2 for the uncertainty | 2 for what the line dates |
| Part B | 2 for the lives | 2 for the three amounts | 2 for the silica and its gap | 2 for beaker and hill |
| Part C | 2 for $D$ and $C$ | 2 for the best $F$ | 2 for the distance | 2 for the second basalt |

The last question gives one point for each good sentence.

Did you lose points? For part A read again how a line becomes an age, in Chapter 7. For part B read @sec:wea-life-of-a-grain and @sec:wea-balance. For part C read how a melt gathers what the minerals do not want, in Chapter 5. With 20 points or more you are ready for the rest of the volume. With fewer you now know which of the three stories to read once more, and that is what the page is for.

## What we found

**Part A.** By the sums the slope is 0.0659 and the height at $x = 0$ is 0.6997. A ruler gives something between 0.060 and 0.073. The age is $t = \ln(1.0659)\times4.97\times10^{10}/\ln 2 = 4.57\times10^{9}$ years.

*The doubt.* An uncertainty of 0.0042 in a slope of 0.0659 is 6 percent, and the age takes it over: 4.57 ± 0.28 billion years. This is one standard uncertainty from the scatter of the points. The doubt of the half-life is not in it. A half-life that is 2 percent shorter makes the age 2 percent smaller, 4.48.

*The limit.* The line dates the time when rubidium and strontium were last shared out among these samples. The points scatter more than the measuring does, so the samples did not all start in the same state, or did not all stay closed. And few points can deceive. The six samples of Peace River by themselves give 5.1 ± 1.2 billion years, because their rubidium differs too little.

**Part B.** A grain of 1 mm lasts 56 days as calcite, 34,000 years as andesine, 230,000 as biotite, 280,000 as K-feldspar and 15 to 68 million years as quartz. This is also the order.

The litre asks for 179.4 µmol of plagioclase, An38, for 7.3 of biotite and 12.4 of K-feldspar. The silica from them is $2\times(111.8+7.3+12.4) = 263$, and with the snow 266. Measured are 273, so we miss it by 3 percent.

*The doubt and the limit.* Andesine is quick in the beaker, and it does most of the work in the spring: this fits. Biotite is as slow as K-feldspar in the beaker, and less biotite is in the balance: this fits as well, but you cannot tell how much of each the rock has. What does not fit is the time. The water met these grains for months and not for thousands of years, and the hill is about a hundred times slower than the beaker. Three minerals *can* give this water. Whether they did, only the rock can say.

**Part C.** All in units of the chondrite, except $D$:

| | Ce | Nd | Sm | Eu | Yb | Lu | Distance |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Basalt | 35.7 | 27.8 | 21.6 | 19.8 | 14.4 | 16.5 | |
| $D$ | 0.021 | 0.031 | 0.046 | 0.046 | 0.127 | 0.146 | |
| Melt, 3 percent | 53.4 | 44.9 | 36.2 | 36.2 | 17.6 | 15.7 | 42 % |
| Melt, 7 percent | 30.1 | 27.3 | 24.0 | 23.9 | 14.3 | 13.1 | 15 % |
| Melt, 10 percent | 22.7 | 21.1 | 19.1 | 19.1 | 12.6 | 11.7 | 27 % |

Seven percent comes closest. Six percent gives 16 and eight gives 17, so "between 5 and 9" is a fair answer.

*The doubt.* Europium is 21 percent too high in the model and lutetium 20 percent too low. The $K$ are means, and single pairs of crystal and melt differ by up to 15 times [@arth1976].

*The limit.* The fit does not prove our mantle. Another mixture with another share fits as well. It can speak against a mixture: with 8 percent garnet, which holds ytterbium fast, the melt would have only 2.6 times the chondrite, and the basalt has 14.

*The second basalt* has less cerium than ytterbium. No share of melt from our mantle does that, because cerium always goes into the melt more easily. So its mantle had already lost cerium, most likely in a melt that left it before.

**What does each answer not prove?** Some good sentences. A: "The line does not say that all five meteorites formed in the same year." "It does not say how old the Earth is." B: "The balance does not say how much quartz is in the rock." "The lives are not the lives on a hill." C: "The seven percent hold only for our mantle." "One basalt does not speak for the whole floor of the Atlantic."
