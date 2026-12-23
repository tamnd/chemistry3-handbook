---
title: When the Soup Dims the Light
---

So far the dye was in water, in the glasses and in the sample. Real samples are soups. A soup has fat in it, salt, proteins, and pieces of things without a name. You have a ruler that was made in water. Does it fit in a soup?

At the beginning of the chapter you made a guess. A soup holds 2.0 mg/L of the yellow dye, and something in the soup dims its signal by a fifth. Take out your note.

## The same dye, another slope {#sec:cal-matrix}

In water each milligram of dye in a litre gives 0.050 of signal. In this soup it gives a fifth less, 0.040. So 2.0 mg/L gives $2.0 \times 0.040 = 0.080$. You take this height to the water line, and there it stands for $0.080/0.050 = 1.60$ mg/L. (To keep the numbers easy, we have taken off the reading of the blank.)

You find 1.60, and 2.0 is there. A fifth is missing, and nothing warns you. The water line is perfect, and its residuals have no arch. The bar of the result is short, 0.03 mg/L. The next reading will give 1.60 again, and the one after it, too (@fig:cal-soup-dims).

::: figure fig:cal-soup-dims {fig=a1-11-soup-dims-the-light width=1}
One amount of dye, two slopes. The signal of the soup is taken to the line that was made in water, and it comes down at the wrong place.
:::

::: definition def:cal-matrix-effect (Matrix effect) {lean="none: a definition of a word, with nothing to prove"}
The *matrix* of a sample is everything in it except the substance that you measure. A **matrix effect** is a change of the signal of this substance that comes from the matrix.
:::

The word has nothing to do with the tables of numbers in Volume F3. It is an old word for a bed in which something lies. The soup is the bed of the dye.

## What the soup does to the molecules {#sec:cal-why-slope}

How can a soup dim a dye? There are many ways, and each method has its own. @fig:cal-why-slope shows the one that we have in mind here.

::: figure fig:cal-why-slope {fig=a1-11-why-the-slope-changes width=1}
Two small boxes with 20 molecules of dye each. In water all of them are free. In the soup a partner holds four of them, and a dye that is held gives no signal here. Below, the same soup with twice as much dye.
:::

There is a partner in the soup, perhaps a protein, that binds the dye. A bound molecule does not take light at the colour that you measure. The dye goes back and forth between free and bound, and this is an equilibrium like those of Chapter 4. If the partner P is there in excess, its free concentration $[\mathrm{P}]$ hardly changes. Then the free share is
$$ \frac{[\text{free}]}{[\text{free}] + [\text{bound}]} = \frac{1}{1 + K\,[\mathrm{P}]} , $$ {#eq:cal-free-share}
with the constant $K$ of the binding. For a share of 0.80 you need $K[\mathrm{P}] = 0.25$.

Look at what is *not* in this equation. The amount of the dye is not in it. Twice as much dye gives twice as many free molecules, and still four of five are free. So the soup does not make a mess of the calibration. It makes another straight line, with another slope. This is bad for your water line, and in the next section it will save you.

Take note of the condition, too. When the dye is no longer rare beside its partner, the partner runs out. Then the free share grows, and the line of the soup bends.

Other methods have other reasons. In a flame, a salt can hold a metal in grains that do not fall apart. In a syringe, a thick sample flows more slowly. The effect can go the other way as well, and then you find more than there is. You do not need to know the reason to notice the effect. You need a test.

## Shift or tilt? {#sec:cal-tilt}

First keep two things apart that people often mix up. @fig:cal-shift-tilt has them side by side.

**A shift.** The soup has a colour of its own. It adds the same height, say 0.030, whether there is much dye or little. The line moves up and keeps its slope. A *blank of soup*, that is, soup without dye, shows the 0.030, and you subtract it. Then all is well.

**A tilt.** The soup multiplies each signal, here by 0.80. The line turns around its lower end. A blank of soup shows *nothing*, because a fifth of zero is zero. Here nothing can be subtracted.

::: figure fig:cal-shift-tilt {fig=a1-11-shift-or-tilt width=1}
Two ways in which a soup changes the line of the water (grey). Left, it adds a height. Right, it turns the line. A blank of soup finds the first one and not the second.
:::

That is the answer to your guess at the beginning: 1.60 mg/L, a fifth less. If you wrote "less", you were right. If you wrote "a blank will show it", you are in good company, and now you know why it does not.

Many samples do both. That is no problem, as long as you do two tests: a blank for the shift, and one known addition for the tilt.

## One known addition {#sec:cal-one-addition}

How do you find a tilt when you do not know what is in the soup? Ask the soup a question to which you know the answer.

::: example ex:cal-one-addition (Did the two milligrams arrive?)
A glass of soup gives the signal 0.080. In a second glass of the same soup you add 2.0 mg/L of dye that you have weighed yourself. The second glass gives 0.160. Is the water line allowed?

*What should happen.* If the soup does nothing, 2.0 mg/L more give $2.0 \times 0.050 = 0.100$ more.

*What happened.* The step is $0.160 - 0.080 = 0.080$. You put in 2.0 mg/L, and the water line has found $0.080/0.050 = 1.60$ of them. This is 80 percent.

*Is it sensible?* Could it be scatter? A step is the difference of two readings with 0.0012 each, so it is uncertain by $\sqrt{2} \times 0.0012 = 0.0017$. That is 2 percent of the step. The 20 percent that are missing are ten times as much. So it is real, and the water line is not allowed.
:::

The share of a known addition that you find again is called a *recovery*. Here it is 80 percent. You met the word in Chapter 2, where some of the substance was lost on the way to the clear solution. There the molecules were gone. Here all of them are in the glass, and some of them do not speak. @fig:cal-one-addition shows the two steps. One number cannot tell the two cases apart, and for a first test it does not have to. A recovery that is not near 100 percent means stop.

::: figure fig:cal-one-addition {fig=a1-11-one-known-addition width=1}
The test with one addition. The dye is the same, and the step in the soup is shorter than the step in water.
:::

How much should you add? About as much as is already there, or twice that. If you add a tenth of it, the step is lost in the scatter. If you add fifty times as much, you test the soup with an amount that nobody will ever measure.

And do it with the *real* soup, on each new kind of sample. A tomato soup says nothing about a pea soup.

Is there a way out, if the test fails? There are three.

- *Make the matrix weaker.* Thin the soup ten times, if the signal can bear it. Then the partner is ten times rarer as well. In our case $K[\mathrm{P}]$ falls from 0.25 to 0.025, and of the dye 98 percent are free.
- *Make the standards in the same bed.* If you have soup without dye, make all standards in it. This is good, and often there is no such soup. Where do you buy river water without lead, from the same river?
- *Use the sample as its own bed.* This works even if you know nothing about the soup. It is the next section.

::: check chk:cal-shift-or-tilt
@fig:cal-check-shift-tilt shows four samples. In each drawing the grey line was made in water, and the red one in the matrix.

1. Name for each pair: nothing, shift, tilt, or both.
2. In which of the four does a blank of the matrix mend everything?
3. In which of the four does one known addition give 100 percent, although the sample would be read wrong?
4. In D the red line lies above the grey one. Is the result from the water line too large or too small?
:::

::: figure fig:cal-check-shift-tilt {fig=a1-11-check-shift-or-tilt width=1}
For the check. Four samples with the line made in water (grey) and in the matrix (red).
:::
