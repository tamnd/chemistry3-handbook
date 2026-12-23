---
title: What the instrument hides
---

A thermometer goes from a glass of ice water into a glass of warm water. The water around it is warm at once. The number climbs for ten or twenty seconds. For all this time the thermometer tells you about itself and not about the water.

Every sensor is like this, some for a millionth of a second and some for minutes. How do you know if yours is quick enough?

## A sensor that runs behind {#sec:rat-late-sensor}

Many sensors follow a simple rule: the further the reading is from the truth, the faster it moves. An electrode, a thermometer and a gas that must creep through a thin skin all do this, at least roughly.

::: definition def:rat-late-sensor (A sensor with one response time) {lean="none: a model of a sensor, not a theorem"}
A sensor has the reading $S$ and the true value is $c$. The reading moves toward the truth with a speed that is proportional to the distance:
$$ \frac{\mathrm{d}S}{\mathrm{d}t} = \frac{c - S}{\tau}. $$ {#eq:rat-late-sensor}
The time $\tau$ is the [response time]{.idx} of the sensor. After a sudden change the distance falls to 37 percent in one $\tau$ and to 5 percent in three.
:::

Now let the truth be a reaction, $c = c_0e^{-kt}$. What does the sensor show? Put $S = A\,e^{-kt}$ into the equation. You get $-kA = (c_0 - A)/\tau$, so $A = c_0/(1 - k\tau)$. To this you must add the start-up of the sensor itself, a term with $e^{-t/\tau}$. So the reading is a sum of two decays, one from the reaction and one from the sensor.

**A slow reaction.** After a few $\tau$ the second term is gone. The reading is then the true curve, only a little later. How much later? By $-\ln(1 - k\tau)/k$, and this is close to $\tau$ itself. The *shape* is right, and so is the constant that you read from it.

**A fast reaction.** Now the first term dies quickly, and what you see at the end is only the sensor. The curve still looks like a fine decay. It has a constant, and the points lie on it. The constant is $1/\tau$.

::: example ex:rat-late (Five seconds, three reactions)
A sensor has $\tau = 5$ s. What does it show for reactions with $k$ = 0.02, 0.2 and 1 per second?

With 0.02: $k\tau = 0.1$. The curve comes 5.3 s late, and its tail has the constant 0.02. Good.

With 1: $k\tau = 5$. The reaction is over after a few seconds. The tail falls with $1/\tau = 0.2$ per second. If you did not know the sensor, you would report 0.2 with a good fit, and be wrong by a factor of five.

With 0.2 the two are equally fast. The reading goes as $(1 + t/\tau)\,e^{-t/\tau}$. It has a flat start and no clean tail.
:::

::: figure fig:rat-late-sensor {fig=p4-01-late-sensor width=1}
A true decay (thin) and what a sensor with a response time of 5 s shows (thick), for three speeds. On the left the sensor is only late. On the right it shows itself. Computed.
:::

::: figure fig:rat-sensor-lag-slider {fig=p4-01-sensor-lag-slider width=1 interactive=sensor-lag-slider}
Make the reaction faster, step by step. For a while the constant from the tail follows. Then it stops, and only the sensor is left.
:::

## Whose tail is it? {#sec:rat-whose-tail}

There is something nasty here. Let the product be what you see, from 0 up to 1, with a sensor that starts at 0. Then the reading is
$$ S = 1 - \frac{e^{-kt} - k\tau\,e^{-t/\tau}}{1 - k\tau}. $$ {#eq:rat-product-late}
Exchange the two, so that $k$ takes the place of $1/\tau$ and $1/\tau$ the place of $k$. The formula stays the same (@exr:rat-late-exchange). So the curve of a slow reaction with a fast sensor and the curve of a fast reaction with a slow sensor are *one* curve. Nobody can say from the record whose tail it is, however exact the points are.

::: figure fig:rat-tail-belongs-to-whom {fig=p4-01-tail-belongs-to-whom width=1}
What is still missing in the reading, on a logarithmic axis. Two different worlds give the same dots: a reaction with 0.05 per second and a sensor with 0.5, or the other way round. Computed.
:::

Then how do people find out? They do a different experiment. Three good ones are these.

- **Test the sensor by itself.** It gets a sudden step without a reaction, and somebody looks how long it needs. This gives $\tau$.
- **Change the sensor.** The second one is thinner or quicker. A tail of the reaction stays, and a tail of the sensor moves.
- **Change the reaction.** A cooler or thinner mixture makes it slower. A tail that does not care belongs to the instrument.

A rule for the first look: if $\tau$ is less than a tenth of the time of the reaction, you may forget it for the constant. The curve is late by about $\tau$, and nothing else.

## The mixture that is not mixed {#sec:rat-mixing}

A sensor can be perfect, and the record can still lie. A reaction between two solutions needs both in the same place. In still water a molecule walks slowly. To spread over a millimetre it needs about four minutes, and over a centimetre many hours. A drop of ink in a glass of still water shows it: after 20 seconds there are still threads of colour. A spoon does in a second what the walk does in hours.

::: figure fig:rat-mixing-takes-time {fig=p4-01-mixing-takes-time width=1}
A drop of ink in still water, 1, 5 and 20 seconds after it fell. A drawing.
:::

So with a spoon you cannot follow a reaction that is over in a second. What you would measure is your arm. The test is the same as for the sensor, a second run with faster stirring. If the rate changes, it was not the rate of the reaction. Chapter 13 tells what people built when even the best stirring was too slow.

And the tablet? Its cup has all three at once. The powder must dissolve before it can react. The gas must leave the water. And it must flow out of the cup before the scale believes that it is gone. The water works like a slow sensor between the reaction and the scale. So what you will measure at home is a true rate of something: the rate at which the *cup* loses gas. To see the rate of the reaction, you must find an instrument that sits closer to it.

::: check chk:what-the-instrument-hides
1. An electrode reaches 63 percent of a sudden change in 2 s. What is its $\tau$? How late does it show a reaction with $k = 0.01$ per second?
2. You stir twice as fast and the constant grows by a third. What have you learned?
3. A record has a tail with 0.5 per second. The sensor by itself, after a step, has a tail with 0.5 per second. What may you say about the reaction?
4. Why does a sensor that is late not spoil the *constant* of a slow reaction?
:::
