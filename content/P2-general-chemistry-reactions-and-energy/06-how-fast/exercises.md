---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. Then you learn something also when it was wrong.

## First steps

::: exercise exr:fas-two-averages-cool {level=1 kind=computation}
Run 11 of 1921 was at 35 °C [@daniels1921]. There were 308.2 mmHg of $\ce{N2O5}$ at the start, 186.8 mmHg after 60 minutes and 117.8 mmHg after 120 minutes. How fast did the $\ce{N2O5}$ go away in the first hour, and how fast in the second? Give both average rates in mol/(L s). How much slower is the second hour?
:::

::: exercise exr:fas-three-slopes {level=1 kind=computation}
In a vessel with $\ce{N2O5}$ the concentration of $\ce{O2}$ grows at $\qty{2.0e-6}{mol/(L s)}$. How fast does $\ce{N2O5}$ fall, and how fast does $\ce{NO2}$ grow? What is the rate $r$ if you write the reaction as $\ce{2N2O5 -> 4NO2 + O2}$, and what is it if you write $\ce{N2O5 -> 2NO2 + 1/2 O2}$?
:::

::: exercise exr:fas-order-from-bars {level=1 kind=data}
@fig:fas-problem-bars shows the rate of a reaction in three mixtures, in units of $10^{-5}$ mol/(L s). Find the order in A and the order in B. What rate do you expect with 2 parts of A and 3 parts of B?
:::

::: figure fig:fas-problem-bars {fig=p2-06-problem-bars width=1}
For @exr:fas-order-from-bars. Three mixtures and their rates. The numbers of A and B count in parts of the first mixture, and they are made up.
:::

::: exercise exr:fas-two-hours-at-45 {level=1 kind=computation}
At 45 °C the rate constant of $\ce{N2O5}$ is $\qty{4.983e-4}{1/s}$ [@daniels1921, Table VI]. What part of the gas is left after 2 hours? After what time is 1 percent left?
:::

::: exercise exr:fas-three-boxes {level=1 kind=computation}
A and B react in one elementary step, $\ce{A + B -> C}$. @fig:fas-problem-three-boxes shows three gases of the same size and temperature. Put the boxes in order, the fastest first, and say by what factor they differ. Then let one A and one B react in each box. Which box has lost the largest part of its rate?
:::

::: figure fig:fas-problem-three-boxes {fig=p2-06-problem-three-boxes width=1}
For @exr:fas-three-boxes. Three boxes of the same size. In which one do A and B meet most often?
:::

::: exercise exr:fas-milk {level=1 kind=context}
Milk keeps 7 days at 5 °C. Suppose that it goes bad by one reaction with $E_\mathrm{a} = 80$ kJ/mol. How long does it keep at 20 °C? What does this model of milk leave out?
:::

::: exercise exr:fas-factor-for-ten {level=1 kind=computation}
A reaction has the activation energy 60 kJ/mol. By what factor does it get faster from 25 to 35 °C, and by what factor from 90 to 100 °C? Why are the two not the same?
:::

## Two ideas at once

::: exercise exr:fas-order-in-vitamin-c {level=2 kind=data}
The table in @sec:fas-vitamin-c has five glasses with the same iodide. Take $x = \ln c_0$ and $y = \ln r$, and find the order of the slow step in vitamin C, with its error. Does the data agree with order zero? What would order one look like in @fig:fas-time-against-vitamin-c?
:::

::: exercise exr:fas-run-11 {level=2 kind=data}
Here are ten readings of run 11 at 35 °C: the $\ce{N2O5}$ that is left [@daniels1921, Table II].

| Time, min | 10 | 40 | 80 | 120 | 160 | 200 | 240 | 280 | 320 | 360 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Pressure, mmHg | 277.1 | 218.2 | 159.4 | 117.8 | 86.9 | 63.6 | 47.3 | 36.2 | 28.4 | 21.6 |

Plot $\ln p$ and $1/p$ against the time. Which order fits? Draw the best line through all ten points and find $k$. Now look at the last three points and then use only the first six. The authors give $7.54 \times 10^{-3}$ per minute for this run. Which of your two values would you give to a friend, and with what warning?
:::

::: exercise exr:fas-mistake-both-doubled {level=2 kind=derivation}
Find the mistake. A student doubles A and B at the same time, and the rate becomes four times as large. The student writes: "Twice as much gives four times the rate, so the order is two in A and two in B." What rate would these orders give? Write down all pairs of whole orders that fit the experiment. Which one further mixture decides between them?
:::

::: exercise exr:fas-mistake-factor-two {level=2 kind=computation}
Find the mistake. A table gives $k = \qty{2.49e-4}{1/s}$ for $\ce{N2O5}$ at 45 °C. A friend computes the half-life $\ln 2/k = 46$ minutes. The gas in the vessel needs only 23 minutes. Above the table stands in small print: $r = -\frac{1}{2}\,\mathrm{d}[\ce{N2O5}]/\mathrm{d}t = k\,[\ce{N2O5}]$. What did the friend overlook? Show it with an equation. What do you ask from now on when somebody gives you a rate constant?
:::

::: exercise exr:fas-strong-meetings-in-a-room {level=2 kind=estimation}
How many meetings with 50 kJ/mol or more happen in one second in the air of a room of 50 m³ at 25 °C? Take five billion meetings a second for each molecule, as in @ex:fas-nine-in-five-billion. Guess the power of ten first. Then do it for 200 kJ/mol. What does the difference say about the air that you breathe?
:::

::: exercise exr:fas-draw-the-switch {level=2 kind=estimation}
Draw it. Take the third mixture of 2019, with 6.87 mmol/L of iodide, 3.26 mmol/L of vitamin C and the rate $\qty{2.7e-5}{mol/(L s)}$. One sign stands for 0.1 mmol/L. Draw the particles in a box 10 s before the switch and 10 s after it: iodide, iodine, vitamin C, and vitamin C that is used. How many signs change from one box to the other? What does a person see who looks at the glass at these two times?
:::

::: exercise exr:fas-judge-the-strips {level=2 kind=data}
@fig:fas-problem-strips shows three reactions, each in a box at equal times. One has the order zero, one the order one and one the order two. Which is which? Two rows agree in their first two boxes. How long would you have to watch, at least, to tell these two apart? How many discs do you expect in each row after 20 minutes?
:::

::: figure fig:fas-problem-strips {fig=p2-06-problem-strips width=1}
For @exr:fas-judge-the-strips. Three reactions with 24 discs at the start. Only the discs that have not reacted are drawn.
:::

::: exercise exr:fas-order-two-tail {level=2 kind=derivation}
A substance falls with the order two and has the first half-life $t_{1/2}$. Show that it needs the time $(n - 1)\,t_{1/2}$ to fall to the part $1/n$ of the start. After the switch, the iodide of the third mixture has $t_{1/2} = 128$ s. When is a quarter left, and what part is left after an hour? Compare with a reaction of order one that has the same first half-life.
:::

::: exercise exr:fas-iodine-spill {level=2 kind=context}
You knock over a bottle, and 5 mL of iodine tincture run over a white table. It has 20 g/L of iodine [@dailymed2023]. How much vitamin C takes the colour away? You have tablets with 500 mg. How do you know when you have used enough, and is the iodine then gone from the table?
:::

::: exercise exr:fas-four-mechanisms {level=2 kind=derivation}
For $\ce{2NO2 + F2 -> 2NO2F}$ the measured law is $r = k\,[\ce{NO2}]\,[\ce{F2}]$ [@perrine1953]. Here are four ideas.

1. One step: $\ce{2NO2 + F2 -> 2NO2F}$.
2. First $\ce{NO2 + F2 -> NO2F + F}$, slow. Then $\ce{F + NO2 -> NO2F}$, fast.
3. First $\ce{F2 <=> 2F}$, fast back and forth. Then $\ce{F + NO2 -> NO2F}$, slow.
4. First $\ce{NO2 + F2 <=> NO2F2}$, fast back and forth. Then $\ce{NO2F2 -> NO2F + F}$, slow. Then $\ce{F + NO2 -> NO2F}$, fast.

Which ideas does the law rule out? For those that are left, name something that you could look for in the vessel.
:::

::: exercise exr:fas-iodine-molecules-each-second {level=2 kind=estimation}
You dissolve a quarter of a tablet with 500 mg of vitamin C in your glass, and it turns blue after 3 minutes. Estimate how many molecules of iodine the slow step makes in one second. Why do you not need the volume of the glass? A person counts one molecule in each second. How long does this person need for the iodine of one second?
:::

## For a long evening

::: exercise exr:fas-log-graph-trap {level=3 kind=derivation}
At the start a clock has $b_0$ of iodine molecules and $c_0$ of vitamin C. @eq:fas-switching-time holds. You forget $b_0$ and plot $\ln t_\mathrm{s}$ against $\ln c_0$.

1. Find the slope of this graph as a function of $b_0/c_0$. How large is it for $b_0/c_0 = 0.1$, and what would you conclude from it?
2. Now $m_0$ changes and $c_0$ stays. The iodine molecules come with the iodine solution, so $b_0$ is a fixed part of $m_0$. The slow step has the order two. Find the slope of $\ln t_\mathrm{s}$ against $\ln m_0$.
3. In @ex:fas-order-iodine the order came out as 2.3. How large would $b_0$ have to be in the middle glass to explain this? Does the first row of glasses allow it?
:::

::: exercise exr:fas-euler {level=3 kind=computation}
Let a computer or a spreadsheet run the clock. From @der:fas-switching-time and the law of 2019,
$$ \frac{\mathrm{d}b}{\mathrm{d}t} = k_\mathrm{s}\,(m_0 - 2b)^2 - k_1\,b\,c, \qquad \frac{\mathrm{d}c}{\mathrm{d}t} = -k_1\,b\,c. $$
The simplest method is that of Euler. Take a small step $h$ in time. The new $b$ is the old $b$ plus $h$ times its slope, and the same for $c$. Take the third mixture with $b = 0$ at the start, $k_\mathrm{s} = 0.57$ and $k_1 = 5700$ L/(mol s), and call it the switch when $c$ falls below $b$. The exact solution gives 121.65 s.

1. Try $h = 0.01$, 0.1, 0.12, 0.15 and 0.2 s. How small must the step be for an error below 1 percent?
2. What happens above this limit? Look at $b$ in the first ten steps.
3. Find the limit from $k_1$ and $c_0$ by thought.
:::

::: exercise exr:fas-the-fast-go-first {level=3 kind=computation sim=collide}
In the crowd of discs of @sim:fas-collide you can measure $k$ in two ways. In the first way the program replaces each pair that reacts, so that A and B stay as they are. Then $k$ agrees with the theory. In the second way A and B are used up to one half. Then $k$ is smaller than the theory at each temperature, by 6 percent at 250 K and by 13 to 15 percent at 500 and 600 K. The activation energy is 10 kJ/mol.

1. Which discs does the reaction take first? What does this do to the discs that are left?
2. Compute the part of the meetings that count at 250 K and at 600 K. Why is the loss larger in the warm gas?
3. You may add a third kind of disc that never reacts. What do you expect, and why is this a test of your answer to the first question?
4. Would you find the effect in a real gas with $E_\mathrm{a} = 50$ kJ/mol at 25 °C?
:::

::: exercise exr:fas-leave-one-out {level=3 kind=data}
In @sec:fas-blind-prediction we covered the point at 0 °C. The table in @ex:fas-half-life-by-temperature has all six constants. Leave out each temperature in turn, draw the line through the other five, and foretell the constant that you left out. Which one is foretold worst? How large an error of the thermostat would explain it?
:::

::: exercise exr:fas-other-clock {level=3 kind=derivation}
Suppose that the slow step has the law $r = k\,m_0\,p$, with the order one in iodide and in peroxide $p$, as in the paper of 2025.

1. Find $t_\mathrm{s}$ when the peroxide is in large excess.
2. Somebody halves the iodide and the peroxide at the same time and finds four times the wait. Show that this does not decide between this law and the law of 2019. Which experiment does?
3. Now let the peroxide be used up a little. Find the exact $t_\mathrm{s}$, and say by how much the formula of part 1 is off when the wait uses 3.6 percent of the peroxide.
:::

::: exercise exr:fas-plan-six-glasses {level=3 kind=data}
Plan an experiment. You want the order of the slow step in peroxide, and you have vitamin C, iodine tincture, starch and 3 percent peroxide, which has about 0.88 mol/L. You will mix six glasses. Say what you keep the same, which six concentrations of peroxide you choose, and what you plot. Your points will scatter by about 0.18 around the line, as those of 2019 do. What error of the order do you expect? Is it good enough to tell order zero from order one?
:::
