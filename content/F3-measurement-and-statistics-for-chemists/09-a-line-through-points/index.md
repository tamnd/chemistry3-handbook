---
title: A Line through Points
---

::: figure fig:fit-opening {fig=f3-09-opening width=1}
Six cylinders with sulfur dioxide in nitrogen. The upper numbers are the fractions on the labels, in micromoles of sulfur dioxide in a mole of gas. The lower numbers are what the instrument gave. For C05 only the lower number is known. Data: [@possolo2015, example E18]. The cylinders are a drawing.
:::

NIST, the measurement institute of the United States, had to put a number on a label. Ten gas cylinders held nitrogen with a trace of sulfur dioxide, about 50 molecules in a million. Other laboratories would test their own instruments with this gas. So the label had to say how much sulfur dioxide is in it, and how far to trust the number [@possolo2015, example E18].

The instrument sends flashes of ultraviolet light through the gas and measures how brightly the sulfur dioxide glows. It does not count molecules. All it gives is a number for the glow. A chemist compares this number with that of another cylinder beside it, which is always the same one, so that a slow drift of the instrument drops out. The result is a ratio. For the cylinder C05 the ratio was 0.9918, the mean of 21 readings.

What is 0.9918 in micromoles? Nobody can say from the number itself. But there are five more cylinders in the laboratory, and their fractions are known, because somebody made these mixtures with a balance and much care. The same instrument read them too, ten times each. @fig:fit-opening shows all six.

Three people now have three ideas.

1. The first takes the nearest known cylinder, S113, and the rule of three: $50.184 \times 0.9918/1.0047 = 49.54$.
2. The second takes the two neighbours, S097 and S113, joins them with a ruler, and reads off 49.54.
3. The third says that five cylinders know more than two, and draws one line for all five.

The first two agree, and they were quick. But ask them how far they trust the last digit, and they have no answer. A single ratio scatters by 0.0015, and this by itself is worth 0.07 micromoles. The third idea can answer the question. The five points do not lie exactly on any line, and how much they miss it tells you how good the line is.

Then the work begins, because the third person has to say which line. In this chapter you learn to find the best line through points, first with pencil and paper. You learn to say how sure its slope is, to see when a line is the wrong idea, and to read an unknown back from it. The label of C05 is written in the fifth section.

## Goals

After this chapter you can:

- say what "best line" means, and find it by hand for five points;
- give the uncertainty of a slope and of a constant, and say if a slope differs from 1 or from 0;
- see a curve, a fan or a rogue point in what the line leaves over;
- read an unknown back from a calibration line, with its uncertainty;
- say what $r^2$ tells you, and draw a bad line with $r^2 = 0.99$;
- choose where to put your points before you start the experiment.

## Are you ready?

1. What are the slope and the constant of the line through (2, 5) and (6, 13)? The line through two points is in math3:S14, Chapter 4.
2. Write $B^2 - 6B + 11$ as a square plus a number. For which $B$ is it smallest? Completing the square is in math3:S15, Chapter 7.
3. Two readings scatter by 3 g and by 4 g, and neither knows of the other. By how much does their sum scatter? See @sec:sca-squares-add.
4. Why does a standard deviation have $N - 1$ under the line and not $N$? See @sec:sca-one-less.

The answers: the slope is 2 and the constant is 1. $(B - 3)^2 + 2$, smallest at $B = 3$. The sum scatters by 5 g. One of the $N$ distances brings nothing new, since they add to zero, so one reading has been spent on the mean.

## Predict

You want the slope of a line, as well as you can get it, and you may take ten readings. You are sure that it is a line. Do you spread the ten over the whole range, or do you put five at one end and five at the other? By how much will the better plan win? Write down your answer. @sec:where-to-put-the-points has the numbers.
