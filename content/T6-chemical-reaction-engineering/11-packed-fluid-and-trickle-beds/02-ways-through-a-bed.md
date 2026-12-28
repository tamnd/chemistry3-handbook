---
title: Ways through a bed
---

You drop a hundred molecules into the inlet of a bed, all at the same moment. They have the same gas around them and the same grains before them. Will they come out together?

## Shake a few grains into a tube {#sec:bds-shake}

::: figure fig:bds-grains-in-a-tube {fig=t6-11-grains-in-a-tube width=1 interactive=bds-grains-in-a-tube}
47 round grains that dropped one by one into a tube four grains wide. On screen you can turn the tube, and take off its top at any height.
:::

Our program dropped 47 grains into the tube of @fig:bds-grains-in-a-tube. Each rolled into the nearest hollow and stayed there. Look for a straight way from the bottom to the top. There is none. Every way has to go round one grain and then round the next.

Then look at the glass. A round grain can touch a flat wall, but it cannot fill the corner beside the place where it touches. So the bed is looser there. In the inner half of this tube 43 percent is empty. In the ring next to the wall, half a grain wide, it is 65 percent.

A gas takes the wide way more easily than the narrow one. So along the wall runs a faster stream. How much does it matter? That depends on the tube. In a tube ten grains wide, this ring has 19 percent of the area. In a tube a hundred grains wide it has 2 percent, and you may forget it. This is why people who measure in thin glass tubes like fine grains.

## Each gap is a cup {#sec:bds-each-gap}

Now follow one molecule. It comes into a gap, whirls round in it, and leaves through one of several narrow doors into the next gap. Which door it takes is chance. So each gap is a little stirred cup, and a bed is a row of cups (@fig:bds-streams-in-a-bed).

::: figure fig:bds-streams-in-a-bed {fig=t6-11-streams-in-a-bed width=1}
Six molecules that started in one line. Those at the walls are ahead. On the right the same bed as a row of small cups.
:::

You know what a row of tanks does. With $N$ equal tanks the spread of the residence time, divided by the square of the mean, is $1/N$ (@exr:rtd-two-in-a-row). One gap is about one grain long. So a bed of the length $L$ has about $N = L/d$ cups, and
$$ \frac{\sigma^2}{\bar t^{\,2}} \approx \frac{d}{L} . $$ {#eq:bds-spread-of-a-bed}

One metre of grains of 3 mm is a row of 333 cups. The spread is 0.003, and the root of it is 0.055. So most molecules come out within some 5 percent of the mean time. For a chemist this is a tube, and a good one. *A bed with many grains is nearly a tube.* It is the first thing that the owner with the still grains gets for nothing.

Engineers often give the same news with another number, the number of Péclet. It counts how much further the stream carries A than the mixing along the way does. For a long bed,
$$ \mathrm{Pe} \approx \frac{2\,\bar t^{\,2}}{\sigma^2} \approx \frac{2L}{d} , $$ {#eq:bds-peclet-of-a-bed}
so our metre has $\mathrm{Pe} \approx 670$. A large number means a tube, and a small one a tank. In a short vessel with closed ends the exact line is
$$ \frac{\sigma^2}{\bar t^{\,2}} = \frac{2}{\mathrm{Pe}} - \frac{2}{\mathrm{Pe}^2}\left(1 - e^{-\mathrm{Pe}}\right) , $$ {#eq:bds-spread-and-peclet}
and Chapter 8 derives it. Here you only need to read it: put in a $\mathrm{Pe}$ and get a spread.

::: figure fig:bds-check-which-column {fig=t6-11-check-which-column width=1}
Three vessels had salt in them and are washed with plain water. The curves show the share still to come. For the check questions.
:::

## A real column {#sec:bds-real-column}

So much for round grains and a gas. In Cape Town, Alexey Cherkaev filled columns with *broken ore*: lumps from dust up to 26.5 mm, as they come from the crusher [@cherkaev2019]. The columns were 30 cm high and 20 cm wide. Water dripped onto the middle of the top and ran down through the rock, with air in the other gaps. In a mine such rock lies in heaps 6 to 30 metres high, and the liquid that trickles through them dissolves the metal. The question of the study was: does the liquid get everywhere?

First the water had salt in it, for so long that the whole column was salty. Then, at one stroke, plain water came. From then on the salt had to leave, and a cell at the outlet read how much was still on its way.

::: figure fig:bds-cape-town-pulse {fig=t6-11-cape-town-pulse width=1}
Two runs with one column. After the switch the share of salt that is still to come falls, and the fast run falls sooner. The points are measured [@cherkaevdata2019].
:::

The data are open to everybody, and we computed with them. A switch from salt to plain water gives the area rule in its simplest form. If $S(t)$ is the share still to come, then the mean is the area below $S$ (@sec:rtd-mean-is-tau), and
$$ \sigma^2 = 2\int_0^\infty t\,S(t)\,\mathrm{d}t - \bar t^{\,2} . $$ {#eq:bds-spread-from-washing}

*Why?* Cut the crowd of salt into thin parts. A part that stays for the time $s$ stands in the curve from 0 to $s$. It adds $s$ to the area. To the integral with $t$ it adds $\int_0^s t\,\mathrm{d}t = s^2/2$, and twice that is $s^2$. So the first integral collects the mean and the second one the mean of the squares.

::: example ex:bds-cape-town (How much of a tube is a column of rock?)
*The question.* The slow run had 0.0950 litres of water in each hour, and 0.89 litres of water stood in the rock. Find the mean, the spread and $\mathrm{Pe}$.

*What we expect.* Water divided by flow gives $0.89/0.0950 = \qty{9.4}{h}$.

*The mean.* The area below the slow curve of @fig:bds-cape-town-pulse is 8.6 h. That is 8 percent less than expected. We shall see below that such a difference is too small to mean anything here.

*The spread.* The second integral gives $\sigma^2 = 0.68\,\bar t^{\,2}$.

*The number.* We need the $\mathrm{Pe}$ that gives 0.68 in @eq:bds-spread-and-peclet. For 1 it gives 0.74, for 2 it gives 0.57. So $\mathrm{Pe}$ is 1.3.

*Look back.* A column 30 cm high with lumps of 1 to 2 cm should be some 20 cups in a row, with $\mathrm{Pe} \approx 40$. We found a number close to one. This bed is nearer to a stirred tank than to a tube!
:::

Nobody stirs in there. So what happened? Try the model line in @fig:bds-cape-town-fit. A wait of 1.5 hours and then *one* tank of 7.1 hours goes through all points, never more than 0.07 away. The fit is close, and it is wrong as a story. There is no tank in the column.

::: figure fig:bds-cape-town-fit {fig=t6-11-cape-town-fit width=1}
The slow run again, with a model line. The line fits well. What it tells about the column is another matter.
:::

Look at what the liquid does. It drips onto one place. It wets some channels, and some of them are short and wide, and others long and thin. It fills only a tenth of the room, and between lumps it stands still in corners. Water that takes the short way is out after two hours, and water in a corner waits for a day. *Many ways of different length, side by side, look like one stirred tank.* Cherkaev himself warns of this trap. The curve tells you how long the parts stay. It does not tell you why (@sec:rtd-short-cut, @sec:rtd-dead).

And how sure is the number? We tried three things with the same data.

- *Cut the end off.* If the curve stops after three mean times, $\mathrm{Pe}$ is 2.2 and not 1.3.
- *Take another zero.* We called the last reading zero. If you take the level just before the salt, the mean is 10.0 h and not 8.6 h, and the spread is 1.02. Then no $\mathrm{Pe}$ fits, because @eq:bds-spread-and-peclet never gives more than 1.
- *Take another column.* The study has a second one with rock. Its spread, with the last reading as zero, is 1.11 in the slow run and 0.85 in the fast one. For the first of them no $\mathrm{Pe}$ fits, and for the second it is 0.5.

So the honest answer is "somewhere between 0 and 3, and far from 40". For a question like *tube or tank?* this is good enough. It is not good enough for a second digit, and not for a comparison of two columns.

::: check chk:bds-ways-through-a-bed
1. Give each curve in @fig:bds-check-which-column its vessel: a column 100 grains high, a column 6 grains high, a stirred tank.
2. A bed is 2 m long and has grains of 4 mm. How many cups is it, and what is its $\mathrm{Pe}$?
3. A tube is 20 mm wide. You may fill it with grains of 5 mm or of 1 mm. In which case do you trust the measured rate more?
:::
