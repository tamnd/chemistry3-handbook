---
title: When two inputs share a cause
---

You need 75 mL of a solution, and you have a pipette of 25 mL. The maker allows an error of 0.03 mL. You fill the pipette three times and pour all into one flask. How well do you know the 75 mL?

It looks easy. A limit of 0.03 mL gives a standard uncertainty of $0.03/\sqrt{3} = 0.017$ mL, by @eq:bud-flat. There are three volumes in the sum, so the squares add: $\sqrt{3} \times 0.017 = 0.030$ mL.

But there is only *one* pipette. Its ring sits a little too high or a little too low, and we do not know which. It will not move between the first filling and the third.

## Three times the same ring {#sec:prp-one-pipette}

If the ring is 0.02 mL too high, then all three fillings have 0.02 mL too much, and the sum has 0.06 mL too much. No filling can make up for another one. So this doubt does not grow with $\sqrt{3}$. It grows with 3 (@fig:prp-pipettes).

::: figure fig:prp-pipettes {fig=f3-06-pipettes width=0.9}
Three fillings into one flask, done in eight laboratories. (a) Three pipettes, each with its own error: often one makes up for another. (b) One pipette, three times: its error comes back each time. The errors are simulated, with $u = 0.017$ mL for each pipette, and are drawn 300 times larger than the volumes.
:::

::: example ex:prp-pipette (75 mL from one pipette)
*The ring.* One cause for all three fillings: $3 \times 0.0173 = 0.052$ mL.

*The hand.* You do not stop at the ring in the same way each time. Say that repeated fillings scatter by 0.010 mL. This is new luck each time: $\sqrt{3} \times 0.010 = 0.017$ mL.

*Together.* The ring and the hand do not know of each other: $\sqrt{0.052^2 + 0.017^2} = 0.055$ mL, or 0.07 percent of 75 mL.

With three separate errors for the ring we would have said 0.035 mL.
:::

Do you see what we did? We asked about each *cause*, and not about each filling. The ring got one line, and the hand got one line. Then everything was as before.

## The term that did not go away {#sec:prp-shared}

Go back to @der:prp-squares. All of it hung on one step: the product $e_x e_y$ is as often positive as negative, so its mean is zero. In the four boxes of @fig:prp-four-boxes, two of the products were $+1$ and two were $-1$.

If both inputs have the same cause, two of the boxes can never happen. If $e_x$ is $+1$, then $e_y$ is $+1$ too.

::: derivation der:prp-shared (Two inputs with one error) {lean="none: the case of equal errors in the identity eq:prp-cross"}
1. Let the errors have one cause, so that $e_y = e_x$ each time.
2. Then the error of the sum is $2e_x$, and that of the difference is $e_x - e_x = 0$.
3. The uncertainties are therefore
<!-- chb:allow U003 the zero stands for zero grams or zero millilitres -->
$$ u(x + y) = 2u(x) \qquad\text{and}\qquad u(x - y) = 0. $$ {#eq:prp-shared}
4. In between, the mean of $e_x e_y$ is neither zero nor as large as it can be. Then the corner in @fig:prp-right-angle is neither square nor straight.
:::

Two inputs whose errors go up and down together have **correlated uncertainties**. In a sum this is bad luck, and in a difference it is a gift (@fig:prp-shared-and-separate). You have used the gift many times. Weigh by difference on one scale, and its wrong zero disappears, as in @eq:val-difference. Compare salt water with water in the same jug, and the mark disappears (@sec:bud-cancel).

::: figure fig:prp-shared-and-separate {fig=f3-06-shared-and-separate width=0.95}
Two inputs with $u = 1$ g each. With separate causes the sum and the difference are equally uncertain. With one cause the sum gets it twice, and the difference gets nothing.
:::

The guide to uncertainty has an example with ten resistors. All are compared with one standard of 1000 Ω, whose uncertainty is 0.1 Ω. In a row they have 10 000 Ω with an uncertainty of 1 Ω. Whoever adds the squares gets 0.32 Ω, and the guide calls this incorrect [@jcgm2008, 5.2.2].

## Each cause gets one cell {#sec:prp-one-cell}

How do you find such pairs? There is a formula for them, with a new letter for each pair of inputs. You need it when you know only the numbers and not where they come from. But if you know where they come from, there is a simpler way. Look at your inputs and ask each pair three questions:

1. Did the same tool measure both?
2. Was the same solution, standard or table behind both?
3. Was the same guess made for both, such as the temperature of the room?

For each "yes", write the shared cause as an input of its own. In the sheet of @fig:prp-sheet it gets one cell, and all inputs that need it look into that cell. Then move this cell once. The step goes through the whole formula, on all roads at the same time, and what cancels will cancel by itself. The guide to uncertainty gives the same advice [@jcgm2008, 5.2.4].

::: example ex:prp-one-cell (Two weighings on one scale)
A cup has 100 g, and with salt it has 105 g. The display has steps of 0.1 g, so each reading has $u = 0.029$ g. The factor of the scale is 1 with $u = 0.01$. How much salt is it?

*The wrong sheet.* Give the factor to each weighing by itself: 1 percent of 105 g is 1.05 g, and 1 percent of 100 g is 1.00 g. The squares give 1.45 g for 5 g of salt. This is 29 percent.

*The right sheet.* One cell for the factor $q$, and the formula $(D_2 - D_1)/q$. Move $q$ by 0.01, and the result moves by 0.05 g. The two readings add $\sqrt{2} \times 0.029 = 0.041$ g. Together that is 0.06 g, or 1.3 percent.
:::

## A cloud of pairs {#sec:prp-cloud}

Sometimes nobody tells you that two rows of numbers share a cause, but the numbers show it. In Chapter 4 Rayleigh weighed his globe empty and full for three weeks (@sec:tru-globe). Take each full weighing together with the mean of the empty ones before and after it, as he did. (The last one has none after it.) That gives seven pairs, and each pair is a point in @fig:prp-cloud-of-pairs.

::: figure fig:prp-cloud-of-pairs {fig=f3-06-cloud-of-pairs width=0.95}
Seven pairs of weighings of one globe. (a) When the empty globe needs more weights than usual, the full one needs more too, and the points follow a line. (b) The difference of each pair, against its mean and on the same scale. It scatters five times less. Data: [@rayleigh1893].
:::

The empty weighings scatter by 0.78 mg, and the full ones by 0.81 mg. The rule for separate causes foretells $\sqrt{0.78^2 + 0.81^2} = 1.13$ mg for the differences. In truth they scatter by 0.16 mg. New grease on the tap, and a balance that did not stand still, moved both numbers the same way.

So this is the test. If you have repeated pairs, do not combine the two scatters. Compute the difference *for each pair*, and take the scatter of the differences. The numbers know more about their causes than you do.

## The diamond once more {#sec:prp-diamond-again}

Now we can answer a question that we left open. In @ex:prp-diamond we got $1.896 \pm 0.106$ kJ/mol for the step from graphite to diamond. The authors have the same value with ±0.085. Did they make a mistake?

They did not use two separate heats. Diamond and graphite had been burned in the same calorimeter, and so the experiment gave the *ratio* of the two heats, $1.004820 \pm 0.000216$ [@prosen1944]. All that is wrong with this calorimeter is in both, and it cancels. The heat of the diamond in our table was computed from this ratio and from the heat of graphite, $H$:
$$ H_\mathrm{diamond} - H_\mathrm{graphite} = (1.004820 - 1)\,H_\mathrm{graphite}. $$

::: example ex:prp-diamond-again (One cell for graphite)
*Move the ratio.* $0.000216 \times 393.447 = 0.085$ kJ/mol.

*Move the heat of graphite.* $0.004820 \times 0.045 = 0.0002$ kJ/mol.

*Together.* $1.896 \pm 0.085$ kJ/mol, as the authors have it.
:::

The ± of graphite has nearly disappeared, because it was in both. And what is the 0.096 of the diamond? It is $\sqrt{0.085^2 + 0.045^2}$. The doubt of graphite was already inside it. When we combined 0.096 with 0.045, we paid for graphite twice (@fig:prp-diamond-roads).

::: figure fig:prp-diamond-roads {fig=f3-06-diamond-roads width=0.9}
Two sheets for one result. (a) With both heats as separate inputs, the doubt of graphite is counted two times. (b) With the ratio and one heat it nearly disappears. The bars are in kJ/mol. Data: [@prosen1944].
:::

So a table of good numbers is not enough. You must also know how they were made. Before you subtract two values from one table, look if they stand on the same leg.

::: check chk:when-two-inputs-share-a-cause
1. You put ten weights of 10 g on a scale. Each is right to 1 mg. How uncertain are the 100 g if the ten errors are separate? And if all ten were compared with one standard that is itself uncertain by 1 mg?
2. A volume is the difference of two readings on one burette. The burette is filled once, and its marks are all 0.02 mL too low. What does this do to the volume?
3. You find a density with one ruler: length, width and height of a block. The ruler is 0.5 percent too long. How far off is the volume?
4. Why can the cloud of Rayleigh's pairs not tell you *which* cause the weighings share?
:::
