---
title: The Light That Is Lost
---

"Absorbed" is a short word with a long bill. You know the lamp now. Where do its photons go before a molecule gets one?

::: figure fig:qyd-where-lost {fig=p9-05-where-light-gets-lost width=1}
A cell seen from the side, with the light from the left. Some light is thrown back at the faces, some passes through, and some is taken by something that you did not want. What is left belongs under the line.
:::

## The faces {#sec:qyd-faces}

Look into a window at night, and you see yourself. A pane of glass throws a few percent of the light back, and a cell for a solution does so too. For light that falls straight on a clear face, two refractive indices are enough to compute the share:

$$ R = \left(\frac{n_1 - n_2}{n_1 + n_2}\right)^2 . $$

The step from air into quartz throws back 4.2 percent at 254 nm. The step from quartz into water throws back only 0.25 percent, because these two are more alike. Together that is 4.45 percent. J. R. Bolton and co-workers measured their cell too and found almost the same number [@bolton2011].

So if you know what the lamp sends and forget the front face, your yield is too small by 4.5 percent. Is this worth a thought? The step from 1.25 to 1.39 was 11 percent, and half of such a step is a lot. But here is the good side of @eq:qyd-relative. If the reference and the unknown stand in the same cell, both lose the same 4.45 percent, and it drops out.

## The product in the way {#sec:qyd-product-in-the-way}

The next loss is sneaky, for it grows while you wait.

At the beginning only your substance takes light. After a while there is product in the flask. What if the product takes light of the same colour? Then some photons go to a molecule that does nothing with them. Fewer and fewer reach the substance that you want to study.

::: figure fig:qyd-product-in-the-way {fig=p9-05-product-takes-the-light width=0.95}
A model. All the light is taken by the flask, the true yield is 0.50, and the product takes the light twice as strongly as the starting substance. Across: the share of the substance that has reacted. Up: the yield that you would report, product divided by all photons that were taken.
:::

::: example ex:qyd-product-in-the-way (Which share is left?)
*The question.* In the model of @fig:qyd-product-in-the-way three tenths of the substance have reacted. Which share of the photons still goes to the substance?

*Compute.* Two kinds of molecules compete for the light, and each counts with its amount times its strength. The substance has 0.7 with the strength 1. The product has 0.3 with the strength 2. So the substance gets
$$ \frac{\qty{0.7}{}}{\qty{0.7}{} + \qty{0.6}{}} = \qty{0.54}{} $$
of the photons, and the product takes the others.

*What the reader of your paper sees.* If you had stopped at a tenth, you would have reported 0.45. At three tenths you report 0.36, and at five tenths 0.28. The molecule still has 0.50.

*Look back.* Your number falls with time, though no molecule has changed its habits. That is the sign to look for. Measure at several times, and draw the yield back to the start.
:::

This happens to the best people. In the paper of 2011 a second counter was tried, one with iodide. Its product takes light of the same colour. The authors saw the yield fall when the laser was stronger. Then much product stands at the front face, and they named this as the probable reason [@bolton2011].

The cure is to stop early. This is why photochemists like to turn the lamp off when a few percent have reacted, and why they need such good instruments to find so little product.

## A ball that catches everything {#sec:qyd-ball}

Must there be a reference at all? For a glow there is another way. The sample is put into a hollow ball that is white inside. All light, from wherever it comes, is thrown to and fro until it gets out through a small hole to a detector. First the ball is empty, then the sample is in it. Some of the lamp light is missing now, and some glow is new. The one divided into the other is the yield, and nobody had to be believed.

Nobody? The detector must judge blue and red light alike, and the ball must do so too. That is a reference again, only a better hidden one. In 2024 three laboratories measured the same samples in this way. For liquids their numbers agreed. For cloudy pieces of ceramic the choice of the "empty" measurement made a doubt of more than 20 percent [@fiedler2024].

::: figure fig:qyd-check-correct {fig=p9-05-check-correct-for-light width=1}
For @chk:qyd-correct. A cell with invented numbers. The light that is thrown back at the rear face is so little that you may forget it.
:::

::: check chk:qyd-correct
1. In @fig:qyd-check-correct 5.00 µmol of photons come to the front face. Go with them through the cell and find how many are taken. What is the yield?
2. Which of the two corrections would drop out in a comparison with a reference in the same cell, and which would not?
3. A student finds the yields 0.42, 0.38 and 0.33 after one, two and four minutes. What do you suspect, and what would you report?
:::
