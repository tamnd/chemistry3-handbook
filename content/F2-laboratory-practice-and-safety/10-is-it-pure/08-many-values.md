---
title: One solid, many values
---

**A lab on paper.** You need a computer with a spreadsheet, or a pencil and a ruler. No person has tested this page yet. We computed the numbers under "Compare" with a program.

## The question

You look up the melting point of a solid in ten places and find ten numbers. Which one is right? Before you answer, look at the numbers themselves. Some solids make all their sources agree, and others do not.

::: lab lab:mel-many-values (Six white solids in 75 sources) {kind=data data=melting-points}

The folder `data/F2/melting-points/` has 75 printed melting points of six white solids. Each row names the list, the book or the catalogue from which the value comes. Two collections brought them together: one that three chemists put into the public domain in 2014 [@bradley2014], and the pages of PubChem [@pubchem2026]. Here is what the rows say in short.

| Solid | Values | All values, °C |
| --- | --- | --- |
| benzoic acid | 19 | 122 seven times, 122.35 twice, 122.4 five times, 122.5, 123 three times, "121.5 to 123.5" |
| cinnamic acid | 6 | 133 five times, 135 |
| urea | 9 | 132.7 four times, 134, 135, 136, "132 to 135", "132.7 to 135" |
| aspirin | 18 | 135 thirteen times, 138, 138.5, 139, 142 twice |
| salicylic acid | 18 | 157 twice, 157.2, 158 four times, 159 seven times, 159.5, 160, 161 twice |
| sucrose | 5 | 185.5, 188, "160 to 186" three times |

**Your work.**

1. **Draw them.** One line of degrees for each solid, and one dot for each value. A range becomes a bar.
2. **How far apart?** For each solid write down the lowest and the highest number. Order the six solids by the distance between them.
3. **Why these two?** The two solids at the end of your list have something in common, and you can read in @sec:mel-break what it is. Look into the column `words` of the file as well.
4. **Thirteen to five.** For aspirin 13 sources say 135 °C, and five say something higher. Is 135 °C right because it has the majority? Look at the names of the sources.
5. **An odd number.** Three rows for aspirin say "275 °F". Turn 135.0 °C into °F yourself. What do you learn about the way in which this number was made?
6. **Your own tube.** A white solid melts at 157 to 158 °C in your block. The table says 159 °C for salicylic acid. Name two reasons why the solid can still be salicylic acid, and the experiment that decides.

:::

## Compare

Do your own work first.

- **The order.** Benzoic acid and cinnamic acid spread over 2 degrees, urea and salicylic acid over 4, aspirin over 7, and sucrose over 28. @fig:mel-lab-six-solids has the picture.

::: figure fig:mel-lab-six-solids {fig=f2-10-lab-six-solids width=1}
75 printed values of six solids. A dot is a single number and a bar is a printed range. The values are rounded to whole degrees, and equal ones are stacked. Data: [@bradley2014; @pubchem2026].
:::

- **Two that break.** Aspirin and sucrose both fall apart at the temperature at which they melt. Three rows for sucrose say "decomposes", and one row for aspirin says "rapid heating". What such a source prints depends on how fast somebody has heated.
- **The majority.** Thirteen votes are not thirteen measurements. Two of the sources name the Merck Index, a handbook of chemists, and others are databases, which take their values from somewhere as well. Nobody can tell from the table how many people have melted aspirin themselves. The five higher values are not mistakes for this reason. The maker of an instrument measured a start of the melting at 138.5 °C, with 7 °C in a minute [@netzsch135].
- **275 °F.** $135.0 \times 1.8 + 32 = 275.0$, without a remainder. It is the number 135 °C once more in another coat. A person who counts sources would have counted it three times.
- **Your own tube.** Your thermometer may read a degree too low, and the values in the table themselves go from 157 to 161 °C. A tube with salicylic acid from a good bottle in the same block, and a third one with the mix, decide it.

**What can you conclude?** A spread of values tells you something about the solid, and something about the people who copy. If you write down a melting point for others, give them the range, the speed of heating and what the thermometer showed for a known solid. Then your number is a measurement and not a vote.

## Change one thing

- The file `extract/count.csv` counts all 20,016 substances of the open collection in steps of 2 °C. How many melt from 156 up to 162 °C? We count 506. So how much does "it melts like salicylic acid" say?
- Leave out each value that you believe to be a copy. How many are left for benzoic acid, and does the middle move?
- Take the melting point of ice from three sources, a school book, a web page and the label of a thermometer. Why do they agree so well?
