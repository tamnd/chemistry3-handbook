---
title: A result is a range
---

The class of 24 has to give an answer. How thick is the paper? One student says 0.0770 mm, another one 0.0797 mm, and somebody points at the 0.0466 in the list. They argue about which number is right. The way out is to stop looking for *the* number.

## Error, uncertainty and mistake {#sec:val-three-words}

Three words get mixed up in such an argument. They mean three different things.

::: definition def:val-error (Error, uncertainty and mistake) {lean="none: a definition of words, with nothing to prove"}
The **measurement error** is the result minus the true value. The uncertainty is the width of the range in which the true value may lie, as far as we know. A mistake is something that went wrong in the work and could have been avoided.
:::

Take the coin on the kitchen scale once more. The display is 8 g, and the coin has 7.52 g. So the error is $8 - 7.52 = +\qty{0.48}{g}$. It is one number, and it has a sign. We could compute it only because we took the mass from somewhere else. With your own coin and only this scale, you do not know the error. You know that it lies between −0.5 and +0.5 g, and the typical size of it is 0.29 g. That is the uncertainty. It has no sign, and it says something about your knowledge. @fig:val-error-and-uncertainty shows both for two coins.

::: figure fig:val-error-and-uncertainty {fig=f3-01-error-and-uncertainty width=0.85}
Two coins, one display. The error is the arrow from the true mass to the display, and it differs from coin to coin. The uncertainty is the same for both, because it depends on what the display tells you.
:::

The second coin in the picture has 7.94 g. Its error is only 0.06 g. Is the result for this coin better? If you know nothing but the display, you cannot say so. A result can be uncertain and still lie close to the truth, by luck. This is also the reason why nobody can write the error of a measurement beside the result. If we knew it, we would subtract it, and no error would be left.

And did the scale make a mistake? No. It is built to round, and it rounded. Errors come with every measurement, also with the most careful one. The word sounds like blame, and it is not meant so.

## One number that does not belong {#sec:val-one-mistake}

@fig:val-mistake-in-the-table has all 96 results of the class. 95 of them form a crowd from 0.0655 to 0.0864 mm, and one lies far to the left.

::: figure fig:val-mistake-in-the-table {fig=f3-01-mistake-in-the-table width=1}
The 96 results of the class, each one a dot. Dots stand on each other when they fall into the same piece of 0.0005 mm. Data: [@youden1984, Table 2].
:::

It is the fourth result of student U. Her first three are 0.0759, 0.0766 and 0.0772 mm, and then comes 0.0466 mm. The paper did not get thinner. Youden writes that this appears to be a mistake, and he leaves the number out of his mean [@youden1984, Table 2]. We can guess what happened. Read the wrong page number, count the sheets wrong, or write a 4 where a 7 should be: 0.0766 would fit well. But it is a guess, and nobody can ask student U today.

A mistake is not a part of the uncertainty. A range that would cover all possible slips of the pen would be so wide that it says nothing. The guide for uncertainty says the same: it is not meant to account for mistakes [@jcgm2008, 3.4.7]. Against mistakes there are other means. Write down what you read and not only what you computed. Do each reading twice. Look at your numbers while the thing is still on the table, because then you can measure once more.

Be careful with the opposite too. A number is not a mistake because you do not like it. The 0.0466 is far from everything else, and even so we can only say "appears to be". Chapter 10 comes back to the question of when a result may be left out.

## The fifth box {#sec:val-the-fifth-box}

In @fig:val-parts-of-a-result the last box was empty. What do we write there for B. G.?

Her ruler leaves 0.0002 mm at best, and we saw that this is too small to explain her four results. So the doubt has to come from the results themselves. Their mean is 0.0770 mm. Chapter 3 shows how to get the standard uncertainty of a mean from its readings, and here it gives 0.0006 mm. So the whole result is this: the thickness of one sheet of this book, pressed by hand, is
$$ \qty{0.0770}{mm} \pm \qty{0.0006}{mm}. $$

How many digits does it need? @fig:val-result-as-a-band shows the result as a band under three strengths of a lens. The doubt is in the fourth decimal, so a fifth decimal would be ink without meaning. And if you stop after the second decimal and write 0.08 mm, you throw away something that B. G. knows. Two rules are enough:

- write the uncertainty with one digit, or with two when the first is a 1 or a 2;
- write the value down to the same decimal place as the uncertainty.

::: figure fig:val-result-as-a-band {fig=f3-01-result-as-a-band width=1 interactive=result-as-a-band}
One result under three lenses. From far away it is a point. Under the strongest lens there is no point left, and the result is a band.
:::

There is a short form for tables. The digit in brackets is the uncertainty, and it belongs to the last digit of the value: 0.0770(6) mm.

Now we can answer the question from the beginning of the chapter. How much of 0.0775 mm do you believe? The 7 after the first zero is safe. The second 7 is probably right or wrong by one, and the 5 tells us almost nothing. That was close to the second answer.

## What a range is good for {#sec:val-what-a-range-is-good-for}

With a range you can do something that you could not do with a number. You can say whether two results fit together.

Suppose that the factory says the paper is 0.0762 mm thick. The mean of B. G. is 0.0008 mm higher. That is a little more than one uncertainty of 0.0006 mm, and a typical distance is no reason for an argument. Had she written only 0.0770, you would see two different numbers and could not tell if this means anything. (The factory is made up.) If the factory says 0.0700 mm, the distance is almost twelve uncertainties, and somebody should look for a reason. It could be a mistake or a wrong zero, or she may have pressed too lightly.

@fig:val-three-views-of-a-weighing brings this chapter together. You see a display. Behind it are things in great number, which push the pan down and up. And on paper it becomes a range.

::: figure fig:val-three-views-of-a-weighing {fig=f3-01-three-views-of-a-weighing width=1}
Three views of one weighing. (a) The display of a scale. (b) What the scale feels: the weight of the grains and the pushes of the air. The particles are drawn much too large. (c) What we may write: a range, and not a point.
:::

::: check chk:a-result-is-a-range
1. A bottle says 500 mL. You find 497 mL with a measuring cylinder. Is −3 mL the error of your measurement?
2. Round these results: 12.3478 g with an uncertainty of 0.0312 g, and 250.61 mL with an uncertainty of 1.4 mL.
3. What does 7.521(34) g mean?
4. A student reads 36.2 mL and writes 32.6 mL into her notebook. Is this an error, an uncertainty or a mistake? What helps against it?
:::
