---
title: Moseley's own numbers
---

Somebody hands you a table with the names of metals and one number for each. Three things may have gone wrong with it. A digit is wrong. A name is wrong. Or a whole element is missing, and nobody has noticed. Which of the three can you find with a straight line? Decide before you read on.

You can try it on the table that Moseley printed in 1914. All three are in it.

**A lab on paper.** You need the tables below, a calculator that takes roots, squared paper and a ruler. A spreadsheet does the same work faster. The numbers were typed from pictures of the printed pages, and a small program computed our results. No person has done the lab yet.

## Do it yourself {#sec:nuc-lab-do-it}

The wavelengths are so short that we give them in picometres. The root of the frequency is
$$ \sqrt{\nu} = \sqrt{\frac{c}{\lambda}}. $$
With $\lambda$ in pm and the root in $10^8\,\sqrt{\text{Hz}}$, this is $173.1/\sqrt{\lambda}$. For calcium it gives $173.1/\sqrt{336.8} = 9.43$, as in @sec:nuc-a-line-that-counts. Two digits after the point are enough.

::: lab lab:nuc-moseley (Check the work of a famous man) {kind=data data=moseley-1914}

**Table A.** The strong and the weak line of the first family [@moseley1914, Table I], with the atomic weights in use at that time [@moseley1913, Table I].

| Metal | Place | Weight of 1913 | Strong line, pm | Weak line, pm |
| --- | --- | --- | --- | --- |
| Ca | 20 | 40.09 | 336.8 | 309.4 |
| Ti | 22 | 48.1 | 275.8 | 252.4 |
| V | 23 | 51.06 | 251.9 | 229.7 |
| Cr | 24 | 52.0 | 230.1 | 209.3 |
| Mn | 25 | 54.93 | 211.1 | 181.8 |
| Fe | 26 | 55.85 | 194.6 | 176.5 |
| Co | 27 | 58.97 | 179.8 | 162.9 |
| Ni | 28 | 58.68 | 166.2 | 150.6 |
| Cu | 29 | 63.57 | 154.9 | 140.2 |
| Zn | 30 | 65.37 | 144.5 | 130.6 |

**Table B.** The strong line of the second family, for fifteen of his metals [@moseley1914, Table II]. The places are left out, because you will find them.

| Metal | Line, pm | Metal | Line, pm | Metal | Line, pm |
| --- | --- | --- | --- | --- | --- |
| Nb | 574.9 | Nd | 238.2 | Er | 179.0 |
| Mo | 542.3 | Sm | 220.8 | Ta | 152.5 |
| Ru | 486.1 | Eu | 213.0 | W | 148.6 |
| Rh | 462.2 | Gd | 205.7 | Os | 139.7 |
| Pd | 438.5 | "Ho" | 191.4 | Ir | 135.4 |

**Your work.**

1. **Two rulers.** Compute the root for the strong line of the ten metals in Table A. Plot the roots over the place, and draw the straight line from calcium to zinc. Then plot the same roots over the weight, and draw the line from calcium to zinc again. How far do the other eight points miss each line? Which metal is the worst?
2. **The second column.** Compute the root for the weak line and plot it over the place. One metal does not fit. Which one? What wavelength would put it on the line?
3. **Number the steps.** Compute the roots of Table B. In all of this table one place is a step of about 0.21. Niobium has the place 41. Divide each step by 0.21, round it to a whole number, and so give a place to each metal, up to iridium.
4. **The empty places.** Which numbers between 41 and 47 and between 60 and 77 have no metal? Compare with a periodic table of today. Which of these elements were unknown in 1914? @sec:nuc-the-empty-places helps you.
5. **Foretell.** Take the mean of the roots on both sides of the places 43, 61 and 75, and compute the three wavelengths.
6. **Read the label.** What does your periodic table have at the place of the metal that Moseley called holmium? The line of dysprosium has been measured at 190.9 pm and that of holmium at 184.5 pm [@nistxray2026]. What was in his tube?

:::

## Compare {#sec:nuc-lab-compare}

Finish your own work first.

**Step 1.** The roots go from 9.43 at calcium to 14.40 at zinc. Over the place, the worst metal is nickel, and it misses the line by 0.02. Over the weight, the worst is vanadium with 0.68. One place is a step of 0.50, so the weight is wrong by more than a whole place. @fig:nuc-lab-two-rulers has all ten misses.

::: figure fig:nuc-lab-two-rulers {fig=p1-04-lab-two-rulers width=1}
How far each metal misses the line from calcium to zinc, in $10^8\,\sqrt{\text{Hz}}$, on the same scale. (a) Over the place. (b) Over the atomic weight that was in use in 1913.
:::

**Step 2.** It is manganese. Its root is 12.84, and the mean of its neighbours chromium and iron is 12.50 (@fig:nuc-lab-second-line). For this root the wavelength must be about 191.9 pm. The table says 181.8. Do you see it? One digit is wrong, an 8 for a 9. In his paper of 1913 the same line stands at 191.8 pm [@moseley1913, Table I]. So the plate was good, and the slip must have come later, somewhere between his notebook and the press.

::: figure fig:nuc-lab-second-line {fig=p1-04-lab-second-line width=0.8}
The weak line of the ten metals as the paper of 1914 prints it. The ring is manganese with the wavelength of the paper of 1913.
:::

**Step 3.** The first column has the roots 7.22, 7.43, 7.85, 8.05 and 8.27. The second has 11.22, 11.65, 11.86, 12.07 and 12.51. The third has 12.94, 14.02, 14.20, 14.65 and 14.88. The steps are close to 1, 2, 1, 1, 14, 2, 1, 1, 2, 2, 5, 1, 2 and 1 places. The one from tantalum to tungsten is the worst: 0.86 of a place. So the first five metals have the places 41, 42, 44, 45 and 46. Then come 60, 62, 63, 64, 66 and 68, and at the end 73, 74, 76 and 77.

The long step from palladium to neodymium should make you careful. We divided it by 0.21 and got 14.05. With 0.20 it would be 15, and all places after it would be wrong by one. The other metals of his table lie in between and make the bridge safe.

**Step 4.** Empty are 43, then 61, 65, 67, 69, 70, 71, 72 and 75. Most of them were known, and only their lines are not in the table. Four were unknown: 43, 61, 75 and also 72, which Moseley's list did not show as empty. Your line cannot tell the two kinds apart. It says "here is a place", and a chemist must say whether something has been found for it. @fig:nuc-lab-number-the-steps shows this piece of the line.

::: figure fig:nuc-lab-number-the-steps {fig=p1-04-lab-number-the-steps width=1}
The roots of ten metals over the places of step 3. Rings are places with no line in the table. The large ones belong to elements that were unknown in 1914.
:::

**Step 5.** The mean roots 7.64, 11.44 and 14.43 give 513 pm, 229 pm and 144 pm. Today the tables have 511.5, 228.2 and 143.3 pm [@nistxray2026]. The first of these, for technetium, is itself read from a curve between its neighbours, so that line is a forecast to this day. The three elements are technetium, promethium and rhenium. You were right to half a percent, before anybody had a grain of them.

**Step 6.** At 66 stands dysprosium. Moseley had 191.4 pm. This is 0.3 percent longer than the line of dysprosium and 3.7 percent longer than that of holmium. So the metal in the tube was dysprosium, whatever the bottle said. In his list the two names have changed places, as @fig:nuc-lab-names-and-numbers shows. These two metals are so alike in their chemistry that it is easy to take one for the other.

::: figure fig:nuc-lab-names-and-numbers {fig=p1-04-lab-names-and-numbers width=1}
The places 64 to 73 with the names of 1914 [@moseley1914, p. 709] and those of today [@ciaaw2026]. Moseley wrote Ds for dysprosium. He believed that thulium was two elements, and so the names after it slid to the right, over the place of hafnium.
:::

## When can you believe a number? {#sec:nuc-lab-believe}

Look back at your answer. The line finds the wrong digit, because the neighbours know where the point should be. It finds the missing element, because a place stays empty. It cannot find the wrong name. An X-ray line gives a number, and the name comes from the person who filled the tube. The places that the line gives have stood until today. The names were the weak part.

There is one more thing that the line does not tell you. In step 5 all three of your results were too long, by 0.3 to 0.5 percent. This is not your mistake. The lines that Moseley measured in this family are too long by 0.3 to 0.7 percent as well, in all eight metals that we compared (@fig:nuc-lab-second-ruler). A probable reason is his ruler. The crystal serves as the ruler for the waves, and with a wrong distance between its layers all wavelengths are wrong by the same factor. Make all of them half a percent longer, and all roots shrink by a quarter of a percent. The line stays as straight as before.

::: figure fig:nuc-lab-second-ruler {fig=p1-04-lab-second-ruler width=0.85}
By how many percent the wavelengths of the second family in [@moseley1914] are longer than those of today [@nistxray2026]. The line that he called holmium is compared with dysprosium. No dot lies below zero.
:::

So a good fit has two meanings that you must keep apart. It says that the points agree with each other. It does not say that they agree with nature. For that you need a second ruler.

## Change one thing {#sec:nuc-lab-change}

- Argon is not in the table, because it is a gas. Chlorine has its strong line at 475.0 pm and potassium at 375.9 pm. Find the line of argon at the place 18. (We get 421 pm.) Argon is heavier than potassium. What would have happened to the line if the weight had been the ruler?
- Suppose the plate of iron had been read wrongly, so that iron looked half a place too high. By how many percent would its wavelength have to be wrong? Is this likely, when the ten points scatter by a small fraction of a percent?
- Take the weights of today instead of those of 1913. Does the second graph of step 1 become a straight line?
