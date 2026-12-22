---
title: A number times a unit
---

What exactly did B. G. do when she wrote 12.4 mm? A ruler is a row of equal pieces. Each of them is a millimetre long, and they are printed one after the other. She held this row beside her stack and counted. Twelve whole pieces fit, and of the thirteenth about four tenths.

So she compared two lengths, that of the stack and that of a millimetre, and asked how many times the second goes into the first. Behind every measurement there is such a comparison, also when you see no row of pieces. A clock compares the time of a run with the swings of something that swings evenly. A kitchen scale compares the apple on its pan with a standard mass that stood on it when it was adjusted.

::: definition def:val-quantity-value (The value of a quantity) {lean="none: a definition of words, with nothing to prove"}
A quantity is a property of a thing that has a size: a length, a mass, a temperature. A [unit]{.idx} is one quantity of the same sort that people have agreed to compare with. The value of a quantity is a number times a unit:
$$ \text{quantity} = \text{number} \times \text{unit}. $$ {#eq:val-number-times-unit}
:::

The times sign is meant in earnest, though nobody writes it. A thickness of 12.4 mm is 12.4 times one millimetre. This is why you can calculate with units as with letters. Divide 12.4 mm by 1 mm, and 12.4 is left. Divide it by 160 sheets, and you get 0.0775 mm for each sheet.

## Another row of pieces {#sec:val-another-row}

Many rulers in the United States have a second edge, where the inch is cut into 16 pieces. An inch is 25.4 mm, exactly [@thompson2008, Appendix B.8]. What would B. G. have read there? @fig:val-count-of-pieces lays both edges beside her stack.

::: figure fig:val-count-of-pieces {fig=f3-01-count-of-pieces width=1}
One stack beside two rows of pieces. A larger piece goes into the stack fewer times. The stack is the same length in both cases.
:::

::: example ex:val-sixteenths (The stack in sixteenths of an inch)
One piece of the second edge is
$$ \frac{\qty{25.4}{mm}}{16} = \qty{1.5875}{mm}. $$
The stack is \qty{12.4}{mm} thick, so the number of pieces is
$$ \frac{\qty{12.4}{mm}}{\qty{1.5875}{mm}} = 7.8. $$
The unit is 1.5875 times as large as a millimetre, and so the number is 12.4 divided by 1.5875. Test: $7.8 \times \qty{1.5875}{mm} = \qty{12.4}{mm}$.
:::

A number without its unit is worth nothing here. "The stack is 7.8" and "the stack is 12.4" are both true and both useless. The two belong together, and when one of them changes, the other changes the opposite way. Their product is the stack, and the stack does not care which ruler you own.

With our usual units the change is easier still, because they differ by tens. The digits stay, and only the decimal point moves, as in @fig:val-one-length-three-scales.

::: figure fig:val-one-length-three-scales {fig=f3-01-one-length-three-scales width=0.8}
The first result of B. G. for one sheet, on three scales. The three values are equal. Data: [@youden1984, Table 1].
:::

This picture clears up something about zeros. In 0.00775 cm there are three zeros before the first 7, in 0.0775 mm there are two, and in 77.5 µm there is none. No measurement got better from the first to the last. The zeros in front only say where the decimal point is. What B. G. found out are the three digits 7, 7 and 5, in any unit, and her doubt about the 5 is also the same in any unit. A result does not become finer when you write it with a small unit.

## A trick with 160 sheets {#sec:val-many-at-once}

How can a ruler with millimetres say anything about a sheet that is thirteen times thinner? It cannot, if you lay a single sheet beside it. B. G. let 160 sheets lie on each other, and so the ruler had to deal with 12.4 mm. That is a length it can handle. The division comes afterwards, and it does not only divide the thickness. If she read the stack wrong by 0.2 mm, then each sheet gets a share of only $\qty{0.2}{mm}/160 = \qty{0.0013}{mm}$.

You will meet this trick again. To find the mass of a drop, weigh a hundred drops. To find the time of one swing of a pendulum, let it swing fifty times.

The number 160 is a measurement too, of the simplest sort. The unit is one sheet, and you count. B. G. did not even count sheet by sheet. The page numbers did it for her. From page 67 to page 387 there are 320 pages, and a sheet has two of them. A count has no part of a unit left over, but it can still be wrong. If two pages stick together at the beginning of the stack, nobody will notice.

## What belongs in a result {#sec:val-parts-of-a-result}

A friend tells you: "The paper has 0.0770." It is the mean of the four results of B. G., but you can do nothing with it. @fig:val-parts-of-a-result shows what is missing.

::: figure fig:val-parts-of-a-result {fig=f3-01-parts-of-a-result width=1}
A result in five parts. Four are filled in. The fifth is the work of this chapter.
:::

The first two boxes say what the number is about. @sec:what-exactly-do-you-mean shows how much depends on them. Then come the number and the unit. The last box says how far you may trust the number, and it is still empty. B. G. wrote nothing about it on her form, and there was no field for it.

## Numbers that are no measurement {#sec:val-no-measurement}

Is water at 20 °C twice as warm as water at 10 °C? By the numbers it looks so. Then change the unit, as we did with the inch. In kelvins the two temperatures are 293.15 K and 283.15 K, and their ratio is 1.035. The doubling is gone (@fig:val-twice-as-warm).

::: figure fig:val-twice-as-warm {fig=f3-01-twice-as-warm width=0.85}
Two temperatures, drawn from the zero of the kelvin. The number in °C is only the red-brown end to the right of the dashed line.
:::

With lengths this could not happen. A stack twice as thick as another is twice as thick in inches also. The reason lies in the zero. A length of zero is no length at all, in any unit. But 0 °C does not mean "no temperature". It is a mark that people have put at 273.15 K, near the point where ice melts [@sibrochure2019, Section 2.3.1]. So a temperature in °C says how far it is from this mark, and @eq:val-number-times-unit holds for the distance and not for the temperature itself. A difference is safe: from 10 to 20 °C is 10 °C of warming, and in kelvins it is also 10.

Other numbers go even less far. On a scale of pain from 0 to 5, a 4 is worse than a 2. Nobody can say that it is twice as bad, for there is no unit of pain to lay beside it. The dictionary of measurement calls such a number an ordinal quantity [@jcgm2012, 1.26]: it gives an order and no more. And a house number or the number of a catalogue has not even an order that means something. It is a name made of digits.

So ask two questions about any number that you meet. What is the unit? And would twice the number be twice the thing?

::: check chk:number-times-unit
1. The third stack of B. G. was 20.0 mm thick. How thick is it in centimetres and in sixteenths of an inch?
2. Two students measure the same sheet. One writes 0.078 mm and the other 78 µm. Who measured better?
3. Which of these are a number times a unit? A height of 1.72 m; a grade of 2 in chemistry; a melting point of 80 °C; a bus with the number 17; 24 students in a class.
4. A friend finds that 50 drops of water have a mass of 2.4 g. What is the mass of one drop? If the scale was wrong by 0.1 g, by how much is the result for one drop wrong?
:::
