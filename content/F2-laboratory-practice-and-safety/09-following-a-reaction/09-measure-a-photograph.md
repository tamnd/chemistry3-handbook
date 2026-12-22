---
title: Measure a photograph
---

**A lab on paper.** You need this page and a ruler with millimetres. If you like, take a computer with a spreadsheet too. No person has tested this page yet. A program measured the values under "Compare".

## The question

The uncertainty of 0.012 that we gave to a ruler came from a calculation. How much do *you* differ from yourself when you measure one plate five times? And how much do you differ from a program that looks at the same picture?

Write down your guess before you start: my five values for one spot will lie within ______ of each other.

::: lab lab:tlc-measure-a-photo (Measure a photograph) {kind=data data=tlc-photo}

@fig:tlc-lab-photo is the plate that you know from @sec:tlc-real-plate. Lane G is the one at the right. Nobody has told us which substances these are, and for this lab it does not matter.

::: figure fig:tlc-lab-photo {fig=f2-09-lab-photo-to-measure width=0.8}
A plate under the lamp, to be measured with a ruler. Photograph: Minciw20, Wikimedia Commons, CC0 1.0.
:::

1. Measure in lane G from the start line to the front, and from the start line to the middle of the spots a, b and c. Take the two pencil lines where they cross *this* lane. Read each length to a tenth of a millimetre if you can, and else to half a millimetre.
2. Compute the three values of $R_\mathrm{f}$. If you read this book on a screen, your lengths are other ones, and the quotients stay the same.
3. Cover your numbers. Do all of it again, until you have a table with five rounds. Do not look back between two rounds.
4. For each spot, compute the mean and the difference between the largest and the smallest value.
5. Now a mistake on purpose. The front is a crooked line. Take the way of the front where it crosses lane S, at the left, and compute spot a once more with it.
6. Ask somebody else to do one round, without your numbers. Is the difference between the two of you larger than your own spread?

:::

## Compare

Do your own work first.

**How the program did it.** The folder `data/F2/tlc-photo/` of this book has its numbers. For each spot the program takes the green ground away and computes the middle of the darkness. We chose by eye at which rows the pencil lines cross the lanes.

| Lane | a | b | c |
| --- | --- | --- | --- |
| S | | | 0.301 |
| E | 0.722 | 0.401 | |
| S+E | 0.714 | 0.412 | 0.302 |
| G | 0.734 | 0.422 | 0.313 |

- **You and yourself.** The front of lane G is about 54 mm above the start on the printed page. If you read each length to half a millimetre, one $R_\mathrm{f}$ is uncertain by about 0.010 to 0.012, and five rounds should lie within about 0.03. If yours lie much closer together, you have read better than half a millimetre, or you remembered the last round.
- **You and the program.** The program has the same trouble in another place: where does a spot end? We let it do the work three times, with a narrow, a middle and a wide edge. The middle moved by 4 pixels at most, which is 0.004. That is less than your ruler, but it is not zero.
- **The crooked front.** At the left the front lies 34 pixels lower than in lane G. With the front of lane S, spot a in lane G gets 0.757 and not 0.734. This one slip is twice as large as the error of the ruler, and no repetition will show it. @fig:tlc-lab-photo-result has it as an open ring.
- **The lanes among themselves.** Spot a lies at 0.722, 0.714 and 0.734, and the bars touch. For spots b and c, lane G is above the others by 0.01 to 0.02. Is that a difference? For one spot nobody would say so. But all three spots of lane G lie higher than their neighbours, and that points to one common cause. The pencil line may be a little too low there, or the camera saw the plate at a slant.

::: figure fig:tlc-lab-photo-result {fig=f2-09-lab-photo-result width=1}
What the program measured. The bars are what a ruler would add on the printed page. The open ring in the panel of spot a is lane G with the front of lane S.
:::

**What can you conclude?** The spots a, b and c are in lanes G and S+E at the same heights, within what can be measured here. So lane G *can* contain the same three substances. A better ruler would change nothing about this.

## Change one thing

- Do the same with lane E. Which spot is the hardest one, and why?
- Take a photograph of the page with a telephone, once from straight above and once at a slant, and measure both on the screen. How far does $R_\mathrm{f}$ move?
