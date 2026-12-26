---
title: From the Raw Signal
---

**Not yet tested by a person.** A program has done all the sums of this lab. Nobody has tried it with a spreadsheet for us yet.

## The question {#sec:ftr-data-question}

Here are the two raw signals of the opening as numbers: 65,536 readings with hydrogen chloride and 65,536 without it. *From which way on do you see that each line has a twin?*

Say it first. The twins at 2925.91 and 2923.74 cm⁻¹ stand 2.17 apart. The twin can be seen from $\delta_\text{max}$ = ______ cm on.

::: remark rem:ftr-what-is-measured (What is measured here, and what is not)
The *places* of the lines are measured [@plyler1960, Table 9]. Everything else is computed: the strength of the lines, their width of 0.15 cm⁻¹, the light of a rod at 1300 K, and the two signals. We added noise with a program, as if sixteen scans had been taken. No machine has written these numbers.
:::

::: lab lab:ftr-from-the-raw-signal (Make a spectrum yourself) {kind=data data=hcl-raw-signal materials="none"}

You need a computer with a spreadsheet, and about an hour. Without a computer, begin at step 5 and use the table below. The gas is numbers here.

::: figure fig:ftr-data-raw {fig=p5-12-data-raw-hcl width=1}
The numbers of `raw.csv` as a picture, with the four ways of the lab. The scale is in millionths of the spike of the empty machine. Behind the break it is a thousand times finer. Computed for this lab, with noise made by us.
:::

1. Open the file `raw.csv` of the data set `hcl-raw-signal`. Column A is the number of the reading, B the signal with the gas and C the one without, both in millionths of the spike. Which number stands in the first row of C, and why?
2. **Find the gas.** Make a column with B minus C. Look at the readings from 200 to 400, and then from 700 to 900. The second stretch is half a millimetre from the spike. What is different?
3. **Make the soft end.** For the way with $n$ readings, column D gets the weight $\tfrac12 + \tfrac12\cos(\pi A/n)$, and the first row gets a half, because the reading in the middle belongs to both sides. Begin with $n$ = 8192.
4. **Ask for one colour.** In a cell, write the wavenumber, for example 2925.8. The brightness with the gas is the sum of B times D times the trial wave: `=SUMPRODUCT(B2:B8193, D2:D8193, COS(2*PI()*F1*A2:A8193/15798))`, if the wavenumber is in F1. Do the same with C. The absorbance is minus the logarithm of the ratio. Compare it with the table. Then go on with other colours, and with $n$ = 16,384, 32,768 and 65,536.
5. **Draw.** Plot the four columns of the table into one graph, or by hand on paper with squares.
6. **Decide.** In which columns do you see two tops? In which one is there a deep valley between them?
7. **Heights.** Compare the highest number of each column. By what factor do they fall when the way is halved?
8. **Noise.** The second table shows a stretch where the gas has no line. Leave out the signs and add up the twenty numbers, once for one scan and once for the mean of sixteen. Divide the two sums. What did you expect? With a spreadsheet, do the same with all hundred places.

The absorbance in thousandths for four ways, from `spectra.csv`:

| cm⁻¹ | An eighth, 0.52 cm | A quarter, 1.04 cm | A half, 2.07 cm | All, 4.15 cm |
| ---: | ---: | ---: | ---: | ---: |
| 2922.8 | 15 | 4 | 2 | 2 |
| 2923.0 | 19 | 11 | 4 | 4 |
| 2923.2 | 22 | 24 | 7 | 6 |
| 2923.4 | 24 | 38 | 31 | 15 |
| 2923.6 | 26 | 48 | 75 | 83 |
| 2923.8 | 27 | 50 | 88 | 132 |
| 2924.0 | 28 | 43 | 49 | 29 |
| 2924.2 | 29 | 31 | 14 | 9 |
| 2924.4 | 32 | 18 | 6 | 5 |
| 2924.6 | 35 | 8 | 6 | 5 |
| 2924.8 | 40 | 6 | 5 | 5 |
| 2925.0 | 46 | 13 | 8 | 7 |
| 2925.2 | 52 | 33 | 11 | 10 |
| 2925.4 | 58 | 65 | 27 | 20 |
| 2925.6 | 63 | 100 | 96 | 55 |
| 2925.8 | 66 | 125 | 213 | 281 |
| 2926.0 | 66 | 126 | 222 | 318 |
| 2926.2 | 62 | 102 | 107 | 63 |
| 2926.4 | 56 | 67 | 30 | 20 |
| 2926.6 | 47 | 35 | 11 | 10 |
| 2926.8 | 38 | 14 | 7 | 6 |
| 2927.0 | 28 | 4 | 4 | 4 |

And the quiet stretch, in hundred-thousandths, the first twenty of the hundred places in `quiet.csv`:

| Scans | The absorbance at 2400, 2401 and so on up to 2419 cm⁻¹ |
| --- | ---------------------------------------------------------------- |
| 1 | 89, 67, 34, −7, −85, −65, −14, 254, −42, 82, 119, −112, 90, 62, −67, 88, −12, −35, −21, −14 |
| 16 | −9, −4, −17, 1, 3, 18, 30, −1, 23, 8, 17, −13, 5, 13, −32, −5, −29, 2, −23, −3 |

:::

## What we found {#sec:ftr-data-found}

Do your own work first.

::: figure fig:ftr-data-lengths {fig=p5-12-data-three-lengths width=1}
The table as curves, for all readings, a quarter of them and an eighth. The dots are the numbers of the table. Computed.
:::

**The first row** of C says 999,988 and not a million. That is the noise. In column B it is 998,331: the gas takes only a six-hundredth of all the light. So little is a whole band, if you look at all colours at once!

*Near half a millimetre* you find the first packet of small waves. All lines are in step again there, because they stand about 20 cm⁻¹ apart (@sec:ftr-where-is-the-gas).

**The twins.** With an eighth there is one hill with a gentle slope on its left side. With a quarter there are two tops, but the valley between them is not even at the ground. With a half and with all readings there are two separate lines. The rule says 0.46 cm. In truth 0.52 cm is not yet enough, and 1.04 cm is, because we used a soft end and because one twin is three times as high as the other.

**The heights** fall from 318 to 222, 126 and 66. (The table has steps of 0.2, so it just misses the top.) As soon as the machine is blunter than the line, half the way gives half the height.

**The noise.** The sums are 1359 and 256, and their ratio is 5.3. The law of the root says 4. Is the law wrong? Twenty places are few, and chance plays with them. In the file there are five groups of twenty, and they give 5.3, 4.5, 4.1, 1.6 and 1.9. All hundred together give 5266 and 1601, a ratio of 3.3. The number 4 is what you come near to when you take many places. A law about noise does not promise it for twenty.

**What the data say.** The way decides what you can separate, and the number of scans decides how quiet it is.

**What the data do not say.** How a real machine behaves. A real one has a plate that delays the colours by different amounts, a mirror that trembles, air with water in it. The library of the agency for the environment has signals with all of that [@epaftir2026]. Our lab does not need them.

**Change one thing.** Use half of the readings, but without the soft end: each weight is 1, and only the first row keeps its half. Before you compute: will the number at 2926.0 be larger or smaller than 222? And what do you get at 2924.6 and at 2925.0? (You get 360, and *less than zero* at both other places. These are the ears of @sec:ftr-windows.)
