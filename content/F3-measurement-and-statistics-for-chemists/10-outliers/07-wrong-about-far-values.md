---
title: Three wrong ideas about far values
---

Each of these ideas sounds sensible, and each can cost you a good result. In each box, give your own answer to the question before you read on.

::: misconception mis:odd-far-is-wrong (A value that does not fit is not yet a mistake)
In October 1983 a satellite of NASA measured the ozone in the air over the Antarctic and found less than anybody had reported before. Its program had a rule for such numbers: so little ozone is probably an error. What should a program do with them?

This one put a mark on each value below 180 Dobson units, the unit for the ozone above one place. It threw nothing away. In July 1984 the people at the computer saw that the marks had become many. They asked the one station on the ground whose numbers they had, at the South Pole, and it reported 300 (@fig:odd-ozone). Now the satellite looked wrong. It was right. The *station* was in error, because its instrument had been set to the wrong colours of light. The satellite had seen the ozone hole. A British group published it first, in May 1985, and soon there was a rumour that the program of NASA had thrown the low values out. The head of the team at NASA wrote five years later that this was a myth [@pukelsheim1990].

Because the values were still there, somebody could look again. A mark keeps the question open, and an eraser closes it (@sec:odd-stays).
:::

::: figure fig:odd-ozone {fig=f3-10-wrong-ozone width=1}
Two reports on the ozone over the Antarctic in October 1983. The satellite fell below its limit, and the station on the ground said that all was well. The bar of the satellite means "somewhere below 180", because the source gives no single value. Data: [@pukelsheim1990, page 541].
:::

::: misconception mis:odd-two-that-agree (Two that agree need not be right)
Two of your results are the same to the last digit. Are they right?

Look into the table of the flour for equal results. You find 2.2 twice, 2.4 twice, 3.03 twice, 3.4 three times and 3.7 four times. Each of these groups agrees perfectly, and they run from 2.2 to 3.7 (@fig:odd-five-groups). At most one of them can be right. That they meet is no wonder. Eighteen of the results have one digit after the point, and between 2.2 and 3.7 there are only 16 such numbers. So at least two results had to be equal, whatever the flour contains.

Agreement tells you that the readings scatter little. It says nothing about an error that both have. And if you *chose* the two because they agree, it does not even tell you that they scatter little (@sec:the-price-of-throwing-away). Yet the habit is learned early. In a survey among Danish chemistry students many said that they delete or discard readings that do not fit, and a large minority had been encouraged by a teacher to do so [@johansen2020].
:::

::: figure fig:odd-five-groups {fig=f3-10-wrong-five-groups width=1}
The heap of the flour without its two far values. A ring stands around results that are equal to the last digit. Which of the five groups would you trust? Data: [@possolo2015, example E22].
:::

::: misconception mis:odd-test-decides (The test does not decide)
The test of Grubbs marks a value, even with the limit for 1 percent. Is the matter closed?

Lord Rayleigh filled a glass globe 14 times with nitrogen from the air and weighed it. The filling of 1 January 1894 has 2.31163 g, more than a milligram above all others. For the 14 masses $G = 3.10$, and the limits are 2.51 at 5 percent and 2.76 at 1 percent. So the test marks it. Two things stand in his paper that no test can know. This gas had gone through a silent electric discharge, and only one other of the 14 had (@fig:odd-rayleigh). And the weighing of the empty globe that should follow the filling is missing. He writes that the "somewhat anomalous result" is partly explained by this [@rayleigh1894]. He printed it all the same, in its place in the table.

The test asks one question: would a single bell give a value so far out? It can say no when the value is good, and with three readings it says yes to nearly everything (@sec:odd-three). It never says *why*. For that you need the notebook, and then you decide.
:::

::: figure fig:odd-rayleigh {fig=f3-10-rayleigh-january width=1}
Fourteen fillings of one globe with nitrogen from the air. The first three groups differ in what took the oxygen away. The gas of the last group had also gone through an electric discharge. The arrow marks 1 January. Data: [@rayleigh1894].
:::

The three have one root. Each of them gives a number the work of a notebook. How far a value lies, how well two values agree, what a test says: all of this you can compute without knowing what happened on that day. It tells you where to look. What you find there, you have to know from somewhere else.
