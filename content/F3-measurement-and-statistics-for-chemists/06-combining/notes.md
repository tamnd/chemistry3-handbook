---
title: Notes
---

## History

::: note {for=history}
Before the diamond of @ex:prp-diamond-again there was another one. In 1938 the same laboratory had burned two samples of diamond in one calorimeter. One was a powder with grains of a few thousandths of a millimetre. The other had grains about ten times larger. Per mole of carbon the fine powder gave 395.771 ± 0.150 kJ and the coarse one 395.287 ± 0.115 kJ, in the kilojoules of that time [@rossini1938, p. 500].

Is this a difference? The gap is 0.484 kJ, and the squares give ±0.189. The gap is 2.6 times as large. But look at the footnote. The two ± contain the calibration of the calorimeter, and this was the same for both samples. For a comparison, the authors write, you should use only the scatter of the burnings: ±0.120 and ±0.064. That gives ±0.136, and now the gap is 3.6 times as large. They took it for a true effect, probably of the large surface of the fine powder. For the best value of diamond they used only the coarse sample.

It was one cause and one cell, long before there was a guide or a spreadsheet.
:::

The paper of 1944 has a detail that every report could copy. Its heat of graphite is a mean of three values, ±0.100, ±0.055 and ±0.055 kJ/mol. The authors computed ±0.036 for the mean, with separate causes. Then they say in a footnote that this "has been arbitrarily increased" to 0.045 [@prosen1944, p. 449]. They do not give a reason. But they give both numbers, and so you can undo their step if you do not agree with it.

## What is in a name?

Older books call @eq:prp-general the "law of error propagation". The guide to uncertainty does not like this name [@jcgm2008, E.3.2]. An error has a sign and a size, and nobody knows it. If you knew it, you would carry it through the formula, and nothing would have to be squared. What you carry here is the typical size of errors that you do not know. So the name in this book is *propagation of uncertainty*.

## An open question

How do you put a number on a cause that is *partly* shared? Two laboratories buy the same standard, but they work with different balances and different people. The guide has a formula for it, and it needs one number between $-1$ and $+1$ for each pair [@jcgm2008, 5.2.2]. In practice somebody often has to guess this number. If you can split the inputs until each cause stands by itself, you do not need the guess. Not every table tells you enough to do so.

## Where it goes

Chapter 7 writes the result down for a reader, and says what stands behind the ±. In Chapter 8 two results meet, and you use the difference and its uncertainty to decide if they are different. Chapter 9 draws a line through points, and there the slope and the start of the line share all their readings. In Chapter 12 the atoms in a table come back, and in Chapter 13 a famous constant that hangs on the third power of a diameter.

## Other books

The guide to uncertainty has the general rule in its clause 5, and the same clause has the case of shared causes [@jcgm2008]. The chemists' guide shows the spreadsheet step by step in its appendix E.2 [@ellison2012]. The simple guide of NIST has many short examples, with a crowd for each, and the molecule of carbon dioxide is one of them [@possolo2015].

## Talk about it

1. A report gives a mean of ten results from ten laboratories, and all ten had bought the same standard. How many separate causes are there?
2. The authors of 1944 made a ± larger because it looked too small to them. Is that honest? What must they write?
3. When is it better to have one tool for everything, and when is it better to have many?

And one thing to show, on paper only. Ask somebody how much more volume a ball has if it is 1 percent wider. Then draw the skin of @fig:prp-ball-layers.
