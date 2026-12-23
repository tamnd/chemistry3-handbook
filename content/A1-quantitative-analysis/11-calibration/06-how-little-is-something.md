---
title: How Little Is Something?
---

A person asks a laboratory if there is lead in the water of a kitchen. The answer comes back: "0". That is a comfort. It is also a sentence that no laboratory in the world can stand behind. What did the instrument really say?

## Nothing has a width {#sec:cal-blank-width}

Read the blank, the glass without dye, and read it again. You do not get zero, and you do not get the same number twice. You get 0.0021, then 0.0035, then 0.0009. The lamp flickers a little, the electrons in the detector arrive one by one, and a grain of dust floats by. After many readings you have a hill with a middle and a width $s$. For the instrument of this chapter the width is 0.0012.

A glass with a trace of dye has a hill too. It is as wide as the first one, and it stands a little to the right. As long as the two hills overlap, a single reading does not tell you which glass is in front of you (@fig:cal-blank-width).

::: figure fig:cal-blank-width {fig=a1-11-blank-has-a-width width=1}
Readings of a glass with nothing, and of glasses with 0.024 and 0.144 mg/L of dye. The second hill can hardly be told from the first. The third one stands by itself. Computed.
:::

So "is there something?" has no answer that is always right. You can only decide on a height and say: above this line I call it dye. Then you live with the errors that this line makes.

## Two ways to be wrong {#sec:cal-two-errors}

There are two of them, and they pull in opposite directions.

- *A false alarm.* The glass is empty, the reading happens to be high, and you say "dye".
- *A miss.* There is dye, the reading happens to be low, and you say "nothing found".

If you put the line higher, you have fewer false alarms and more misses. @fig:cal-draw-line lets you try it. There is no place without errors. There is only the question which error is worse. For a poison in water a miss is worse. For an athlete who may lose her medal, it is the false alarm.

::: figure fig:cal-draw-line {fig=a1-11-where-to-draw-the-line interactive=where-to-draw-the-line width=1}
The blank and a glass with 0.072 mg/L. The part of the left hill beyond the line is the false alarms, and the part of the right hill before it is the misses. In the web edition you move the line and the glass.
:::

Many laboratories put the line at three times the scatter above the blank. With this rule an empty glass gives a false alarm once in 740 times. Divided by the slope, the line is a concentration.

::: definition def:cal-detection-limit (Detection limit) {lean="none: a definition of a word, with nothing to prove"}
The **detection limit** is the smallest concentration that a method calls different from nothing, with a stated chance to be wrong. With the factor three it is
$$ c_\mathrm{L} = \frac{3\,s_0}{B} , $$ {#eq:cal-limit}
where $s_0$ is the scatter of the blank and $B$ is the slope of the calibration line.
:::

::: example ex:cal-limit (What the yellow dye allows)
The blank scatters with 0.0012, and the slope is 0.050 L/mg. How little dye does the method find? How much must there be before you may give a number?

*To find it.* $c_\mathrm{L} = 3 \times 0.0012/0.050 = 0.072$ mg/L.

*To give a number.* At the limit the bar is a third of the value, and that is a poor number. Many laboratories ask for ten times the scatter, so that the bar is a tenth of the value: $10 \times 0.0012/0.050 = 0.24$ mg/L [@harveylimit2026].

*Is it sensible?* The lowest standard of our line has 2 mg/L. The limit is 28 times lower, and there the line has not been tested. Before anybody believes the 0.072, one more glass with about 0.1 mg/L has to show that the instrument really sees it.
:::

Always say which factor you used. The guide for medicines takes 3.3 in place of 3 [@fdaq2r22024], and with 3.3 the same instrument has a limit of 0.079 mg/L. One way to get such a factor is this. You allow 5 percent of false alarms and 5 percent of misses. Then the line stands 1.645 widths above the blank, and the smallest amount that is still safe stands 1.645 widths above the line. Together that is 3.29.

## The limit is a promise about you {#sec:cal-promise}

Now a question that catches nearly everybody. A glass has *exactly* 0.072 mg/L in it, as much as the limit. How often does the method find it?

The readings of this glass have their middle on the line. Half of them fall below it. So the method finds it every second time, and that is no better than a coin (@fig:cal-draw-line).

| Dye in the glass, mg/L | 0 | 0.024 | 0.048 | 0.072 | 0.096 | 0.144 |
| --- | --: | --: | --: | --: | --: | --: |
| Found, in percent of the readings | 0.1 | 2 | 16 | 50 | 84 | 99.9 |

The limit protects you from a false "yes". It does not protect you from a false "no". If you need to be sure that nothing is missed, you must go to about twice the limit. There, 999 of 1,000 are found.

So there are three zones, and in each of them you may say something else (@fig:cal-three-zones).

::: figure fig:cal-three-zones {fig=a1-11-three-zones width=1}
Three zones on the scale of the example. Below the limit you can say what is not there. Between the two marks you can say that there is something. Above the second one you can say how much.
:::

What makes a limit lower? A smaller scatter of the blank, or a steeper slope. You can take the mean of several readings, a longer cell, or a colour that takes more light. Turning up the number on the display does not help. If everything is multiplied by ten, the scatter is multiplied by ten as well.

## The eye has a limit, too {#sec:cal-eye}

You can measure the limit of your own eye. Somebody prepares three glasses behind your back, two with water and one with a trace of food colour. You look at them and name the odd one. If you see nothing, you guess, and one time in three you will be right.

That is the difficulty. How many right answers do you need before we believe you?

::: example ex:cal-last-drop (Seven of ten)
Somebody does ten rounds with the same trace and is right seven times. How likely is that by luck alone?

*By luck.* In each round the chance is $1/3$. Seven right and three wrong in one fixed order have the chance $(1/3)^7 (2/3)^3 = 8/59{,}049$. There are 120 orders, so exactly seven has the chance $960/59{,}049$. For eight, nine and ten right answers we get $180$, $20$ and $1$ of $59{,}049$. Together that is
$$ \frac{960 + 180 + 20 + 1}{59{,}049} = \frac{1161}{59{,}049} = 0.020 . $$

*So?* Luck does it in 2 of 100 cases. With six right answers it would be 8 of 100, and most people would not call this proof.

*Is it sensible?* On the mean, luck gives 3.3 right answers in ten rounds. Seven is twice as much.
:::

You see that the eye gets the same treatment as the instrument. There is a blank, there is a line that you draw *before* you begin, and there is a stated chance of a false alarm. In @sec:cal-drop-question you do the test yourself.

Which one sees less, the eye or the instrument? @fig:cal-eye-instrument compares three of them for a blue food dye. In a glass that is 6 cm wide the camera of a phone comes about as low as a school instrument with a cell of 1 cm. The phone has the longer way through the liquid, and the instrument has the smaller scatter. The eye lies somewhere near them, and we can say only between which two glasses of Volume P2.

::: figure fig:cal-eye-instrument {fig=a1-11-eye-against-instrument width=1}
The smallest amount of a blue dye that is seen. The phone and the instrument are computed with three times the scatter. The bar of the eye goes from the fourth glass of Volume P2, which looks like water, to the third, whose blue shows with a white sheet behind it (P2, @fig:sol-opening).
:::

## How to write it down {#sec:cal-report}

The reading of a sample gives 0.03 mg/L, and the limit is 0.08. What do you write?

Not "0". You do not know that. There may be 0.05 in it, and you would not have seen it. And not "0.03 mg/L", because the reader will believe the 3. "Not found" is better, but it hides the most important thing. Somebody with a bad instrument never finds anything. Write what you know:

> Below 0.08 mg/L (three times the scatter of the blank).

This sentence says what you looked for, how well you could see, and what you can exclude (@fig:cal-not-zero). We rounded the 0.072 up, because a promise may be a little too careful and never a little too bold.

::: figure fig:cal-not-zero {fig=a1-11-not-found-is-not-zero width=1}
Four ways to write one result. Three of them say too much or too little.
:::

It matters most when somebody goes on computing. Take ten samples of water, all of them "below 0.08". If you type in ten zeros, the mean is zero, and a poison has disappeared from a river by typing. If you type in ten times 0.08, you have invented one. Say what you can say: the mean is somewhere below 0.08. In your own notebook, keep the 0.03 with its bar. One such reading says nothing. A hundred of them, all a little above the blank, can say something.

And now you can answer the person with the kitchen. "We found less than so much lead in a litre. With our method we would have seen more than that." It is a longer sentence than "0". It is also one that you can sign.

::: check chk:cal-report-it
@fig:cal-check-report has four readings from a method with a detection limit of 0.08 mg/L and a limit for numbers of 0.24 mg/L.

1. What do you write for each sample?
2. For which of them would you read a second glass before you write anything?
3. A colleague has a new instrument with twice the slope and twice the scatter of the blank. Is her limit lower?
:::

::: figure fig:cal-check-report {fig=a1-11-check-report-it width=1}
For the check. Four readings, taken with one method.
:::
