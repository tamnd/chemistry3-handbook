---
title: Answers and Solutions
---

## The checks

::: answer chk:ift-half
1. The path is always twice the way of the mirror: 4, 8 and 12 µm.
2. For a wave of 8 µm these are a half, a whole, and one and a half. So it is dark, bright and dark.
3. With 16 µm they are a quarter, a half and three quarters: half bright, dark, half bright. All three change.
4. A quarter of a wave late is a path of 2 µm. The mirror has gone 1 µm.
:::

::: answer chk:ift-which
1. A belongs to 2, B to 3 and C to 1. B never swells, so it has one line. The swells of A come after 50 µm, so its lines are $\qty{200}{cm^-1}$ apart. Those of C are farther from each other, so its lines are nearer.
2. The distance between two swells is one divided by the distance of the lines.
3. The lines of C are $\qty{40}{cm^-1}$ apart. The sum is full again at $1/40$ cm, or 250 µm.
4. It is again an even wave without a swell, with twice as many turns.
:::

::: answer chk:ift-far
1. 10, 1 and $\qty{0.1}{cm^-1}$.
2. A is enough. The bands are twice as wide as its finest detail.
3. C.
4. The mirror goes 5 cm, and the red laser gives 157,980 marks.
5. C takes longer for one scan. Bands of 20 have faded in the interferogram long before the mirror is at the end of its way, and what is read after that is only noise. And C is larger and costs more. The instrument should fit the question.
:::

::: answer chk:ift-raman
1. *Line 1:* Raman. Water takes nearly all infrared light away, and in Raman light it is weak. *Line 2:* infrared. The gas has a strong band there, and a few hundred in a million molecules are too thin for Raman light. *Line 3:* Raman. Visible light goes through glass, and infrared light of this kind does not.
2. Table salt has ions and no molecule with a bond that vibrates. Neither of the two says anything in the usual range.
3. The glass takes up green light, and it may glow. This covers the faint lines.
:::

::: answer chk:ift-hurried
1. P. It is back at 99 % after ten seconds, so its $T_1$ is about 2 seconds. Q is back at 63 % after ten seconds, so its $T_1$ is 10 seconds.
2. $0.63 : 0.99$, so about 0.64 for Q against P in place of 1.
3. The noise is smaller, that is right. The ratio stays at 0.64. An error that is the same in each scan does not leave with repeats.
4. Five times the longer $T_1$, that is 50 seconds.
:::

## Hints

::: hint exr:ift-derive-the-swell
$\cos a + \cos b = 2\cos\frac{a+b}{2}\cos\frac{a-b}{2}$. For question 4 look at the places where the two waves are in step and where they are against each other.
:::

::: hint exr:ift-why-it-works
Draw one arrow of length 1 for each place, each turned by the angle $2\pi k/N$ against the one before. Put them head to tail. Where do you end after $N$ arrows?
:::

::: hint exr:ift-a-grating-instead
A gain of $G$ in the signal over the noise is a gain of $G^2$ in time.
:::

::: hint exr:ift-weigh-with-errors
Relative errors of factors are added as squares. For question 3 compute for both lines how much is back after 12 seconds.
:::

::: hint exr:ift-best-wait
How many pushes fit into an hour? For the largest value set the derivative to zero. You get $e^x = 1 + 2x$. Try 1, then 1.5, then between them.
:::

::: hint exr:ift-two-whistles
Look at @eq:ift-swell and read "seconds" where it says "centimetres".
:::

::: hint exr:ift-a-planet
A gas that takes up light at one place also shines there, as strongly as its warmth allows. Which one is warmer, the ground or the gas?
:::

## Solutions to the first steps

::: answer exr:ift-half-a-line
2 cm of path, 1 cm of the mirror, 31,596 marks, about 6 seconds.
:::

::: solution exr:ift-half-a-line
1. $1/\qty{0.5}{cm^-1} = \qty{2}{cm}$ (@law:ift-path-and-detail).
2. Half of it, 1 cm, because the light goes there and back.
3. $2 \times 15{,}798 = 31{,}596$.
4. $31{,}596/5000 = 6.3$ seconds.
:::

::: answer exr:ift-two-readings
$\qty{2}{cm^-1}$; 7899 marks; up to $\qty{7899}{cm^-1}$.
:::

::: solution exr:ift-two-readings
1. The path difference is 5 mm, or 0.5 cm. The finest detail is $1/0.5 = \qty{2}{cm^-1}$.
2. $0.5 \times 15{,}798 = 7899$.
3. There are 15,798 readings in each centimetre, and each wave needs two. So 7899 waves in a centimetre are the most.
4. The readings must come twice as close: two for each wave of the laser, for example at each place where its light goes through the middle on its way up and on its way down. Then 15,798 is the limit. (The detector, the lamp and the plate also have to work at 9000, and this is a question for the builder.)
:::

::: answer exr:ift-three-languages
One narrow line; a swell each 200 µm; a flash and nearly nothing else; a row of lines with equal distances of $\qty{4}{cm^-1}$.
:::

::: solution exr:ift-three-languages
| The sum on the detector | The spectrum | In words |
| --- | --- | --- |
| a wave that stays equally high to the end | one narrow line | one colour, as from a laser |
| a wave that swells each 200 µm and dies down to nothing between | two equal lines, $\qty{50}{cm^-1}$ apart | two colours |
| a flash at zero, then nearly nothing | a wide hill | a hot lamp with all colours |
| a flash at zero, and at 2.5 mm a small second flash | many lines, each $\qty{4}{cm^-1}$ from the next | a crowd whose speeds stand in even steps |

The second row: $1/50$ cm is 0.02 cm, or 200 µm. The last row: 2.5 mm is 0.25 cm, and $1/0.25 = 4$. If all distances are equal, then at this path each wave has won exactly one turn on its neighbour, and all are in step again. That is how the lines of a small gas molecule look.
:::

::: answer exr:ift-where-is-the-line
532 nm has not changed. The two others are both about $\qty{992}{cm^-1}$ away. With 785 nm the line stands at 851.3 nm.
:::

::: solution exr:ift-where-is-the-line
1. The tall one at 532 nm.
2. In waves per centimetre: $10^7/532 = 18{,}797$, $10^7/561.6 = 17{,}806$ and $10^7/505.3 = 19{,}790$. The distances are 991 and 993. The two are the same vibration, of about 992, and the last digit is lost because the wavelengths have only one decimal.
3. On the long side the molecule was at rest and has kept a part of the energy. On the short side it was vibrating already and has given it away. At room temperature only one molecule in about 120 vibrates like this (@sec:ift-pays).
4. $10^7/785 = 12{,}739$. Minus 992 leaves 11,747, and that is 851.3 nm.

::: figure fig:ift-answer-shift {fig=a3-07-answer-raman-shift width=1}
For @exr:ift-where-is-the-line. In nanometres the two arrows have different lengths. They stand for the same energy.
:::
:::

## Solutions to two ideas at once

::: answer exr:ift-one-gas-two-instruments
13 lines, 4 apart. The details are 10 and $\qty{0.5}{cm^-1}$. 0.25 cm would do, and there the second flash stands.
:::

::: solution exr:ift-one-gas-two-instruments
1. 13 lines, from 2101 to 2149, each $\qty{4}{cm^-1}$ from the next.
2. $1/0.1 = 10$ and $1/2 = \qty{0.5}{cm^-1}$. With 10 the lines at a distance of 4 run into each other. With 0.5 each stands for itself.
3. $1/4 = \qty{0.25}{cm}$.
4. At 0.25 cm, for there each wave is one whole turn ahead of its neighbour. A had stopped at 0.1 cm. The news that there are lines was still to come.
5. "With a detail of $\qty{10}{cm^-1}$ the gas shows one broad band. Whether there are lines in it, this instrument cannot tell." An instrument should not be asked about things that lie behind the end of its rail.
:::

::: answer exr:ift-comes-and-goes
Water vapour in the air of the box. The empty beam decides.
:::

::: solution exr:ift-comes-and-goes
1. Water vapour, near 1595 and between 3650 and 3760, with many lines to both sides (@sec:ift-air). It is not in the film but in the air between the mirrors and around the sample.
2. The spectrum is one record divided by another. If there was *more* water in the air during the empty record than during the one with the film, the division gives too much light at these places.
3. Measure the empty beam twice, with ten minutes between, and divide one by the other. If the lines show up there, the film has nothing to do with it. Then close the box, wait until the air in it is the same each time, or let dry gas flow.
4. With a detail of 16, say, the narrow lines melt into a low ground, and the film loses little. But they are not gone. They are only blurred, and they still change the area. It is honest if the report says so: "detail $\qty{16}{cm^-1}$, water vapour not removed". It is more useful to remove the water.
:::

::: answer exr:ift-yellow-plastic
2.5 and 3.5 after one second. So 16 seconds with green and 8 with 785 nm.
:::

::: solution exr:ift-yellow-plastic
1. Green: $160/\sqrt{160 + 4000} = 2.48$. Near infrared: $34/\sqrt{34 + 59} = 3.53$.
2. The ratio grows with the root of the time. $(10/2.48)^2 = 16.2$ seconds, and $(10/3.53)^2 = 8.0$ seconds.
3. With five samples a week one saves 40 seconds a week. Nobody buys a laser for that. With a thousand samples a day it is more than two hours each day, and now it is worth a talk. But look at a thing that the count does not tell: the green line sits on a glow that is 25 times as high. If this glow is not smooth or changes with time, it does more harm than its noise.
4. The laboratory leaves the sample in the green light for some minutes before it measures, inside the instrument and with the lid shut. Some glows get weaker in this way. Or it takes another place of the sample, for often the glow comes from dirt and not from the plastic. Both cost nothing but time.
:::

::: answer exr:ift-which-box
The marks of the laser; one bad reading; the wait; the glow.
:::

::: solution exr:ift-which-box
1. The error grows with the wavenumber: 3 at 3000 and 1 at 1000 are both one part in a thousand. So the scale itself is wrong, and the scale comes from the marks of the red laser (@sec:ift-laser-ruler). Test: a gas with a line whose place is known, for example the carbon dioxide of the air.
2. One single reading in the interferogram is wrong, perhaps from a spark in the electricity (@mis:ift-bad-spectrum). An even wave in the spectrum is one point in the sum. Test: look at the interferogram itself, or measure again. The wave will be gone or will have another distance. (If it stays just as it was, ask the sample: light that runs to and fro in a thin film with parallel faces also makes even waves.)
3. The $T_1$ of this line is long, and the pushes came too soon (@sec:ift-wait). The test is already there: with a minute of wait it is right.
4. The glass takes up the light and glows (@sec:ift-glow). Test: the same bottle without the drop. If the slope is there too, it is not from the drop.
:::

## Solutions to an evening's work

::: answer exr:ift-derive-the-swell
$S = 2\cos\big(2\pi\bar\nu\delta\big)\cos\big(\pi\Delta\tilde\nu\,\delta\big)$, with the mean $\bar\nu$ and the distance $\Delta\tilde\nu$. The swelling goes between $1 + h$ and $1 - h$.
:::

::: solution exr:ift-derive-the-swell
1. With $a = 2\pi\tilde\nu_1\delta$ and $b = 2\pi\tilde\nu_2\delta$ the hint gives
$$S = 2\cos\Big(2\pi\,\frac{\tilde\nu_1 + \tilde\nu_2}{2}\,\delta\Big)\cos\Big(2\pi\,\frac{\tilde\nu_2 - \tilde\nu_1}{2}\,\delta\Big).$$
2. The first cosine has the mean of the two wavenumbers. It is the fast wave. The second one is slow, and it is the swelling.
3. The slow cosine needs the path $2/|\tilde\nu_2 - \tilde\nu_1|$ for a whole turn. But the *height* of the fast wave is its size without the sign. At half a turn the slow cosine is $-1$, and the sum is just as strong as at $+1$. So the swelling is back after half of that path, $1/|\tilde\nu_2 - \tilde\nu_1|$.
4. In step the heights add up to $1 + h$. Against each other they leave $1 - h$. Only two equal lines go down to zero.
5. $1 + h = 1.4$ and $1 - h = 0.6$. So the higher line has 1.0 and the lower 0.4, and they are $1/\qty{0.005}{cm} = \qty{200}{cm^-1}$ apart. The swelling does not say where they stand. (For this you count the fast wave.) And from the swelling only you cannot tell whether the weaker line is on the left or on the right.
:::

::: answer exr:ift-why-it-works
The sum of the products is 0 for $k \ne m$ and $N/2$ for $k = m$.
:::

::: solution exr:ift-why-it-works
1. Give each place an arrow of length 1 with the angle $2\pi kj/N$. The cosine is the part of the arrow along the axis. From one arrow to the next the turn is the same, $2\pi k/N$, and after $N$ arrows the whole turn is $2\pi k$, so $k$ times round. Put head to tail, they make a closed figure with equal sides and equal corners. You end where you began. The sum is zero, and so is its part along the axis. (If $k$ is zero or a multiple of $N$, all arrows point the same way and the sum is $N$.)
2. $c_k c_m = \frac12\cos\big(2\pi(k+m)j/N\big) + \frac12\cos\big(2\pi(k-m)j/N\big)$.
3. For $k \ne m$ both $k + m$ and $k - m$ are whole numbers, not zero, and smaller than $N$ in size. By question 1 both sums are zero. For $k = m$ the second cosine is 1 at each place, and the sum is $N/2$. That is why the lab divides by 12 and not by 24.
4. The strips have $N = 24$. With their rounded numbers wave 1 with itself gives 12.56 in place of 12, wave 2 gives 12.48, wave 3 gives 11.88, and any two different ones give exactly 0. The rounding is the same for a number and its partner of the other sign, so it falls out.
5. The arrows go round two and a half times and do not come back to the start. The sum with a neighbour is not zero any more. So such a wave leaves something in *each* answer, much in the nearest two and less farther away. These are the feet. In the instrument a wave does not know how long the rail is, and so it hardly ever makes a whole number of turns.
:::

::: answer exr:ift-a-grating-instead
7200 places. At best five days against one minute, and 15 hours against the simple instrument. With the rain of photons only 15 seconds.
:::

::: solution exr:ift-a-grating-instead
1. $3600/0.5 = 7200$.
2. At best the gain is $\sqrt{7200}$ in the signal over the noise, so 7200 in time: 7200 minutes, or five days. The simple instrument has $7200/8 = 900$ in time: 900 minutes, or 15 hours.
3. The grating needs still longer. Less light with the same noise of the detector counts twice, since the time goes with the square.
4. The slit is now twice as good, so it needs a quarter of the time: 15 seconds. The same two instruments, the same gas, and the answer goes from five days to 15 seconds. It depends on where the noise comes from.
5. The fine scale from the laser, the round hole in place of a slit, and a long path difference for lines that are close together. "All at once" is not on this list any more, since the row of detectors does that too.
:::

::: answer exr:ift-weigh-with-errors
$14.4 \pm 0.2$ mg. The right mass is 15.1 mg.
:::

::: solution exr:ift-weigh-with-errors
1. The three relative errors are 1.0, 1.0 and 0.5 %. $\sqrt{1.0^2 + 1.0^2 + 0.5^2} = 1.5$ %, and that is 0.2 mg. The two areas matter most. The balance hardly counts.
2. The areas are now good to 0.5 % each. $\sqrt{0.5^2 + 0.5^2 + 0.5^2} = 0.87$ %, or 0.12 mg.
3. After 12 seconds the sample is back to $1 - e^{-3} = 95.0$ %. The standard is back to $1 - e^{-8} = 99.97$ %. So the ratio of the areas was too small by the factor 0.9505, and the mass is $14.4/0.9505 = \qty{15.1}{mg}$.
4. No. It is 0.7 mg, more than three times the error of question 1. The repeats would have given 14.4 again and again, with a smaller and smaller error beside it. An error bar tells how much the numbers tremble. It does not tell how right they are.
5. In the tube were only 9.8 mg of the standard, and we wrote 10.0. So all results are too *high* by 2 %.
:::

::: answer exr:ift-best-wait
$x = 1.26$, with 71.5 % back. The short wait is 1.44 times better than five times $T_1$.
:::

::: solution exr:ift-best-wait
1. In the hour there is room for $n = \qty{3600}{s}/t$ pushes. The mean of $n$ scans has a noise that is smaller by $\sqrt n$. So the ratio goes like $(1 - e^{-t/T_1})\sqrt{n}$, and $\sqrt n$ goes like $1/\sqrt t$. With $x = t/T_1$ this is $(1 - e^{-x})/\sqrt x$ times numbers that do not depend on $x$.
2. The derivative is zero when $2x\,e^{-x} = 1 - e^{-x}$, and this is the same as $e^x = 1 + 2x$. At 1: 2.72 against 3. At 1.5: 4.48 against 4. At 1.25: 3.490 against 3.500. At 1.26: 3.525 against 3.520. So $x = 1.256$.
3. $1 - e^{-1.256} = 71.5$ %.
4. At 1.256 the function is 0.638, and at 5 it is $0.993/2.236 = 0.444$. The ratio is 1.44. In time this is a factor of two.
5. When the *area* has to be right. With the short wait each line has its own share missing, and this share depends on its $T_1$. Finding a line and weighing with it are two tasks, and they ask for two waits.
:::

::: answer exr:ift-two-whistles
2.5 swings per second apart. The phone has to listen for at least 0.4 seconds.
:::

::: solution exr:ift-two-whistles
1. Five swells in two seconds are 2.5 in one second. So the notes are 2.5 swings per second apart.
2. The sound over time: the distance is in the *time* from swell to swell, 0.4 s. The spectrum: it is the distance between the two lines, 2.5. The arrows: one of them overtakes the other each 0.4 seconds, and when they point the same way it is loud.
3. No. The swelling only has the distance. One of the two could change his note a little. If the swelling gets faster when he goes higher, his was the higher one.
4. One divided by 2.5, so 0.4 seconds.
5. A sound of 0.1 seconds makes a line that is about 10 swings per second wide. It covers the other one.
6. The *path difference* is the time, the *wavenumber* is the number of swings in a second, and the *mirror* that moves is time that passes. The *red laser*, which says when to read, is the clock of the phone. If it runs a little too fast, all notes are off by the same share, as in question 1 of @exr:ift-which-box.
:::

::: answer exr:ift-a-planet
The finest detail is $\qty{2.5}{cm^-1}$, so the lines run together. A gap says that the gas is colder than the ground, and a hill that it is warmer.
:::

::: solution exr:ift-a-planet
1. No. $1/0.4 = 2.5$, and this is larger than 1.6. One sees one broad band.
2. The gas takes up the light of the ground at this place. It shines there itself, too, but it is cold, and so it gives back less than it has taken.
3. Now the gas gives more than it takes. It is warmer than what lies below. Either the ground there is colder, for example at night or on ice, or a warm layer of air lies above it. One spectrum cannot tell which.
4. It can turn a small mirror and look at the empty sky, where there is nearly no light. And it can carry a black plate with a thermometer in it, whose light one can compute from its warmth. With these two points one has a zero and a scale.
5. The noise is there with or without light, so all places at once bring a gain (@eq:ift-gain). And a round hole lets more of the faint light in than a slit.
6. For example: Is there a second one on board? What happens to the spectrum if the mirror stops half way? How do we find out from here that it does not run evenly? The last question has an answer that you know: the marks of a laser.
:::
