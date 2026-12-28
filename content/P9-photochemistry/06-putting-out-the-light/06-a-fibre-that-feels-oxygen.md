---
title: A Fibre That Feels Oxygen
---

A thief is a nuisance when you want light. But now turn the question around. If you know the thief well, the missing light tells you *how many of him are there*.

Oxygen is such a thief, and it comes to nearly every glow that lives long. So let us build a meter for oxygen, at least in our heads.

## A glow with a clock {#sec:qch-glow-with-a-clock}

::: figure fig:qch-fibre {fig=p9-06-fibre-with-a-clock width=1}
A flash runs through a glass fibre to a tip with a thin coat that holds a dye. The dye glows after the flash, and its light runs back. The more oxygen comes into the coat, the shorter is the tail of the glow. A drawing, not to scale.
:::

The dye has to live long, for then even a little oxygen steals a lot (@sec:qch-the-walk). In the fibres of this section it lives for 94 µs without oxygen. That is five thousand times as long as quinine.

We have the numbers from an open archive [@witthauer2023]. Three fibres stood in a gas with more and more oxygen, and their lifetimes were written down at several temperatures. The archive does not name the dye, and we have not read the paper that belongs to it. It also holds measurements in animals. We did not open these files, and nothing in this book comes from them. A fibre in the body is a matter for medicine. Here we look at the physics of a tip in a gas.

The pressure of oxygen is given in *millimetres of mercury*, mmHg. One of them is 133 Pa. Air at sea level has about 160 mmHg of oxygen.

::: figure fig:qch-lifetime-oxygen {fig=p9-06-lifetime-against-oxygen width=1}
The lifetime of the glow of fibre 1 against the pressure of oxygen at two temperatures. The dots are measured, each one the mean of ten readings. The curves are the fits of the archive [@witthauer2023]. We put the readings and the pressures side by side ourselves.
:::

Does the glow obey the law of Stern and Volmer? Nearly. The author uses this formula:

$$ \tau = \frac{A}{1 + kp} + f . $$ {#eq:qch-fibre}

Without the last term it is @eq:qch-lifetimes, with the pressure $p$ in the place of the concentration. The term $f$ is a small rest, 7.5 µs at 24.9 °C, that no amount of oxygen takes away. Why is it there? Perhaps some molecules of the dye sit where oxygen hardly comes. Perhaps it is a matter of the electronics. The data do not tell, and so we do not know. *A formula that fits is not yet an explanation.*

::: example ex:qch-oxygen-fibre (From a lifetime to a pressure)
*The question.* At 24.9 °C fibre 1 has $A$ = 86.79 µs, $k$ = 0.05753 per mmHg and $f$ = 7.50 µs. The clock shows 47.9 µs. What is the pressure of oxygen? And what is it for 94.3 µs and for 16.5 µs?

*Work.* Turn @eq:qch-fibre around:

$$ p = \frac{1}{k}\left(\frac{A}{\tau - f} - 1\right) = \frac{1}{\qty{0.05753}{}}\left(\frac{\qty{86.79}{}}{\qty{47.9}{} - \qty{7.5}{}} - 1\right) = 20\ \mathrm{mmHg} . $$

In the same way 94.3 µs gives 0, and 16.5 µs gives 150 mmHg.

*How sure is it?* Let the clock be wrong by 0.5 µs. At 20 mmHg the answer then moves by 0.5 mmHg. At 150 mmHg it moves by 9 mmHg.

*Look back.* The same clock is a fine ruler for little oxygen and a poor one for much. You see it in @fig:qch-lifetime-oxygen: where the curve is flat, a small change of the time is a large change of the pressure. The data agree. At the last step the instrument beside the fibre showed 152 mmHg, and the formula gives 174 back.
:::

## Warm is not cold {#sec:qch-needs-a-thermometer}

Now the same fibre gets warmer, 34.6 °C. The constants change: $A$ = 87.85 µs, $k$ = 0.06972 per mmHg, $f$ = 5.62 µs. Again the clock shows 47.9 µs. The same sum gives 15 mmHg.

::: figure fig:qch-two-pressures {fig=p9-06-same-time-two-pressures width=1}
One reading and two answers. A lifetime of 47.9 µs means 20 mmHg at 24.9 °C and 15 mmHg at 34.6 °C. The curves are the fits of the archive [@witthauer2023].
:::

The constant $k$ has grown by a fifth over ten degrees. Its sign fits a thief that comes by chance: in the warmth he walks faster (@sec:qch-second-witness). It would not fit pairs that fall apart in the warmth. And there is the stronger proof already: the *lifetime* gets shorter, so the theft happens during the glow (@sec:qch-clock-decides).

For the user of the fibre this is a nuisance. Who forgets the temperature reads a quarter too little or too much. *A meter that lives from collisions needs a thermometer beside it.*

You may ask why one takes the trouble with a clock at all, and does not measure how bright the tip is. Think about it, and then look at @exr:qch-lifetime-not-brightness.

::: check chk:qch-read-the-fibre
Use @fig:qch-lifetime-oxygen, and check your answer with the constants.

1. At 24.9 °C the clock shows 30 µs. How much oxygen is there?
2. The tip was not at 24.9 but at 34.6 °C. What is the right answer?
3. A user wants to tell 130 mmHg from 150 mmHg at 24.9 °C. The mean lifetimes are 17.7 and 16.5 µs, and a single reading has an error of about 2.4 µs. Is one reading enough?
:::
