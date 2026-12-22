---
title: The gas that halves every minute
---

**A lab on paper.** You need the table below, graph paper and a calculator, or a spreadsheet. The numbers come from a reprint of the paper on the web, and nobody has compared them with the printed page of 1900 yet.

## The question

Thorium oxide is a white powder, and it is radioactive. In 1899 Ernest Rutherford measured its radiation, and the numbers would not stay still. It was enough that somebody opened a door at the far end of the room [@rutherford1900]. Something left the powder and drifted away with the air. He called it the emanation. Today we know that it is a gas, radon-220.

@fig:lgs-emanation-setup shows how he followed it. A slow stream of air carried the emanation into a metal cylinder. Its radiation made the air in there conduct, so a small electric current could pass to a rod in the middle. After some minutes the current was steady. Then he stopped the air. Nothing new came in, and what was there decayed. He read the current again and again, and he gives it as a share of the steady one.

::: figure fig:lgs-emanation-setup {fig=f1-02-emanation-setup width=1}
The experiment of 1900, drawn after the words of the paper and not to scale. The paper box holds the powder back and lets the gas through. The current between the cylinder and the rod shows how much of the gas is still there.
:::

What is the half-life of this gas? Tables of today give 55.8 s, with an uncertainty of 0.3 s [@lnhb]. Do the eight points agree with it? If they do not, is it the scatter of the points, or is there an effect that all the points share?

::: lab lab:lgs-emanation (The emanation of 1900) {kind=data data=rutherford-1900}

This is work with numbers only. Thorium oxide and its gas are radioactive, and no part of the experiment belongs in a home.

| Time, s | 0 | 28 | 62 | 118 | 155 | 210 | 272 | 360 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | 1 | 0.69 | 0.51 | 0.23 | 0.14 | 0.067 | 0.041 | 0.018 |

@fig:lgs-emanation-1900 shows the table as a picture.

::: figure fig:lgs-emanation-1900 {fig=f1-02-emanation-1900 width=1 interactive=emanation-1900}
The eight points of 1900 on two papers, with a first guess of 50 s for the half-life. The guess falls too fast. On the web you can change it.
:::

**Your work.**

1. **The guess.** Plot the points on ordinary paper. Read the time at which the current has fallen to one half, and the time at which it has fallen to one quarter. What is your first half-life?
2. **The other paper.** Calculate $\ln$ of each current, and plot it against the time. Lay a ruler along the points. Is there an arch in what is left over, or do the points jump?
3. **Two points.** Take the first and the last point only, and get the half-life from them.
4. **All points.** Fit a line and get $k$ with its uncertainty. Turn it into a half-life. The relative uncertainty of the half-life is that of $k$.
5. **How firm is it?** Fit again without the last two points. How far does the half-life move?
6. **A rest that does not decay.** Suppose the instrument always shows a small current of 0.006, even without any gas. Take 0.006 away from each reading and fit again.
7. **Your judgement.** How many uncertainties are there between your half-life and 55.8 s? Is it scatter?

:::

## The formulas that you need

For $n$ points $(x_i, y_i)$ with the means $\bar{x}$ and $\bar{y}$, the best line has the slope

$$ m = \frac{\sum_i (x_i - \bar{x})(y_i - \bar{y})}{\sum_i (x_i - \bar{x})^2}. $$ {#eq:lgs-lab-slope}

The residuals $d_i$ are what is left of the points when the line is taken away. They give the uncertainty of the slope:

<!-- chb:allow U003 the points are written as pure numbers, as in the formula before -->
$$ u(m) = \sqrt{\frac{1}{n-2}\,\frac{\sum_i d_i^2}{\sum_i (x_i - \bar{x})^2}}. $$ {#eq:lgs-lab-slope-error}

A spreadsheet has both in the function LINEST. This uncertainty knows about the scatter of the points, and about nothing else.

## Compare

Do your own work first. We found these numbers.

- **The guess.** The current is close to one half at 62 s, and it passes one quarter before 118 s. So the half-life is about one minute. That is also what the paper says.
- **The other paper.** The logarithms are 0, $-0.37$, $-0.67$, $-1.47$, $-1.97$, $-2.70$, $-3.19$ and $-4.02$. They fall along a line (@fig:lgs-emanation-line). The rests go up to 0.2. That is 20 % of a reading, more than ten times what we saw for the water. And they do not jump. The first three are positive, the next four are negative, and the last one is positive again. So the points may lie on a curve that bends upwards a little.
- **Two points.** They give 62.1 s.
- **All points.** $k = \qty{0.01145}{1/s}$ with an uncertainty of 0.00042, which is 3.7 %. The half-life is 60.6 s, with an uncertainty of 2.2 s.
- *Without the last two points* the half-life is 53.8 s, with an uncertainty of 1.3 s. It has moved by three times what the first fit allows. The low points shout.
- *With a rest current of 0.006* it is 55.8 s, the value of today.

::: figure fig:lgs-emanation-line {fig=f1-02-emanation-line width=1}
The logarithms of the eight currents with the best line, which has a half-life of 60.6 s. The dashed line has the half-life of today, 55.8 s, and starts at the first point. Below is what is left of the points when the best line is taken away.
:::

**So is it scatter?** The gap is 4.8 s, about two uncertainties. With eight points, chance gives a gap like that about once in 13 experiments. That is rare, and it is not rare enough to be sure.

A shared effect is possible too. But not every one would do. Think through what each of these does to the line:

| Effect on all points | What the line does | The half-life |
| --- | --- | --- |
| He starts his watch 3 s late, each time by the same | It moves to one side | Stays |
| The instrument shows 10 % too much | It moves up | Stays |
| Some of the gas gets out through the holes | It gets steeper | Too short |
| A rest current that does not decay | It bends, and its end is lifted | Too long |

Only the last one goes in the right direction. Could there have been such a rest? Before the gas arrived the needle did not move, says the paper. But on its last page Rutherford reports something new. The emanation makes things around it radioactive, and this lasts for days. The wall of his cylinder may have been such a thing.

And did the rest of 0.006 not give 55.8 s? Be careful here. We *chose* 0.006 so that it would. With 0.009 the points lie even nearer to a line, and then the half-life is 53 s. A number that you choose to get an answer is no proof of the answer. The eight points cannot settle it. One more reading could: the current in the same cylinder after the gas has been blown out.

## Change one thing

- Leave out each point in turn. Which one moves the half-life the most?
- Fit the first five points only. How large is the uncertainty now, and why?
- In the figure on the web, find the pair of half-life and rest current for which the points are nearest to the line. Is there one best pair, or a whole valley of them that are almost as good?
