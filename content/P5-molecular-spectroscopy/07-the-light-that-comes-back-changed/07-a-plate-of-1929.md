---
title: A Plate of 1929
---

**Not yet tested by a person.** A program measured the printed picture for us. No person has compared its numbers with the paper, and no reader has done this lab yet.

## The question

Franco Rasetti printed a picture of two plates in 1929, one of nitrogen and one of oxygen [@rasetti1929a]. On both sides of the lamp stand the turning lines. The bright lamp has covered the first ones, so nobody can see at which $J$ the comb begins.

Can you find out *how the teeth are numbered*, although the first ones are missing, and then the length of both bonds?

Write a prediction: For oxygen I think that the teeth that one sees have ______ $J$ (all, only even, only odd), and the test for it is ______.

This is a data lab, because nobody should repeat the measurement. It needs an ultraviolet lamp that harms eyes and skin, and a gas in a closed machine. The numbers are enough.

::: lab lab:ram-rasetti-1929 (Which teeth are these?) {kind=data data=rasetti-1929}

You need squared paper, a ruler and a calculator. The work takes about an hour.

The table has the distance between the two teeth of a pair, the left one and the right one, in steps of our picture. The pairs are counted from the first one that can be seen. The scale is known from lines of iron on the same plate [@kramida2024]: half the distance, times 1.728 for nitrogen and 1.538 for oxygen, gives cm⁻¹.

| Pair | Nitrogen | Oxygen |
| ---: | ---: | ---: |
| 1 | 68.7 | 50.1 |
| 2 | 87.1 | 62.9 |
| 3 | 105.7 | 79.2 |
| 4 | 123.4 | 92.6 |
| 5 | 141.6 | 108.0 |
| 6 | | 122.3 |
| 7 | | 138.3 |
| 8 | | 152.0 |
| 9 | | 167.1 |
| 10 | | 183.8 |

1. **A vibration first.** The new line of nitrogen stood at 22,374 cm⁻¹ with the violet line of the lamp, which has 24,705. (Section 1 said 24,712. That number comes from the wavelength in air, and this one is right for empty space.) With the blue line, 22,938, it stood at 20,598 [@rasetti1929]. Compute both shifts. Do they agree within the ten cm⁻¹ of the author?
2. **Steps.** For each gas compute the mean step from one pair to the next: last minus first, divided by the number of steps.
3. **The first gap in steps.** Divide the first distance by the mean step. You need no scale for this.
4. **Which numbers?** The law @eq:ram-turning-lines says that the line $J$ stands at $(J + \frac32)$ steps of the *full* comb. If only every second tooth is seen, this is $(J + \frac32)/2$ steps of the comb that you see. Make a list for $J$ = 4 to 8, and find the $J$ of the first pair for both gases.
5. **Wavenumbers.** Turn all distances into cm⁻¹. Draw them against $J + \frac32$, and draw the best straight line *through the point zero*. Its slope is $4\tilde B$.
6. **Wrong numbers.** Do the same for oxygen with a first $J$ that is larger by one. How well does the line fit now, and where does it miss?
7. **Lengths.** Compute both bonds with $R = 410.58/\sqrt{m_\mathrm{r}\tilde B}$ in pm.

:::

## What we found

Do your own work first.

*Task 1.* The shifts are 2331 and 2340, one more than in the table of Section 1, where Rasetti has 2330 and 2339. They agree. The vibration itself is 2330.

*Tasks 2 to 4.*

| | Nitrogen | Oxygen |
| --- | ---: | ---: |
| mean step | 18.22 | 14.86 |
| first distance in steps | 3.77 | 3.37 |
| the law for $J$ = 5 | 3.25 | **3.25** |
| the law for $J$ = 6 | **3.75** | 3.75 |
| the law for $J$ = 7 | 4.25 | 4.25 |

The first strong tooth of nitrogen on the print has $J$ = 6, so the strong ones are the *even* ones. The first tooth of oxygen has $J$ = 5, so here only *odd* ones exist. For oxygen 3.37 is not a good hit. But it is three times nearer to 3.25 than to 3.75.

::: figure fig:ram-lab-lines {fig=p5-07-data-lines-of-rasetti width=1}
The five strong teeth of nitrogen, measured on the print, against $J + \frac32$. The line goes through zero, and its slope gives $\tilde B$ = 1.98 cm⁻¹.
:::

*Task 5.* We get $\tilde B$ = 1.977 cm⁻¹ for nitrogen, and no point is more than 0.4 cm⁻¹ from the line. For oxygen we get 1.433, and the worst point is 1.3 cm⁻¹ away. Rasetti has 1.975 and 1.430. (If you do not force the line through zero, you get 1.967 and 1.426.)

::: figure fig:ram-lab-odd-even {fig=p5-07-data-odd-and-even width=1}
The ten teeth of oxygen with three different sets of numbers, which begin with $J = 4$, 5 and 6. The points are always the same ones, only shifted to the side. With odd numbers from 5 on the line goes through zero. With the even numbers it cannot.
:::

*Task 6.* This is the heart of the lab. With the first $J$ = 6 the points still lie on a straight line, as good as before. But this line does not go through zero. It misses by 5 cm⁻¹. And if you force it through zero, the points leave it by up to 3 cm⁻¹, on one side at the beginning and on the other side at the end.

*Task 7.* 110.4 pm for nitrogen, and 121.3 pm for oxygen.

**What the data say.** The numbers of the teeth can be found although the first ones are covered. The lamp itself is a tooth that everybody sees: it stands at zero. The even levels of oxygen are absent.

**What the data do not say.** *Why* they are absent. This has to do with the nuclei, and P6 Chapter 6 has the reason. The print also does not show the weak teeth of nitrogen. That they are there we know from the text of Rasetti, who had the plates themselves before him.

**How sure is it?** A small mistake in the scale changes $\tilde B$ but not the numbers $J$. This is why step 3 comes before the scale. The teeth of oxygen are extremely faint on the print, one or two steps of grey out of 255. No single one of them proves anything. Ten pairs with equal steps do.

**Change one thing.** Leave out the last five pairs of oxygen. Can you still say whether the numbers are odd? (The steps give 14.48 and the first gap 3.46, nearly in the middle between the two answers. The long comb is needed.)
