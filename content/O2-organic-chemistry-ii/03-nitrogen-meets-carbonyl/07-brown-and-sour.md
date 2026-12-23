---
title: Brown and Sour
---

**A lab on paper.** You need graph paper, a ruler and 40 minutes. No person has tested this page yet. The numbers were measured by five chemists and published in 2018 [@liu2018browning]. We read them from their graph, and a program did the measuring on the picture.

## The question

A sugar and an amino acid in water turn brown when they are kept hot. In Section 3.2 you had a model for the first step, and it has a roof with two ends. Does the brown colour follow the model?

::: lab lab:imi-brown-and-ph (Brown and sour) {kind=data data=O2/browning-ph}

Fructose and the amino acid histidine stood together in hot water. There were eight solutions with the same amounts, and only the pH at the start was different. At the end a photometer measured how much light of 420 nm each one stops. This number, the absorbance, is larger when the solution is darker.

| pH at the start | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --------------- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- |
| Absorbance at 420 nm | 0.145 | 0.164 | 0.265 | 0.406 | 0.442 | 0.477 | 0.644 | 0.708 |

**Your work.**

1. Draw the points, with the pH to the right and the absorbance upward. Is there a top?
2. The amino group of histidine has the number 9.12 [@iupac2026]. Compute with @eq:imi-free which part is free at pH 5, 7 and 9.
3. From pH 3 to pH 9 the free part grows. By which factor? By which factor does the colour grow?
4. Take the model of @der:imi-top-of-the-curve with a change of the slow step at pH 3. Where is its top for histidine? Where does its roof end on the right side?
5. Lay the model beside the points. At which pH do they go apart?
6. Write down two reasons why the colour does not have to follow the first step.

:::

## Compare

Do your own work first. @fig:imi-lab-brown has the graphs.

::: figure fig:imi-lab-brown {fig=o2-03-browning-and-ph width=1}
Left, the measured colour against the pH at the start [@liu2018browning]. The thin lines show how far three experiments differ. Right, the model of the first step and the free part of the amine, both as parts of their own largest value and on a scale of powers of ten.
:::

- **The points.** The colour grows from each pH to the next. There is no top between 3 and 10. The steepest pieces are from 4 to 6 and from 8 to 9.
- **The free part.** At pH 5 it is $7.6 \times 10^{-5}$, at pH 7 it is 0.75 %, and at pH 9 it is 43 %.
- **The factors.** From pH 3 to 9 the free part grows about 570,000 times. The colour grows 4.4 times.
- **The model.** Its top is at $(9.12 + 3)/2 = 6.1$. The roof goes on to about pH 8. At pH 9 the model is at 57 % of the top, and at pH 10 at 12 %.
- **Where they part.** Between pH 4 and pH 8 the model is flat within 10 %, and the colour grows by a factor of 2.9. At pH 9 and 10 the model falls, and the colour still grows.

**What can you conclude?** More free amine goes along with more brown. But the brown colour is not the rate of the first step. The colour comes at the end of a long way with many steps, and a base can speed up some of the later ones. Fructose is also a ketone, and most of it is a ring, so its own first step may depend on the pH in another way. And the pH did not stay: such a mixture gets more acidic while it turns brown. The numbers of the first row belong to the start only.

So the data do not refute the model, and they do not support it. They ask another question. This happens often, and it is worth more than a graph that fits by chance.

**How good are the numbers?** Reading from the picture costs about ±0.003. The five chemists did each experiment three times, and the thin lines in @fig:imi-lab-brown show how far the three differ: ±0.004 at pH 3 and ±0.065 at pH 10. So between pH 9 and pH 10 the growth is not sure. Another thing is larger still. The same paper has the same mixture in other rows of tests, with other values. So compare the numbers *within* this row, and do not carry them to another one.

## Change one thing

You may ask the five chemists for one more row of numbers. Which one tells you the most about the *first* step? (Not the colour, for it is the end of the way. You want to know how much sugar and how much amino acid are gone. The paper has this too: little is gone at pH 3 to 5, and from pH 6 to 10 it is more each time. But this was counted after days, when much else had happened. So ask for the loss after a *short* time, at each pH, in a buffer that keeps the pH.)
