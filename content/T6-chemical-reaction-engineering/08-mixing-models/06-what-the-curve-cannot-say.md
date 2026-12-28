---
title: What the curve cannot say
---

"The conversion will be 0.7275", says the report, and under it stands a signature. Would you sign it? The four digits come from a computer that did not know where the salt went. An engineer who signs a prediction signs its doubt as well.

## First the account {#sec:mdl-first-the-account}

A curve is made from a tracer. So first ask whether the tracer was all there. Chapter 7 gave three tests, and they need only the record, the volume and the flow.

- *Found.* The area multiplied by the flow is the salt that passed the probe (@eq:rtd-found). Compare it with what was put in.
- *The clock.* In a steady closed vessel the mean of the curve is the space time (@prop:rtd-mean-is-space-time). Compare them.
- *The end.* Did the record run until nothing more came, and what was called nothing (@sec:rtd-tail)?

::: figure fig:mdl-what-was-found {fig=t6-08-what-was-found width=1}
Test 2.1 from Sheffield, the best one of the four in Chapter 7. More than a third of the salt was never seen. Four places where it can be, and what each would do to the curve.
:::

When salt is missing, the curve speaks only for the part that was found. You can divide by the area, and then the shares add up to 1, and the picture looks perfect. But dividing does not bring the salt back. It says in silence that the lost part behaved like the rest.

## Then another day {#sec:mdl-another-day}

The curve belongs to one vessel on one day. What may change before the reaction runs in it?

*Another flow.* Can you take the curve of a slow stream and shrink the time for a fast one? For a well-stirred tank yes, and for a long tube with a wild stream nearly. In general no. Tests 1.1 and 1.4 of Chapter 7 had the same vessel, the same water and the same stirrer, and the flow was 0.22 and 0.60 L/min. They gave $N = 0.8$ and 1.8. The shape has changed, and not only the scale. (In both a good part of the salt was missing, so take this as a warning and not as a law.)

*Another temperature.* The rate constant changes a lot, and this you can compute. The curve changes a little, because warm water is thinner. But if the reaction makes heat, each part of the vessel has a temperature of its own, and the sum over the ages breaks down (@prop:mdl-first-order-needs-only-the-curve). For a well-stirred tank Chapter 4 has the way out, because there one temperature is enough. But such a tank can have more than one steady state, and then its past decides (@sec:hys-three-crossings).

*Another liquid.* The test ran with water and salt. The reaction may run in something thick. And salt water is heavier than water and sinks where nobody stirs. The tracer must move like the thing it stands for.

*Another place.* The curve does not say *where* a corner is. Two vessels with one curve can look different inside (@sec:mdl-tank-and-tube-again).

## A range in place of a number {#sec:mdl-a-range}

What do you do with so many doubts? Do not list them and then print one number after all. *Compute* each doubt. Change one thing, do the sum again, and write down where the result goes.

::: example ex:mdl-a-range-for-one-test (What would react in the vessel of test 2.1?)
*What we know.* 973 mL, 0.60 L/min by the meter, so $\tau = \qty{97.3}{s}$. A first-order reaction with $k\tau = 2$. We used all the readings of the record, so the mean below is 82.6 s and not the 84 s of the short table in @sec:rtd-data-compare.

*As it stands,* with clear water as the zero: 63 percent of the salt is found, $\bar t = \qty{82.6}{s}$, and the sum over the ages gives $X = 0.685$.

*The zero.* With the line of the authors as the zero, 60 percent is found, $\bar t = \qty{77}{s}$ and $X = 0.675$.

*The flow.* If the meter shows too little, the true flow was larger. How much larger? In a steady closed vessel the mean must be the true space time, so $973/82.6 = \qty{11.8}{mL/s}$, or 0.71 L/min. At the flow of 0.60 L/min that the plant asks for, all times are then longer by the factor 1.18, and $X = 0.727$. This repairs the clock. It does not repair the salt: the share that was found rises to 74 percent only.

*The rest of the salt.* A quarter to a third stays missing, and no choice of the zero or of the flow brings it back. If it went the same way as the rest, nothing changes. We do not know that it did.

*What we sign.* "Between 0.67 and 0.73, if the salt that was not found went through the vessel like the rest. The largest doubt is the missing salt. Next time measure the flow with a jug and a clock, and take a tracer that is no heavier than water."

*Look back.* An ideal tank gives 0.667 and an ideal tube 0.865. So the test does tell us something: this vessel is far from a tube, and at best a little better than a tank.
:::

The range is no shame. It tells the client what he can rely on, and it tells him what the next test must bring. A single number tells neither.

Compare the doubts with each other as well. For one curve the row of tanks, the tube that smears and the closed bags differ by one to three points in a hundred. The zero, the flow and the missing salt cost more than that. So do not spend your afternoon on the choice between two models. Spend it on the test.

Four things belong into the sentence that you sign: the number with its range, the reaction and the flow it holds for, the largest doubt, and the next measurement.

::: check chk:what-the-curve-cannot-say
1. A test finds 98 percent of the tracer, and the mean is 0.99 of the space time. Which of the doubts are gone, and which stay?
2. The mean of a record is *longer* than the space time by a third. Can a dead corner be the reason?
3. Somebody divides the curve by its area, so that it is 1, and writes: "All of the tracer was accounted for." What is wrong?
:::
