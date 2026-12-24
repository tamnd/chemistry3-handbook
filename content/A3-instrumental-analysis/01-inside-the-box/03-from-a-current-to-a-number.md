---
title: From a current to a number
---

A thermometer on a wall shows 21.4 °C all morning. At eleven it jumps to 21.5 °C. Did the room jump? Of course not. It has been getting warmer all the time, a little each minute. The *room* goes up a ramp, and the *number* goes up a staircase.

## Stairs {#sec:ins-stairs}

Up to now our signal could have any size. A current of \qty{0.2823}{\micro A} is as good as one of \qty{0.2824}{\micro A}. But a screen, a memory and a program need whole numbers. The part that makes them is the *converter*. It gets a voltage and says on which step of a staircase this voltage lies (@fig:ins-voltage-steps).

::: figure fig:ins-voltage-steps {fig=a3-01-voltage-in-steps width=1}
A voltage that rises smoothly, and what a converter with eight steps makes of it. Between two steps the converter says nothing new.
:::

How many steps are there? A converter with $n$ bits counts with $n$ digits that can be 0 or 1, so it has $2^n$ different numbers. With the range $U$, from its lowest to its highest voltage, one step is
$$ \Delta U = \frac{U}{2^n} . $$ {#eq:ins-step}

| Bits $n$ | Steps $2^n$ | One step of a range of \qty{5}{V} | One step as a share of the range |
| ---: | ---: | ---: | ---: |
| 8 | 256 | \qty{20}{mV} | 0.4 % |
| 10 | 1024 | \qty{4.9}{mV} | 0.1 % |
| 12 | 4096 | \qty{1.2}{mV} | 0.02 % |
| 16 | 65,536 | \qty{76}{\micro V} | 0.0015 % |

Each bit more cuts every step in two. Move the slider of @fig:ins-steps-by-bits and see at which number of bits your eye gives up. The voltage does not change while you do it.

::: figure fig:ins-steps-by-bits {fig=a3-01-steps-by-bits interactive=steps-by-bits width=1}
One slow wave, read with 3, 6 and 10 bits. On the page you choose the bits, and the readout gives the size of a step and the largest error that the stairs can make.
:::

## A small signal on a large staircase {#sec:ins-few-steps}

Sixteen bits sound like more than enough. But the number of steps on the data sheet belongs to the *whole* range. What matters for you is how many of them your signal uses.

::: example ex:ins-steps (Twenty steps for everything)
A converter has 10 bits and a range from 0 to \qty{5}{V}. The band that you care about is only \qty{0.1}{V} high. With how many steps is it drawn? What does an amplifier before the converter change?

*Solution.* One step is $\qty{5}{V}/1024 = \qty{4.9}{mV}$. The band has $\qty{0.1}{V}/\qty{4.9}{mV} = 20$ steps. If an amplifier makes the voltage 50 times larger, the band is \qty{5}{V} high and uses all 1024 steps.

*Check.* The band is 2 percent of the range, and 2 percent of 1024 are 20. The amplifier must stand *before* the converter. After it, a program can still multiply by 50, but then the numbers go 0, 50, 100, 150. The stairs only get higher.
:::

::: figure fig:ins-few-steps {fig=a3-01-small-signal-few-steps width=1}
The same small band, twice. On the left it uses 20 of 1024 steps. On the right an amplifier has made it 50 times larger before the converter. A model.
:::

This is the first case in which the *order* of two acts decides, and you will meet it again and again. What was lost at one box cannot be brought back at a later one. Turn the picture of a phone bright on its screen, and the shadows become grey blocks and not details.

## Too fine, or too coarse? {#sec:ins-too-coarse}

How fine must the steps be? Think of the tremble at the end of @sec:ins-dark. Each reading of an instrument trembles a little. Compare the size of a step with the size of this tremble.

- *The step is much smaller than the tremble.* Then the last digits dance from reading to reading. They do no harm, and they tell you nothing about the sample.
- *The step is much larger than the tremble.* Then ten readings in a row give exactly the same number. This looks wonderful. It only means that the converter is too coarse to show how much the signal moves.

So the second case is the dangerous one, and it is dangerous because it looks so clean. **Ten equal readings are no proof that an instrument is good.** They can be a sign that it is half blind.

*What would you do with a balance that shows \qty{12}{g} ten times in a row for a coin?* Put ten such coins on it together, and divide.

Now look at the first machine of the opening again. Its owner has read the bottle three times (@fig:ins-digits).

::: figure fig:ins-digits {fig=a3-01-digits-that-mean-nothing width=1}
Three readings of one bottle with the first machine. The digits that stay are dark. The others change each time. A model.
:::

The three readings are 0.2134, 0.2201 and 0.2087. They differ in the second digit after the point. The mean is 0.214, and the standard deviation is 0.006. So the last two digits of 0.2134 come from the converter, which has steps enough, and not from the bottle. An honest screen would say 0.21. We keep one digit more in the notebook, because we want to go on computing with it.

And the second machine? It would say 0.2 three times. Its step is 0.1, much larger than any tremble, and it cannot know better.

::: example ex:ins-digits-to-keep (How many digits may stay?)
A colour meter shows four digits after the point. Ten readings of one cup have a standard deviation of 0.003. Write the result 0.4527 in a report.

*Solution.* A tremble of 0.003 sits in the third place after the point. So the third place is unsure and the fourth is empty. The report says 0.453, with the standard deviation 0.003 beside it.

*Check.* Without the 0.003 the reader of the report would have to guess what the digits mean. The number of digits is a hint, and the standard deviation is a statement (@def:sca-standard-deviation).
:::

::: check chk:from-a-current-to-a-number
1. @fig:ins-check-coarse shows one signal, read by three converters with the same range. They have 4, 5 and 8 bits. Which is which?
2. A converter has 12 bits and a range of \qty{2}{V}. How large is a step?
3. Your signal lies between 1.90 and \qty{1.95}{V}, on a range from 0 to \qty{2}{V}. Can an amplifier with the factor 40 help you?
4. A friend says: "My meter is perfect, it gives the same number each time." What do you ask him?
:::

::: figure fig:ins-check-coarse {fig=a3-01-check-too-coarse width=1}
One signal and three converters. For the check question.
:::
