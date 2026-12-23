---
title: A Buffer in the Cold
---

## The question {#sec:elc-cold-question}

A laboratory keeps its buffers in the refrigerator and sets its meters in a hurry. *How wrong are its numbers, and when does it matter?* And then a second question, about the law that this chapter rests on: *is the line of an electrode straight?*

::: lab lab:elc-buffer-with-temperature (A buffer in the cold) {kind=data data=srm-186g}

**First part.** This is the certified pH of a buffer of two phosphates [@srm186g]. The uncertainty is 0.010 at each temperature.

| $t$ in °C | pH | $t$ in °C | pH | $t$ in °C | pH |
| --- | --- | --- | --- | --- | --- |
| 5 | 6.951 | 25 | 6.864 | 40 | 6.837 |
| 10 | 6.923 | 30 | 6.853 | 45 | 6.835 |
| 15 | 6.899 | 35 | 6.843 | 50 | 6.833 |
| 20 | 6.880 | 37 | 6.841 | | |

1. Before you draw: will the curve be straight? Will it have an end where it no longer falls?
2. Draw the pH against the temperature. Let 1 cm stand for 5 °C and for 0.01 of pH.
3. Where is the curve steepest, and by how much does it fall there for one degree? How much is it near 25 °C? Where is it flat?
4. A meter is set with this buffer at 5 °C, and the person types in the value for 25 °C. Then a sample reads 7.10. What is its pH?
5. In a room at 25 °C, how many degrees may the bottle be away from 25 °C, if you can bear an error of 0.01?

**Second part.** In 1988 the National Bureau of Standards put one glass stick into five of its buffers, at one temperature. It laid the best straight line through the five voltages and read each pH from the line [@wu1988].

| Buffer | Certified pH | pH from the line |
| --- | --- | --- |
| tartrate | 3.639 | 3.638 |
| phthalate | 4.004 | 4.006 |
| phosphate | 6.863 | 6.861 |
| borax | 9.183 | 9.184 |
| carbonate | 10.014 | 10.014 |

6. Compute the five differences. Is there a pattern in them, for example a bow?
7. The slope of a perfect electrode is 59.16 mV. How many millivolts are the largest difference?

:::

## Compare {#sec:elc-cold-compare}

The curve falls, and it falls more and more slowly. Between 5 and 10 °C it loses 0.0057 for each degree, near 25 °C 0.0027, and between 45 and 50 °C only 0.0003. It is flat at the warm end, and its lowest place lies near 50 °C or beyond it. The table cannot say where.

In step 4 the meter calls 6.864 what is 6.951, so all readings are too low by 0.087, and the sample has 7.19. In step 5 you may be 4 degrees away on the warm side and 3 on the cold side. So a bottle that stood in the room overnight is good enough. A bottle from the refrigerator is not.

The five differences are $-0.001$, $+0.002$, $-0.002$, $+0.001$ and 0.000. The signs change without order, and a bow would show the same sign in the middle and the other one at both ends. The largest is 0.002, which is 0.12 mV. So over 6.4 units of pH, a factor of more than two million in the acid, the voltage follows one straight line to a tenth of a millivolt. This is the evidence for @law:elc-slope.

It is good to say what these numbers do *not* show. The report gives no slope in millivolts for this stick. So they show that the line is straight, and not that it has 59.16 mV. For the size of the slope the authors made their second test, with one buffer and the perfect slope (@sec:elc-zero-slope). And one good stick in the hands of the people who make the standards is no promise for the one in your drawer.

## Change one thing {#sec:elc-cold-change}

The same certificate has a second mixture of the two salts, made for work with blood. It has 7.503 at 5 °C, 7.416 at 25 °C and 7.394 at 37 °C. Blood is measured at 37 °C, and healthy blood lies between 7.35 and 7.45 [@tucker2025]. A technician sets the meter at 37 °C, but with the value for 25 °C. How far are the readings off, and in which direction? What part of the healthy range is that?

For control: they are too high by 0.022, a fifth of the range.
