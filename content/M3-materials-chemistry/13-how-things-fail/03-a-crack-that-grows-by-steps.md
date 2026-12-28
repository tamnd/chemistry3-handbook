---
title: A crack that grows by steps
---

## One step for each load {#sec:tir-one-step}

What happens inside the bar while the counter runs? For a long time nothing that you could see. Somewhere at the surface a few rows of atoms glide forward and back, and they do not come back to the same place. A tiny notch grows out of a scratch, a pore or a hard speck. From then on it is a crack, and a crack has a sharp end where the stress crowds (@def:tou-stress-concentration).

Now one load comes. The crack opens, and the metal just in front of its end flows a little, for the stress there is above the yield strength. The end becomes round, and a strip of new surface appears. The load goes, and the crack closes. But the new surface does not grow together again. The crack is one step longer.

::: figure fig:tir-each-load-one-step {fig=m3-13-each-load-one-step width=1 interactive=tir-each-load-one-step}
One crack and a counter of loads. Each load is like the one before, and so is the last. In the printed book four stages stand side by side. The crack is computed from @eq:tir-loads-to-grow.
:::

The steps are small. In a sheet of an aluminium alloy one step was 18 nm on average at the beginning [@hudson1969]. That is the length of some sixty atoms in a row. Nobody hears it, and nobody sees it. But a bar that is loaded twenty times a second takes half a million of them in seven hours.

::: figure fig:tir-rings-on-a-face {fig=m3-13-rings-on-a-face width=1}
How a broken face is read: the start, the curves, and the last part. Between two of the curves that an eye can see lie thousands of loads.
:::

This also explains the face of the crank in @fig:tir-broken-crank. The smooth part was made step by step. The curves in it are *beach marks*: places where the crack rested, or where the load changed, for a day or a winter. The traces of single loads are far finer, and one needs an electron microscope for them. They are called [striations]{.idx}.

## Slow, and then fast {#sec:tir-slow-then-fast}

In a study of 1969 wide sheets got a short slit in the middle, and then the load swung between 0 and 69 MPa. That is about a seventh of the strength. The number of loads was written down whenever the crack had reached the next line of a fine grid [@hudson1969].

::: figure fig:tir-slow-then-fast {fig=m3-13-slow-then-fast width=1}
The half length of a crack in sheets of the alloy 2024-T3. Points: measured, means of repeated tests [@hudson1969]. Curve: @eq:tir-loads-to-grow, fitted to the last point only.
:::

The crack needed 142,000 loads to grow from 2.5 mm to 5 mm. That is half of all the loads in the picture. The last 5 mm took only 6,000. A crack spends most of its life being short. When it has become easy to see, most of the time is over.

Why does it speed up? The load is the same, but the crack is longer, and so its end feels more. The number for this we know from Chapter 4: $\Delta K = \Delta\sigma\sqrt{\pi a}$. In 1961 the engineer Paris showed with experiments that the step for one load depends on this number. In 1963 he and Erdogan drew a power law through the data [@wikipediaparislaw2026]. For the sheets here a fourth power fits well over most of the range [@hudson1969]:
$$ \frac{\mathrm{d}a}{\mathrm{d}N} = C\,(\Delta K)^4 . $$ {#eq:tir-paris}

::: derivation der:tir-loads-to-grow (How many loads from here to there?)
*Put in $\Delta K$.* With $\Delta K^4 = \pi^2\,\Delta\sigma^4\,a^2$ the step is
$$ \frac{\mathrm{d}a}{\mathrm{d}N} = C\pi^2\Delta\sigma^4\,a^2 . $$

*Part the two.* All that belongs to the length goes to the left:
$$ \frac{\mathrm{d}a}{a^2} = C\pi^2\Delta\sigma^4\,\mathrm{d}N . $$

*Add up from $a_1$ to $a_2$:*
$$ N = B\,\Bigl(\frac{1}{a_1} - \frac{1}{a_2}\Bigr), \qquad B = \frac{1}{C\pi^2\Delta\sigma^4} . $$ {#eq:tir-loads-to-grow}
:::

Read it. When $a_2$ is large, $1/a_2$ is almost nothing. Then the number of loads hangs on the *start* and hardly on the end. A sheet that bears a longer crack at last does not live much longer. A sheet that starts with half the crack lives twice as long. That is why people polish and round off the places where a crack could begin.

*Does it fit?* The last measured point fixes $B = 780{,}000$ loads times millimetres. For 5.08 mm the equation then says 154,000 loads. Measured were 142,000. That is not bad for a rule with one free number.

## How long is too long? {#sec:tir-last-length}

The steps end when the crack has the length at which it runs by itself. We found this length in Chapter 4 @eq:tou-k. Solve it for $a$, and take the highest stress that will ever come:
$$ a_\mathrm{last} = \frac{1}{\pi}\Bigl(\frac{K_\mathrm{Ic}}{\sigma}\Bigr)^2 . $$ {#eq:tir-last-length}

::: example ex:tir-window (The last crack beside a window)
*The question.* In the skin of a hull that we made up the stress is 95 MPa. The sheet has a toughness of 35 MPa m$^{1/2}$. Which crack is the last one?

*Put it in.* $35/95 = 0.368$, squared 0.136, divided by $\pi$: $a = \qty{0.043}{m}$. So the half length is 43 mm, and from end to end it is 86 mm, as long as a finger.

*Now at the corner of a window.* There the stress may be three times as high over a short way. For 285 MPa the same equation gives 4.8 mm.

*Look back.* Three times the stress makes the last crack *nine* times shorter. The corner decides twice: the crack starts there first, and there it may be only short.
:::

::: figure fig:tir-corner-round-or-square {fig=m3-13-corner-round-or-square width=1}
Lines of force round two windows. Where they crowd, the stress is high. Computed for a plate that is pulled up and down.
:::

## The tank test that said too much {#sec:tir-first-jet}

In 1954 two aircraft of the first type of jet airliner came apart in the air within three months, and all 56 people on board died. The cabin of such an aircraft is blown up a little on each flight, because the air outside is thin. So one flight is one load. The average stress near the corners of the windows had been calculated as less than half the strength. A whole cabin had even been tested, and it had borne 16,000 loads [@faafirstjet2026].

The investigators took an aircraft that had 1,230 flights behind it. They laid its cabin into a tank of water and filled it with water, for water does not burst apart as air does. Then they pressed and let go, again and again. After 1,830 more loads the skin tore, and the crack had started at the corner of a squarish window [@faafirstjet2026]. That makes about 3,000 loads, and not 16,000. The two aircraft had 1,290 and 900 flights.

*Why did the first test say 16,000?* The maker had been careful and had pressed that cabin to *twice* the working pressure before, to show how strong it was. At the corners the metal had flowed. When the pressure went down again, the skin around squeezed these places together, and a place that is squeezed does not tear so soon. The strongest test had made this one cabin better than all the cabins that flew.

You can find the same in our data. Bars of 24S-T3 that were pulled again and again, but never pushed, lived 160,500 loads on average at 276 MPa. Other bars first got 3,600 loads at 379 MPa and then the 276 MPa. They should have been damaged. Instead they held for more than 1.2 and more than 5.8 million loads, and nobody saw them break [@grover1951]. After 24,000 of the high loads the good luck was over: then only 35,000 to 56,000 of the small loads were left.

So "tested with the double load" is a sentence about *once*. It says nothing about "again and again". A later model of the same aircraft got oval windows [@faafirstjet2026].

## When does somebody have to look? {#sec:tir-when-to-look}

If cracks grow slowly and predictably, one can live with them, as long as somebody looks in time. That needs three numbers. *What is the shortest crack that we will surely find? What is the last length? How many loads lie between them?*

::: figure fig:tir-eye-dye-ultrasound {fig=m3-13-eye-dye-ultrasound width=1}
Three ways to look for a crack. The numbers are half lengths of a crack through a sheet that a trained inspector must be able to find surely, from a standard [@nasastd5009c2023].
:::

The first number is a surprise for most people. It is not the smallest crack that somebody *once* found. In a standard of NASA it is the crack that is found in nine cases of ten, and this with a confidence of 95 percent [@nasastd5009c2023]. For a crack through a sheet that is a half length of 2.5 mm with a coloured or glowing liquid that creeps into the crack, and 1.3 mm with a coil that feels electric currents in the metal. For the bare eye the table has no line at all.

::: example ex:tir-when-to-look (A plan for looking)
*The question.* The sheet of @fig:tir-slow-then-fast is part of a machine that loads it 2,000 times a day. Inspectors surely find a half length of 5.1 mm. The part has to go when the crack has 25 mm. How often must they look?

*Count the loads between.* The table says 142,000 loads for 5.08 mm and 262,000 for 25.4 mm. Between them lie 120,000 loads, or 60 days.

*Do not look once in 60 days.* Then a crack that was just missed has the whole way free. Take a third, 20 days. Then there are three chances to find it.

*Look back.* We used two numbers that we did not measure on this machine. For a real part the lives scatter, too (@ex:tir-scatter), and a careful plan would be shorter again.
:::

::: figure fig:tir-check-when-to-look {fig=m3-13-check-when-to-look width=1}
For check question 1. A crack in an invented part, with the length that is surely found and the last length.
:::

::: check chk:tir-a-crack-that-grows
1. From @fig:tir-check-when-to-look read how many loads lie between "surely found" and "too long". How often would you look, if you want three chances?
2. A new polish makes the first scratches half as deep. What does @eq:tir-loads-to-grow say about the life, when the last length is far away?
3. A maker chooses a sheet with twice the toughness. What happens to the last length, and why does the life grow only a little?
:::
