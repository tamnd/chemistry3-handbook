---
title: The Roll Call
---

## A photograph with a staircase {#sec:irb-staircase}

It is an evening in the spring of 1914, in Oxford. Radium has a weight and a place by now. But the table itself is in trouble. Between barium and tantalum stand the rare earths, a crowd of metals so much alike that nobody can say how many there are. Cobalt and nickel stand in the wrong order, if you ask the balance. And is there room for a new metal between molybdenum and ruthenium? The weights cannot tell. They go up in steps of one, of three, sometimes of nearly none.

Henry Moseley is 26. The year before, in Manchester, he put one metal after the other into a glass tube and let fast electrons hit it. Each metal then sends out X-rays. He let the rays fall on a crystal, and behind the crystal stood a photographic plate. The crystal throws each wavelength out at its own angle, as a prism does with colours.

::: figure fig:irb-spectra {fig=f6-11-spectra-of-1913 width=1}
Moseley's photographs of 1913, put one under the other [@moseley1913]. Each strip belongs to one metal, and the brass at the foot shows two. Long waves are at the right. The two lines step to the left from metal to metal. The thin extra lines of cobalt and nickel come from other metals in the samples, as he says himself.
:::

Look at @fig:irb-spectra as he looked at it. Each metal has two lines, and only two. A spectrum in visible light has hundreds. And there is a staircase: from one metal to the next both lines take a step, and the steps look even. One step is too large. There a metal is missing in his row.

::: definition def:irb-x-ray-line (X-ray line)
An **X-ray line** is radiation of one wavelength that the atoms of an element send out when fast electrons or other rays hit it. The strongest line of the group with the shortest waves is called Kα, and the strongest line of the next group is called Lα. Their wavelengths depend on the element and hardly at all on the compound in which it stands.
:::

## From a line to a place {#sec:irb-line-to-place}

A picture is not yet a law. Moseley took the wavelength λ of the strongest line and computed a number from it, which he called Q. For the K line, with λ in ångström as he printed it, his rule comes to

$$Q = \sqrt{\frac{\qty{1215.2}{}}{\lambda}}.$$

(One ångström, written Å, is 0.1 nanometre. The number 1215.2 is made of a constant that everybody knew from the light of hydrogen.) Now see what comes out. Calcium gives 19.00, titanium 20.99, vanadium 21.96, chromium 22.98, manganese 23.99, iron 24.99. These are whole numbers, as near as he could measure. Nobody had put whole numbers in.

::: figure fig:irb-line-to-number {fig=f6-11-line-to-number width=1}
The way from a line to a place. You need no weight and no chemistry for it, and you do not need the pure element.
:::

Calcium is the twentieth element of the table, and its Q is 19. Titanium is the twenty-second, and its Q is 21. So the place N is one more than Q:

$$N = Q + 1.$$

From yttrium on the K rule begins to stray, and for silver Q is already too large by 0.6. So for the heavy metals he used the L line. There the rule is a little less neat, $N = 7.4 + 81.0/\sqrt{\lambda}$, and it tells neighbours apart.

::: example ex:irb-q-of-copper (Copper answers)
Moseley's line of copper has 1.549 Å. Which place does copper have? And what does the value of today, 1.541 Å, give?

$$Q = \sqrt{\frac{\qty{1215.2}{}}{\qty{1.549}{}}} = \sqrt{\qty{784.5}{}} = \qty{28.01}{}, \qquad N = \qty{28.01}{} + 1 = \qty{29.01}{}.$$

Copper has the place 29. With 1.541 Å you get $Q = 28.08$ and $N = 29.08$. That is still 29.

*Check:* the neighbours nickel and zinc have their lines at 1.662 Å and 1.445 Å. A step to the next place changes λ by about 0.1 Å, and the two measurements of copper differ by 0.008 Å. So a mistake of one place is out of the question. *Odd, is it not:* the better value lies further from the whole number. The rule is a good approximation and no more than that. It is good enough to count with.
:::

What does such a number count? He gives the answer and says from whom he has it. Ernest Rutherford had shown that an atom has a small nucleus with a positive charge. Antonius van den Broek had proposed that this charge goes up by one unit from place to place. Then the number of the place is the charge of the nucleus. So the table is a list ordered by a count, and the weight goes along with it nearly always. Nearly.

::: figure fig:irb-cobalt {fig=f6-11-cobalt-before-nickel width=1}
Two witnesses on cobalt and nickel, with his numbers. By weight nickel comes first: 58.68 against 58.97. By the line cobalt comes first: 27 against 28. The chemists had put cobalt first for the sake of its salts, against the balance. Now they had a measurement on their side.
:::

## Who does not answer? {#sec:irb-who-does-not-answer}

Now the evening in Oxford. He has more than thirty new elements on his list. A teacher calls the roll from 13 to 79, and each element says "here" with a line. Three times nobody answers.

::: figure fig:irb-roll-call {fig=f6-11-three-places-empty width=1 interactive=roll-call}
The places from 13 to 79, as the paper of 1914 leaves them. Full squares: a line was measured. Light squares: an element was known, and its line was not in the tables. Three squares have no element: 43, 61 and 75. Move the slider and call a place. The figure gives you the line that the rule foretells: the K line up to silver, and the L line after it.
:::

He writes it down in the calmest way:

<!-- chb:allow W002 a quotation, word for word -->
> three, and only three, more elements are likely to exist between Al and Au. As the X-ray spectra of these elements can be confidently predicted, they should not be difficult to find.
>
> [@moseley1914, page 712]

Read the little word "only" again. Mendeleev could say that a place was empty. He could not say how many places there are. For this you must be able to count. From this day on nobody could offer a new rare earth unless there was a number left for it.

::: example ex:irb-two-lines-for-gaps (Three letters to the unknown)
Where would you look for the lines of the places 43, 61 and 75?

For 43 turn the K rule round: $\lambda = 1215.2/(N-1)^2 = 1215.2/42^2 = 0.689$ Å. For the two heavy ones turn the L rule round: $\lambda = 6562/(N - 7.4)^2$.

| Place | Rule | Line foretold | Line of today |
| --- | --- | --- | --- |
| 43 | K | 0.689 Å | 0.675 Å |
| 61 | L | 2.28 Å | 2.28 Å |
| 75 | L | 1.44 Å | 1.43 Å |

*Check:* the K line of 43 must lie between those of molybdenum and ruthenium, his 0.721 Å and 0.638 Å, and it does.

*A trap:* why not take the K rule for place 75 too? It gives $1215.2/74^2 = 0.222$ Å. Today we know that a line of 0.222 Å belongs to place 72 [@nistxray2026]. The K rule was tested on light metals, and for heavy ones it goes astray. Moseley saw the beginning of this and wrote it down. Use a rule where it has been tested.
:::

Was he right? He was right about these three. But he took another thing from the chemists of his day. An Austrian master of the rare earths, Carl Auer von Welsbach, had written that thulium was two elements. Moseley gave it two places on his sheet, and so every place between erbium and tantalum was taken. There was one thulium only. When it lost its second place, number 72 stood empty, and in 1923 Dirk Coster and George de Hevesy in Copenhagen reported the metal that fills it, hafnium. They had found it with an X-ray line [@costerhevesy1923]. The rule was better than the list that he fed it with.

::: check chk:irb-empty
A sample from a mineral of zirconium gives a line at 1.570 Å, and you know that it is an L line. (a) Compute N. (b) Which neighbours must you exclude, and where are their lines? (c) What would you still like to see before you print the word "new"?
:::

::: figure fig:irb-check-empty {fig=f6-11-check-empty width=1}
For @chk:irb-empty. The line of the sample, and the L rule from place 68 to place 78.
:::

## The empty places after him {#sec:irb-after-him}

Now leave the evening in Oxford and go forward 33 years. Moseley did not see any of this. The war began in that summer, he joined the army, and he was killed at Gallipoli on 10 August 1915, at 27 [@nistmoseley2024].

::: figure fig:irb-who-filled {fig=f6-11-who-filled-them width=1}
The empty places and the people who filled them. The places 85 and 87 lie beyond gold, where his list of 1914 ended.
:::

Place 75 was filled in 1925. Ida Tacke, Walter Noddack and Otto Berg in Berlin saw its lines and called it rhenium. Three years later the Noddacks, who had married, had a gram of it out of 660 kilograms of ore [@gdchnoddack2026]. In the same paper stood a second element, for place 43, with the name masurium. Again there were weak lines on a plate. This time nobody else could see them, and no weighable amount ever came.

::: figure fig:irb-masurium {fig=f6-11-masurium-claim width=1}
Two claims of the same people in the same year. Put your finger on the row in which they part.
:::

You know this from Marie Curie: a trace, and then the proof. Rhenium went the whole way. Masurium stayed at the trace. Element 43 was found in 1937 in Italy by Carlo Perrier and Emilio Segrè [@segre1959]. They had taken it out of a used part of a machine for fast nuclei that had come by post from California. It falls apart by itself, and so does every other kind of element 43 [@wikipediatechnetium2026]. Was the claim of 1925 a swindle? Nothing speaks for that. Three good people saw a faint line where they expected one, and they were not able to bring the second leg.

Place 61 was the last. It was filled in 1945 with a radioactive element that was made and not mined, and this was printed in 1947 [@wikipediapromethium2026]. For 33 years the roll had been called, and the empty places had been the right ones.
