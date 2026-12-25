---
title: A Race
---

## One push, one metre, one clock {#sec:msp-one-push}

There is another way to sort, and it lets no ion wait. A gate opens for a moment. All ions get the same push at the same time, and then they fly through an empty tube where no field pulls at them. The light ones come first. You know this race (@sec:mas-push), and here you look at its clock.

::: figure fig:msp-one-push-one-metre {fig=a3-10-one-push-one-metre width=1}
One race in three moments: at the start, on the way and at the end. The ions got the same energy. The light ones are fast, and the crowd is drawn apart.
:::

::: definition def:msp-time-of-flight (Time of flight) {lean="none: a definition of a word, with nothing to prove"}
The **time of flight** is the time that an ion needs through an empty tube without a field. An analyser that measures it finds $m/z$ from it.
:::

::: law law:msp-flight (The time of a flight) {lean="none: it follows from the derivation below"}
An ion with the mass $m$ and the charge $ze$ gets a push by the voltage $U$. For the length $L$ of an empty tube it needs the time
$$ t = L\,\sqrt{\frac{m}{2zeU}} . $$
:::

::: derivation der:msp-flight (Where the root comes from) {lean="none: a sum with the energy of motion"}
1. The push gives the ion the energy $zeU$, and it does not matter how heavy the ion is.
2. All of it becomes motion: $\tfrac12 m v^2 = zeU$. So $v = \sqrt{2zeU/m}$.
3. In the tube no force acts along the way. The speed stays the same, and $t = L/v$.
4. Put the speed in, and the law stands there.
:::

What is not in the law? The time between the start and the end of the push. It is short when the push is short, and an instrument puts it into its scale. Gravity is not in the law either. Does an ion fall down on its way? @exr:msp-how-far-does-it-fall lets you compute it.

## Seven microseconds {#sec:msp-seven-microseconds}

::: example ex:msp-flight-of-caffeine (The flight of caffeine)
The push is 20,000 V, and the tube is 1.000 m long. When does $m/z = 195.0877$ arrive, and when does the ion with one ¹³C arrive, at 196.0910?

*The first one.* The mass is $\qty{3.2395e-25}{kg}$. The energy is $\qty{1.6022e-19}{C} \times \qty{20000}{V} = \qty{3.2044e-15}{J}$. So
$$ v = \sqrt{\frac{2 \times \qty{3.2044e-15}{}}{\qty{3.2395e-25}{}}} = \qty{1.4065e5}{m/s} . $$
This is 141 km in one second. One metre takes 7.110 µs.

*The second one.* The time goes with the root of the mass: $7.110 \times \sqrt{196.0910/195.0877} = 7.128$ µs.

*The difference* is 18 ns, 18 billionths of a second.
:::

This is the answer to the question at the start of the chapter. In 18 ns light flies 5.5 m. Nobody stops such a time by hand, but electronics can count single nanoseconds, and today even parts of them [@wikipediatofms2026].

::: figure fig:msp-time-and-mass {fig=a3-10-time-and-mass width=1 interactive=race-of-ions}
The time against $m/z$, for one metre and 20,000 V, computed. The curve is a root. The step from one unit to the next gets shorter when the ions get heavier. On the screen you let three ions fly.
:::

One race takes a few microseconds, and it finds *all* ions. Nobody has to be thrown away because the voltages are set for another one. After the slowest ion has arrived, the gate opens again, some thousand times in one second. All these races are added up. In @sec:msp-scan the rods had to choose between "everything" and "well". The race does not have to choose.

::: figure fig:msp-race-of-ions {fig=a3-10-race-of-ions width=1}
Three ions on the track at five moments, to scale: 69.04, 138.07 and 195.09. These are three ions of the spectrum of caffeine. At 4.2 µs the first one is at the end of the metre.
:::

## A scale from two known ions {#sec:msp-scale}

Nobody knows the length of the way and the voltage to six digits. Nobody has to. For ions with one charge the law says that the *root* of the mass goes with the time. So a line is enough, and two known ions fix it:

$$ \sqrt{m/z} = k\,(t - t_0) . $$ {#eq:msp-clock}

The $t_0$ stands for the small delays in the cables and in the push.

::: example ex:msp-two-known-ions (A clock with two marks)
A model instrument finds a known ion of 138.0662 at 6.031 µs and a known ion of 195.0877 at 7.160 µs. An unknown one comes at 5.390 µs. What is its $m/z$?

The roots are 11.7502 and 13.9674. So $k = (13.9674 - 11.7502)/(7.160 - 6.031) = \qty{1.9639}{1/µs}$. The first mark gives $t_0 = 6.031 - 11.7502/1.9639 = 0.048$ µs.

For the unknown one $\sqrt{m/z} = 1.9639 \times (5.390 - 0.048) = 10.491$, and so $m/z = 110.07$.

*How good is it?* The time has an error of 0.001 µs. This makes 0.04 in $m/z$. It fits 110.0712, an ion that caffeine really gives. To say more you need a better clock.
:::

::: figure fig:msp-clock-from-two-masses {fig=a3-10-clock-from-two-masses width=1}
The root of $m/z$ against the time, a model. Two known ions make the line, and a third one is read from it.
:::

::: check chk:msp-flight
Use @fig:msp-check-read-a-flight. The tube and the voltage are those of @ex:msp-flight-of-caffeine.

1. Which hill is caffeine with its proton, and which one is its neighbour with one ¹³C?
2. One hill lies at 5.04 µs. Somebody says that it is caffeine with two protons. Is this possible?
3. The tube is made twice as long. What happens to the time between 195 and 196?
:::

::: figure fig:msp-check-read-a-flight {fig=a3-10-check-read-a-flight width=1}
For @chk:msp-flight. A model record of one race: signal against time.
:::

## A mirror for ions {#sec:msp-mirror}

We said that all ions get the same energy. This is nearly true. One ion stands a little nearer to the plate with the voltage when the push comes, and another one had already a little speed. What does a small difference in energy do?

The time goes with one over the root of the energy. So 1 percent more energy makes the time 0.5 percent shorter: 35 ns of 7.110 µs. This is twice the difference between 195 and 196! With such a spread the two hills would be one.

The help is a mirror. At the end of the tube stands a field that pushes the ions back. A fast ion goes deeper into it and stays there longer. A slow one turns earlier. So the fast one loses in the mirror what it has won on the way.

::: figure fig:msp-mirror-for-ions {fig=a3-10-mirror-for-ions width=1}
A mirror for ions. Two ions of the same kind start together, one of them with a little more energy. The faster one goes deeper into the field, and both come to the detector at the same time.
:::

How deep must the mirror be? Let both ways together have the length $L$, and let the ion go to the depth $d$ in a field that is the same everywhere. In the mirror it slows down from $v$ to zero and comes back, so its mean speed is $v/2$. It needs $2d/(v/2) = 4d/v$ there. The whole time is

$$ t = \frac{L}{v} + \frac{4d}{v} . $$ {#eq:msp-mirror}

With more energy $v$ grows, and the first part gets shorter. The depth $d$ goes with the energy, that is with $v^2$, so the second part gets longer. The two changes cancel when $4d = L$. For $L = \qty{1}{m}$ this is a depth of 25 cm. An ion with 1 percent more energy then comes 0.2 ns late, and no longer 35 ns too early. The way is also longer, and so the hills stand further apart. The idea is from S. G. Alikhanov, and in 1973 B. A. Mamyrin built such a mirror in his laboratory [@wikipediareflectron2026].
