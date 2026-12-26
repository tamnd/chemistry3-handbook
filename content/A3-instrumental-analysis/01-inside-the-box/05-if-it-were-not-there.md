---
title: If it were not there
---

It is time to go back to the two laboratories. Each of them now fills an equal bottle with pure water, with no dye in it, and reads it. The first machine says 0.1747. The second machine says 0.2.

Think for a moment about what this means before you read on.

## The question of this volume {#sec:ins-the-question}

The first machine said 0.2134 for the bottle with the dye. Without the dye it says 0.1747. So only the difference, 0.0387, has anything to do with the dye. The rest, more than four fifths of the number, was the bottle: its wall throws back some light, and so does the water. The expensive number with its four digits was mostly a statement about a *bottle*.

And how sure is the 0.0387? We know from @sec:ins-too-coarse that one reading trembles by 0.006. Both readings do, so the difference trembles by $\sqrt{2} \times 0.006 = 0.008$. The first laboratory can write $0.039 \pm 0.008$. That is not much, and it is honest.

The second machine said 0.2 with the dye and 0.2 without it. It says that the dye makes a difference of less than about one step, 0.1. This is honest too. It does not say that there is no dye.

*Which number knows more about the dye?* The first machine does, but only after its owner has asked the second question. Before that, neither of the two numbers said anything about the dye.

::: figure fig:ins-one-question {fig=a3-01-summary-one-question width=1}
The question of this volume, on one card. Ask it before you believe a number.
:::

**What would the instrument show if the substance were not there?** This is the question of the whole volume. You will ask it of flames, of columns, of magnets and of electrodes. It sounds almost too simple. Yet when a result turns out to be wrong, this question was often not asked, or it was asked and the answer was not written down.

## What each instrument says for nothing {#sec:ins-empty-readings}

No instrument shows zero for nothing. What it shows depends on its boxes, so you can guess it before you measure (@fig:ins-six-empty).

::: figure fig:ins-six-empty {fig=a3-01-six-empty-readings width=1}
Six instruments, and what each of them shows when the substance is not there.
:::

Some of these need a word.

- A *spectrophotometer* with the shutter closed shows its dark current. With water in the cup it shows nearly all of the light, but not all of it, since the cup throws some back.
- A *flame* glows by itself, and it glows brighter when salt water goes in.
- An *electrode* has no zero at all. In pure water its voltage wanders about, because hardly any ions are there to hold it.
- A *mass spectrometer* counts the ions of the air and of the grease in its pipes.

For light there are two different empty readings, and people mix them up. One is the *dark*, $y_0$: no light at all. The other is the *blank*, $y_\mathrm{B}$: all of the light, with everything in its way except the substance. A transmittance needs both of them,
$$ T = \frac{y - y_0}{y_\mathrm{B} - y_0} , \qquad A = -\log_{10} T . $$ {#eq:ins-dark-and-blank}

::: example ex:ins-dark-and-blank (What the dark is worth)
A detector shows \qty{0.018}{V} in the dark and \qty{0.806}{V} with the blank. One sample gives \qty{0.412}{V} and a second, dark one gives \qty{0.026}{V}. Find both absorbances. What happens if somebody forgets the dark?

*Solution.* With the dark: $T_1 = (0.412 - 0.018)/(0.806 - 0.018) = 0.500$, so $A_1 = 0.301$. For the second one $T_2 = 0.008/0.788 = 0.0102$, so $A_2 = 1.99$.

Without the dark: $0.412/0.806 = 0.511$ gives 0.291, and $0.026/0.806 = 0.032$ gives 1.49.

*Check.* The pale sample is wrong by 3 percent, and the dark one is wrong by a quarter. This has to be so. When little light is left, the little that belongs to the box counts most. Forgetting the dark bends a calibration line at its upper end, and it looks as if the chemistry had gone wrong.
:::

## What goes into a blank {#sec:ins-into-a-blank}

Water in a cup is a blank for a dye in water. What is the blank for a metal in *sea water*?

Salt changes how light goes through the cup. It changes a flame and it changes how a drop dries. If the blank is pure water, then the difference between sample and blank has two causes, the metal and the salt. You asked one question and got the sum of two answers. So the blank must have the salt in it.

Here is the rule. **A blank has everything that the sample has, in the same amounts, and has gone through the same steps, except for one thing.** The one thing is what you want to know (@fig:ins-into-blank). The rule sounds like that of a fair test, and it is the same one.

::: figure fig:ins-into-blank {fig=a3-01-what-goes-into-a-blank width=1}
How a good blank is made. It has the same cup, the same water and the same salt, and the same person has shaken it. Only the substance is missing.
:::

*The same steps* are easy to forget. Suppose that the sample stood in a plastic bottle for a week, and then somebody filtered it. If the filter gives off a trace of the metal, then a blank that never saw the filter will not tell you. The blank must have the same week, the same bottle and the same filter.

Often such a blank cannot be had. There is no sea without its metals, and no blood without its sugar. Then one takes the next best thing: water with the same salts in it. Or one leaves the blank and adds a known amount of the substance to the sample itself (@sec:cal-order). The report must say what the blank was. A report that says only "minus the blank" has kept the most important sentence to itself.

::: check chk:if-it-were-not-there
1. @fig:ins-check-blank shows three cups that call themselves the blank for a colour test on orange juice. The test puts a drop of a reagent into clear, filtered juice. Which cup is the best one, and what is wrong with each of the others?
2. A meter shows \qty{0.012}{V} in the dark, \qty{0.612}{V} for the blank and \qty{0.312}{V} for the sample. What is the transmittance?
3. A balance shows 0.000 with nothing on it. Is this its empty reading for \qty{20}{g} of sugar in a bowl?
4. A page on the internet says: "The device found 12 units of the poison in tap water." Which one question do you ask?
:::

::: figure fig:ins-check-blank {fig=a3-01-check-the-best-blank width=1}
Three cups that call themselves the blank. For the check question.
:::
