---
title: Small loads, many times
---

## Back and forth {#sec:tir-back-and-forth}

Think of the axle under a railway wagon. The weight presses on it and never changes. But the axle turns, so a point on its surface is pulled when it is below and pushed when it is above. After half a turn it is the other way round. At each turn this point goes through one full swing, and on 100 km of track that happens about 35,000 times.

::: figure fig:tir-swing-of-a-load {fig=m3-13-swing-of-a-load width=1}
The stress at one point of a turning axle. One swing, from the highest stress to the lowest and back, is one load.
:::

Three words describe such a swing. The *highest stress* is what the point feels at the worst moment. The *height* $\Delta\sigma$ is the way from the lowest stress to the highest. And $N$ is the number of loads, each swing counted once. When pull and push are equal, as in the axle, $\Delta\sigma$ is twice the highest stress. In a lift rope the stress goes only between small and large, and never to a push.

::: definition def:tir-fatigue (Fatigue) {lean="none: a word for something that is seen in tests, not a statement"}
**Fatigue** is the growth of damage under a load that comes again and again. It can break a part although each single load is far below the tensile strength.
:::

The word comes from people, and it leads us astray in one point. A tired person sleeps and is fit again. A tired metal does not recover. Whatever a load has done stays done.

## Thousands of loads and one bar {#sec:tir-thousands-of-loads}

How does one measure this? You need a machine that never gets bored, a counter, and many bars that are all made in the same way. In 1951 three engineers published such a series for the sheets of which aircraft were built [@grover1951]. Their machine pulled and pushed each flat bar about eighteen times a second. The counter stopped when the bar was in two.

::: figure fig:tir-measured-curve {fig=m3-13-measured-curve-of-two-alloys width=1}
The life of nine bars, pulled and pushed equally. The two alloys are 24S-T3, an aluminium alloy with copper, and SAE 4130, a steel. Data from [@grover1951].
:::

::: definition def:tir-curve (Fatigue curve) {lean="none: a plot of measured lives"}
A **fatigue curve** shows how many loads $N$ a bar lives when each load has the same height. The stress stands on the upright axis and $N$ on the other one, with powers of ten.
:::

Each point is one dead bar. Read the picture from left to right. The aluminium bar at 345 MPa lived for 13,100 loads, and at 172 MPa it was 1.17 million. The stress went down to one half, and the life became *ninety times* as long. In nearly all of physics half the cause gives half the effect. Here it does not, and this is why our feeling for "a bit less load" is so poor.

On paper with powers of ten on both axes the points lie near a straight line. Basquin found this in 1910, in the test data of Wöhler [@wikipediafatigue2026].

::: law law:tir-basquin (Basquin's rule) {lean="none: a rule found in measured lives, not a statement that follows from others"}
For many metals, and in a middle range of lives,
$$ \Delta\sigma = A\,N^{-b} , $$ {#eq:tir-basquin}
with two numbers $A$ and $b$ that belong to the material, its surface and the kind of load.
:::

It is a rule and not a law of nature. Nobody derived it, and it has two ends. On the left it must stop, for no bar bears more than its tensile strength. On the right some metals leave the line, as you will see in @sec:tir-a-floor.

::: example ex:tir-two-alloys (Two slopes)
*The question.* Which numbers $b$ belong to the two alloys in @fig:tir-measured-curve?

*Take logarithms.* @eq:tir-basquin becomes $\log\Delta\sigma = \log A - b\log N$. That is a straight line with the slope $-b$.

*Quick, with two points.* For the aluminium alloy the stress halves between 13,100 and 1,169,000 loads. The logarithm of the stress falls by 0.301, that of $N$ grows by 1.951. So $b\approx0.301/1.951 = 0.154$.

*With all points.* The best line through the four bars has $b = 0.156$. The five steel bars give $b = 0.077$.

*Look back.* The steel has the flatter line. A flat line sounds good, but it has a dangerous side: a small error in the stress is a large error in the life. We look at that next.
:::

## Ten percent less {#sec:tir-ten-percent}

Now the bars answer the question from the start of the chapter. What happens when each load gets 10 percent smaller?

::: derivation der:tir-ten-percent (From the stress to the life)
Write @eq:tir-basquin for two loads and divide:
$$ \frac{\Delta\sigma_2}{\Delta\sigma_1} = \Bigl(\frac{N_2}{N_1}\Bigr)^{-b} . $$
Then solve for the lives:
$$ \frac{N_2}{N_1} = \Bigl(\frac{\Delta\sigma_1}{\Delta\sigma_2}\Bigr)^{1/b} . $$ {#eq:tir-life-ratio}
$A$ has gone. Only the slope is left.
:::

For the aluminium alloy $1/b$ is 6.4, and $(1/0.9)^{6.4} = 1.97$. The bar lives *twice* as long. For the steel $1/b$ is 13, and the life becomes 3.9 times as long. Ten percent was a small change in the load and not at all in the life.

Read it the other way round, too. Somebody adds a second rack to a trailer, and each load becomes 10 percent higher. Half of the life is gone, and nobody sees it on the trailer.

::: figure fig:tir-load-and-life {fig=m3-13-load-and-life width=1 interactive=tir-load-and-life}
Set the stress and read the life, for the two alloys of @fig:tir-measured-curve. In the printed book the picture stands at 200 MPa.
:::

## Four equal bars {#sec:tir-four-equal-bars}

So far each stress had one life. But the engineers did not trust one bar. Four times they put in the same kind of bar, cut from the same sheets, polished in the same way, and set the same load.

::: example ex:tir-scatter (Four bars, one load)
*The question.* At a highest stress of 414 MPa the four bars were pulled and let go again, but never pushed. They broke after 15,900, 18,900, 34,200 and 43,000 loads. How sure is a life?

*The spread.* The longest life is $43{,}000/15{,}900 = 2.7$ times the shortest. The mean is 28,000, and not one bar is near it.

*Was the machine bad?* If one bar had felt a stress that was 5 percent too high, its life would be shorter by a factor of 1.4 @eq:tir-life-ratio. So the machine does not explain 2.7. The bars themselves are different.

*Look back.* A tensile strength of the same metal scatters by a few percent. A life scatters by a *factor*. That is not bad work. It is the nature of the thing.
:::

Why? The strength is an average over the whole bar, for all rows of atoms share the load. The life hangs on the *worst place* of the bar: the deepest scratch, the largest grain that lies badly, a hard speck near the surface. Each bar has another worst place.

::: figure fig:tir-four-equal-bars {fig=m3-13-four-equal-bars width=1}
Ten bars of each of two aluminium alloys, all at 379 MPa and never pushed. One line is one bar. Data from [@grover1951].
:::

The same report has a larger series, and it teaches more. Ten bars of the first alloy lived from 73,000 to 180,000 loads. Ten bars of a second one, 75S-T6, lived from 53,800 to 361,800. The mean of the second alloy is 102,000 loads, but seven of its ten bars did not reach even 80,000. One single bar pulled the mean up. *Which number would you print in a book for engineers?* Certainly not the mean. A part is not safe because the average part is safe.

::: remark rem:tir-promise (What a maker may promise)
A promise has to cover the worst part that will ever be built, and that one was not among ten test bars. So a maker takes a line far *below* all points, or divides the measured life by a large number. How large is a question of statistics, and Volume M7 has the tools. The last question of @lab:tir-bars-that-tired lets you feel the problem.
:::

## A floor for some {#sec:tir-a-floor}

Look again at the steel. At 328 MPa a bar broke after 3.9 million loads. The next bar got 310 MPa, only 5 percent less. The line says that it breaks after about 6.4 million. It did not. After 13.7 million loads it was still whole, and the engineers stopped the machine.

::: figure fig:tir-some-have-a-floor {fig=m3-13-some-have-a-floor width=1}
The end of the two curves. An arrow is a bar that did not break before the machine was stopped.
:::

Several steels and some alloys of titanium behave like this. Below a certain stress they seem to live for ever, and this stress is called the [fatigue limit]{.idx}. Aluminium and copper have no such floor. Even a small swing breaks them in the end [@wikipediafatiguelimit2026]. The reason lies in what the small atoms in a steel do to the rows that want to glide, and Volume M8 tells it.

Two warnings belong to the floor. "For ever" means "longer than anybody waited". And the floor belongs to smooth bars in clean air. A pit from rust or a deep scratch takes it away.

::: example ex:tir-hinge (A hinge for five years)
*The question.* The hinge of a flap, made of our aluminium alloy, moves 200 times a day, and it shall live for five years. How high may the stress be?

*Count first.* $200\times365\times5 = 365{,}000$ loads.

*Ask the line.* With pull and push equal, the four bars give a highest stress of 204 MPa for this life.

*Now the scatter.* At 204 MPa about every second hinge would break before the five years are over, for the line runs through the *middle* of the bars. Take ten times the number of loads, 3.65 million. Then the line gives 143 MPa.

*Look back.* That is less than a third of the strength of 503 MPa, and we had to go beyond the last measured point, which lies at 1.2 million. So the honest answer to the maker is: "Take less than 143 MPa, and test hinges, not only bars."
:::

::: figure fig:tir-check-read-a-life {fig=m3-13-check-read-a-life width=1}
For check question 1. The fatigue curve of an invented alloy.
:::

::: check chk:tir-small-loads-many-times
1. Read from @fig:tir-check-read-a-life the life at 200 MPa and at 100 MPa. Which slope $b$ has the line?
2. A line has $b = 0.10$. The load goes up by 7 percent. What happens to the life?
3. Somebody tested one bar for 10 million loads, and it did not break. He writes: "This metal has a fatigue limit." What is missing?
:::
