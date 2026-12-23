---
title: A length is a time
---

You pour one glass into another, stir, and start the watch. That took you three seconds, if you are quick. What happened in them?

## What mixing forbids {#sec:jum-what-mixing-forbids}

Take three reactions of the first order, with 0.05, 0.5 and 5 per second. In your three seconds the first one has lost 14 percent of its start. The second has lost 78 percent. The third has lost 99.99997 percent, and there is nothing left to look at (@fig:jum-hand-and-stopwatch). *You did not measure badly. You came late.*

::: figure fig:jum-hand-and-stopwatch {fig=p4-13-hand-and-stopwatch width=1}
Three reactions and three seconds of pouring. The grey part is over before the first look. Of the third reaction nothing remains to be seen. Computed.
:::

So each way of mixing draws a border: a reaction with a half-life much shorter than the mixing is not for you. A stirred beaker needs a second or more. Two thin jets that crash into each other need about a thousandth of a second. It is hard to get far below this, because the last bit of all mixing is done by molecules that wander from one thread of liquid to the next.

Can you not make the reaction slower? For two partners you can. Take less of both, and they meet less often.

::: example ex:jum-mixing-forbids (What a millisecond forbids)
Two partners meet with 1.0 mmol/L each, and mixing takes 1.0 ms. Which rate constants of the second order can you still measure?

*The limit.* The first half-life is $1/(k[\mathrm{A}]_0)$ (@der:fas-second-order in P2). It should be at least as long as the mixing. So
$$ k \le \frac{1}{[\mathrm{A}]_0\,t_\mathrm{mix}} = \frac{1}{1.0 \times 10^{-3} \times 1.0 \times 10^{-3}} = \qty{1.0e6}{L/(mol.s)}. $$

*Thinner.* With 10 µmol/L of each the limit is $1.0 \times 10^{8}$. That is a hundred times better.

*And the fastest ones?* Two neutral partners that react at each meeting in water have about $7.4 \times 10^{9}$ L/(mol s). (Chapter 12 has the reason.) To slow them down to a millisecond you need $1/(7.4 \times 10^{9} \times 1.0 \times 10^{-3})$ = 0.14 µmol/L. Then there is so little in the tube that few instruments see it.
:::

*The thinner the mixture, the weaker the signal.* Between these two walls a mixing method has its room. @fig:jum-walk-along-the-ruler shows this room and the others.

::: figure fig:jum-walk-along-the-ruler {fig=p4-13-walk-along-the-ruler width=1 interactive=walk-along-the-ruler}
Which method reaches which time. The bars are rounded, and good instruments of today go further than the bars. In the reader you move along the ruler, and a reaction with its half-life comes up at each place.
:::

## The stream is the clock {#sec:jum-stream-is-the-clock}

In 1923 Hamilton Hartridge and Francis Roughton had a fine idea. Press the two liquids through two fine holes into one tube, so hard that they are mixed at once. The mixture runs down the tube, and *it reacts while it runs*. One centimetre behind the mixer it is a little older than at the mixer. Two centimetres behind it is twice as old. Each place in the tube has its own age, and it keeps it as long as the stream runs [@eigen1967].

::: figure fig:jum-jet-meets-jet {fig=p4-13-jet-meets-jet width=1}
Two streams meet in a mixing piece and run on in one tube, 10 m in each second. The marks on the tube are lengths, and the numbers under them are ages. The colour fades along the tube and stands still in time. A drawing.
:::

Look what this does. Each piece of liquid is quick. But the *place* stands still, and you can look at it for as long as you like. A slow eye and a slow instrument are good enough. The quick thing is the pump.

::: example ex:jum-flow (From a centimetre to a millisecond)
A stream runs with 10 m/s. How old is the mixture 1.0 cm behind the mixer?
$$ t = \frac{d}{v} = \frac{\qty{0.010}{m}}{\qty{10}{m/s}} = \qty{1.0e-3}{s}. $$
At 1 cm, 2 cm and 5 cm you see the reaction after 1, 2 and 5 ms. If you find 80, 64 and 33 percent of the start there, then $\ln 0.80 = -0.223$ for each millisecond, and $k$ = 223 per second. The half-life is 3.1 ms. Nobody can press a stopwatch as short as this.
:::

The price is liquid. A tube as wide as a drinking straw takes a hundred millilitres in each second and more at this speed. For a protein that somebody cleaned for a month this is no method.

## Stop it {#sec:jum-stop-it}

::: definition def:jum-stopped-flow (Stopped flow) {lean="none: a definition of a method"}
In a **stopped flow** two liquids are pressed together through a mixer into a small cell, and then the stream is stopped suddenly. The mixture in the cell is as old as its way from the mixer to the cell took. From this moment on a light and a sensor follow it in time.
:::

Now the liquid is needed only once, and less than a millilitre is enough. In @fig:jum-stopped-flow-parts you see the parts: two syringes, one mixer, one cell with a light, and a third syringe at the end. The stream fills the third syringe until its piston hits a wall. This is the stop, and it starts the record.

::: figure fig:jum-stopped-flow-parts {fig=p4-13-stopped-flow-parts width=1}
The parts of a stopped flow. The two syringes at the left are pressed together. The piston at the right hits the stop, the stream stands still, and the sensor writes. A drawing.
:::

Here the sensor must be quick again. It is a light and a detector, and these are quick. The stream does the mixing, and the detector does the timing. Who made this method? The sources that we read differ. The lecture of Eigen names Britton Chance, who refined the work with the streams [@eigen1967]. A review of 2020 says that Chance made the volumes small, and that Quentin Gibson built the first true stopped flow in 1950 [@delgadillo2020]. Methods often have more than one birthday.

## What the dead time hides {#sec:jum-dead-time}

::: definition def:jum-dead-time (Dead time) {lean="none: a definition, with nothing to prove"}
The [dead time]{.idx} $t_\mathrm{d}$ of a method is the age of the mixture at the first moment at which you can see it.
:::

A good stopped flow has a dead time of about a millisecond. For a reaction of the first order the part that is left at the first look is
$$ \frac{[\mathrm{A}]_\mathrm{first}}{[\mathrm{A}]_0} = e^{-kt_\mathrm{d}}. $$ {#eq:jum-left-after-dead}

::: figure fig:jum-dead-time {fig=p4-13-dead-time width=1}
Three reactions in an instrument with a dead time of 1 ms. Left: what you would see without a dead time, with the hidden part in grey. Right: the same three as logarithms. The slope of the part that you see is still the right one. Computed.
:::

With $t_\mathrm{d}$ = 1 ms and $k$ = 100, 693 and 3,000 per second, 90, 50 and 5 percent are left. So the third reaction shows you a last tail of 5 percent.

Look at the right side of @fig:jum-dead-time before you read on. *Is the constant from this tail wrong?*

It is not. The logarithm of an exponential is a straight line, and any piece of a straight line has the same slope. So the dead time hides the *size* of what happened and not the *constant*, as long as one reaction runs and its tail is higher than the noise. This is a good rule and a dangerous one. If there was a second, faster reaction, all of it can sit in the dead time, and no fit will tell you. A line that does not go back to the known start is the only sign of it (@exr:jum-five-marks).

::: figure fig:jum-stop-the-flow {fig=p4-13-stop-the-flow width=1 interactive=stop-the-flow}
The part that is left at the first look, for three dead times. In the reader you choose the constant and the dead time, and see the record with noise and the constant that a fit takes from it.
:::

::: check chk:a-length-is-a-time
1. How old is the mixture at the mark of 4 cm in @fig:jum-check-length-is-time?
2. You press twice as hard, and the stream runs twice as fast. What happens to the age at the mark, to the colour at the mark, and to the rate constant?
3. An instrument has a dead time of 2 ms. Which part of a reaction with 500 per second is over at the first look?
4. Somebody says "with half the concentration of both partners I can measure any fast reaction". What stops this person?
:::

::: figure fig:jum-check-length-is-time {fig=p4-13-check-length-is-time width=0.8}
For check question 1. The stream runs with 5.0 m/s.
:::

A thousandth of a second is a wall. In his lecture of 1967 Manfred Eigen counted the powers of ten between this wall and the quickest reactions in water, and he came to seven or eight. It is "the same span as between a millisecond and a day" [@eigen1967]. The jets of his time did not cross it. Somebody had to ask another question.
