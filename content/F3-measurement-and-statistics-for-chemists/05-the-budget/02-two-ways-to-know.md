---
title: Two ways to know
---

Five open places wait for five numbers. All of them have to be in the same money, or you cannot add them later. We take the standard uncertainty of @def:val-standard-uncertainty, the typical distance from the true value, and give it in percent of the result.

Where do you get such a number? For the hand it is easy, because you have watched it.

## You can watch it happen {#sec:bud-type-a}

In the lab of Chapter 3 you filled the same syringe 20 times. The masses scattered by $s = 0.097$ g in our simulated run. That is what one fill does. Here there are five fills in one cup, and their errors do not know of each other, so their squares add. The sum scatters by
$$ \sqrt{5} \times \qty{0.097}{g} = \qty{0.22}{g}, $$
and this is 0.43 percent of 50.7 g (@fig:bud-type-a).

::: figure fig:bud-type-a {fig=f3-05-type-a width=0.9}
The hand, watched 20 times. Above are the masses of 20 single fills, as in Chapter 3. Below is what they foretell for five fills in one cup. The range has one standard uncertainty on each side. Simulated.
:::

You did not need the five fills of today for this. You can use older readings, as long as the work was the same: the same syringe, the same person, the same care.

Now try this with the marks.

## You can only ask somebody {#sec:bud-type-b}

Say that the line at 10 mL sits a little too far out, and each fill has 10.2 mL. Then all five fills have too much. Fill it twenty times, and all twenty have too much. The scatter does not get wider by the smallest bit. This is the shared push of @sec:sca-shared-push once more, and you see it in @fig:bud-five-fills-one-mark.

::: figure fig:bud-five-fills-one-mark {fig=f3-05-five-fills-one-mark width=0.95}
Two syringes, five fills each. (a) The mark is right. (b) The mark lets 0.2 mL too much in. Both groups scatter alike, and no reading in (b) says that it is off. The numbers are made up.
:::

So your own readings are silent here. Somebody else has to tell you, and that is the maker. A syringe that is sold for medicine has to obey a standard. For syringes of more than 5 mL the volume that comes out may differ from the mark by 4 percent at most, and for smaller ones by 5 percent [@campino2018]. With this you know something. It is a limit and not yet a standard uncertainty, and the next section turns one into the other.

::: definition def:bud-types (Type A and type B) {lean="none: a definition of words, with nothing to prove"}
An uncertainty that you compute from the scatter of repeated readings comes from a **type A evaluation**. An uncertainty that you find in any other way comes from a **type B evaluation**.
:::

"Any other way" is a wide door. The guide to uncertainty lists what may come through it: older measurements, experience with such materials and tools, the data of the maker, the certificate of a calibration, the uncertainty that stands beside a number in a handbook [@jcgm2008, 4.3.1]. @fig:bud-type-b shows three of them.

::: figure fig:bud-type-b {fig=f3-05-type-b width=1}
Three places where an uncertainty of type B can come from: a tolerance printed on glass, a certificate, and a line in a table. All numbers in the picture are examples.
:::

The letter belongs to your way of knowing and not to the cause. Buy ten syringes of ten makers and weigh one fill of each. Then the marks scatter before your eyes, and the same cause has become type A. And if you have never tested your hand, you guess it, and it is type B.

## Is a guess as good as a measurement? {#sec:bud-a-guess}

Type A sounds like science and type B like hearsay. Look at an example before you decide.

Two people need the uncertainty of the same pipette. Ann fills it twice, weighs the water and computes $s$. Bo reads the certificate, where the maker has tested it a hundred times. Whose number do you trust? By @eq:sca-s-of-s an $s$ from two readings is uncertain by about 70 percent of itself. It is nearly worthless, although Ann measured it with her own hands.

The guide says it without mercy: a type B evaluation "can be as reliable as a Type A evaluation, especially in a measurement situation where a Type A evaluation is based on a comparatively small number of statistically independent observations" [@jcgm2008, 4.3.2]. And the two types do not name two sorts of doubt. Both give a typical distance, and once it is found, nobody can see where it came from (@fig:bud-one-line-two-sources).

::: figure fig:bud-one-line-two-sources {fig=f3-05-one-line-two-sources width=0.8}
One uncertainty, found in two ways. The left range comes from ten weighings and the right one from a certificate. In the budget they count the same. The numbers are made up.
:::

But what about our kitchen scale? No paper came with it, and we have not tested it. So we have to guess, and we guess that it is right to within 2 percent. Is this allowed?

It is, if you say so. Write "guess" beside the line, and say what you based it on. Then a reader who knows better can put in a better number. What you must not do is leave the line empty. An empty line does not say "I do not know". It says "zero", and that is the boldest guess of all.

This is why a budget has a column that many forget: *how do I know?* So far ours looks like this.

| Line | What we know | How do we know? | Type |
| ---------------- | -------------------- | ------------------------------ | ---- |
| marks of the syringe | within ±4 percent | the standard for syringes | B |
| factor of the scale | within ±2 percent | our guess | B |
| hand at the syringe | $s = 0.097$ g for one fill | 20 fills, simulated | A |
| steps of the display | 0.1 g, at zero and at the end | read from the display | B |
| temperature | between 17 and 23 °C | our guess for a room | B |

The hand is the only line that you could find by repeating the work. Four of five lines would be missing from a report that gives only the scatter.

::: check chk:two-ways-to-know
1. A bottle says "0.100 mol/L ± 0.5 %". Is this type A or type B for you? And for the people who filled the bottle?
2. You weigh the same stone ten times and compute $s/\sqrt{10}$. Name one doubt about the mass that this number does not contain.
3. A friend says: "I leave out the temperature, because I have no idea what it was." What do you answer?
4. In Chapter 4 you subtracted a wrong zero from each reading. Is there still a line for the zero in the budget?
:::
