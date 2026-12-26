---
title: Three Records of Caffeine
---

This lab is on paper. Three lists of numbers, a table with four masses and a calculator are all that you need. **Not yet tested by a person.** The results at the end are from our own computation.

## What has left, and which pair is the best? {#sec:msp-record-lab}

::: lab lab:msp-caffeine-record (The losses of caffeine) {kind=data data=three-spectra}

You need the three files in `data/F5/three-spectra/extract`, or @fig:msp-data-lab-record. The files are records of MassBank, made at Eawag with an electrospray, and free for all with the name of the source (CC BY) [@eawagcaffeine]. Each file has a head with the settings, and below it the list of the peaks. Take about an hour.

| Atom | C | H | N | O |
| --- | ---: | ---: | ---: | ---: |
| exact mass in u | 12.000000 | 1.007825 | 14.003074 | 15.994915 |

1. **Predict.** The same ion is broken with a soft, a middle and a strong push. In which record will 138 have the largest share of all ions?
2. **Read the head.** Find the source, the analyser, the setting of the resolution and the energy of the collision in one of the files. Which of the five boxes does each line belong to?
3. **The losses.** In the middle record compute $195 \to 138$ and $138 \to 110$, and in the strong record $138 \to 123$. Use all decimals.
4. **The atoms.** Find a formula for each loss with the table above. Look at $\ce{C2H3NO}$, $\ce{C3H7N}$, $\ce{CO}$, $\ce{C2H4}$, $\ce{CH3}$ and $\ce{NH}$. Which of them fit within 0.001?
5. **The shares.** Add up all peaks of each record. Which share has 138, and which share has 110?
6. **The choice.** You may watch two pairs, and you want them both strong. Which energy do you take?
7. **The other instrument.** A colleague with three sets of rods finds other heights with "60 percent". Is one of you wrong?

:::

::: figure fig:msp-data-lab-record {fig=a3-10-data-lab-record width=1}
The sheet of the lab. The peaks are from the three records; a peak with less than 1 percent of the tallest one is left out. The empty places are for you.
:::

## What we found {#sec:msp-record-results}

These are our own results. Do yours first.

- *The head.* The electrospray is the source. The analyser and the setting 7,500 belong to the selector. The energy of the collision belongs to neither of them: it sits in a second sample box, the cell with the gas.
- *The losses.* 57.0215, 27.9950 and 15.0234.
- *The atoms.* $\ce{C2H3NO}$ has 57.0215, and $\ce{C3H7N}$ has 57.0578, which is 0.036 too much. $\ce{CO}$ has 27.9949, and $\ce{C2H4}$ has 28.0313. $\ce{CH3}$ has 15.0235, and $\ce{NH}$ has 15.0109. So the three losses are $\ce{C2H3NO}$, $\ce{CO}$ and $\ce{CH3}$.
- *The shares.* 138 has 4 percent in the soft record, 61 percent in the middle one and 37 percent in the strong one. 110 has 0, 7 and 17 percent.
- *The choice.* If you need only the pair with 138, take the middle energy. If both pairs have to be strong, an energy between the middle and the strong one is the better one.
- *The other instrument.* Nobody is wrong. Another gas, another length of the cell and other fields give other heights at the "same" setting. The masses of the pieces are the same everywhere. So the *places* of the bars can be compared between instruments, and their *heights* only with care.

**What the data do not tell.** In each record the tallest bar is set to 999. So you cannot see in which record *more* ions arrived. A share of 61 percent of a few ions can be less than 37 percent of many. To choose an energy for real, one compares the counts of one instrument on one day.

*How good are the numbers?* The masses in the three records differ by 0.0002, and the computed ones lie in between. For the heights the records give no error. We take our shares as good to some percent, and the choice between 61 and 37 stands on safe ground.
