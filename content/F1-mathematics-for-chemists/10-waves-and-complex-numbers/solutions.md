---
title: Solutions
---

## Check yourself

::: answer chk:a-tone
1. The crests are 2.5 ms apart, so the frequency is $1/\qty{0.0025}{s} = \qty{400}{Hz}$. There is also a crest at $1.5 - 2.5 = \qty{-1.0}{ms}$. Since then the tone has made $400 \times 0.0010 = 0.40$ swings, so the phase is $2\pi \times 0.40 = 2.51$, or 144°.
2. It has 7 mV only if the two are in step. Against each other they give 1 mV. For any other phase between them the amplitude lies between 1 mV and 7 mV.
3. The beat is $3/\qty{2}{s} = \qty{1.5}{Hz}$, so the two frequencies differ by 1.5 Hz. The beat does not say which string is the higher one, and it does not say how high they are.
4. In 0.10 s each line gains one full swing on its neighbour. In a second these are 10 swings, so the lines are 10 Hz apart.
:::

::: answer chk:a-number-that-turns
1. $\mathrm{i}\,(1 - 2\,\mathrm{i}) = \mathrm{i} + 2 = 2 + \mathrm{i}$. The first arrow points down to the right, the second one is a quarter turn further, against the clock. Once more gives $-1 + 2\,\mathrm{i}$. This is the first arrow after half a turn, or $-1$ times it.
2. The lengths multiply, and the angles add. The product has the length 6 and the angle $\pi/4 + \pi/2 = 3\pi/4$, or 135°.
3. It is $s_0$ again. Three arrows of this length with 120° between neighbours form a closed triangle, so their sum is zero. Two of them therefore make the third one turned round, and it has the same length. The sum is ahead of the first wave by 60°.
4. $+300$ Hz and $-300$ Hz. The second shadow is missing, and only it could tell them apart.
:::

::: answer chk:a-sum-of-tones
1. The tone at 250 Hz makes five swings in one period of the square, so its amplitude is $4/(5\pi) = 0.255$ times 1 mV, or 0.255 mV. At 100 Hz the tone would make two swings in one period. The even places are empty, so there is no such tone.
2. No. Both arrows still turn for this runner, with $-1.5$ Hz and $+0.5$ Hz. In 1 s they do not come to a whole number of turns, so their means are not zero. With a record of 2 s they make 3 turns and 1 turn, and the mean is zero.
3. The two arrows lie at $\theta$ above and at $\theta$ below the level axis. Their upright shadows cancel, and their level shadows add to $2\cos\theta$. So the signal is $2\,\mathrm{e}^{\mathrm{i}2\pi\cdot 100\,t} + 2\,\mathrm{e}^{-\mathrm{i}2\pi\cdot 100\,t}$, and the sieve finds the amplitude 2 at $+100$ Hz and the amplitude 2 at $-100$ Hz. With one shadow it cannot decide which way the arrow turned.
4. Each mean is doubled, so all the amplitudes are doubled. The phases stay as they are.
:::

::: answer chk:from-hum-to-spectrum
1. $\tau = 1/(\pi \times \qty{1.6}{Hz}) = \qty{0.20}{s}$.
2. The time constant is half as long. The height $s_0\tau$ is half as high, the width $1/(\pi\tau)$ is doubled, and the area $s_0/2$ stays the same.
3. No new measurement is needed. The phase is wrong by 180°. She multiplies the whole spectrum by $\mathrm{e}^{-\mathrm{i}\pi} = -1$, and the lines point up.
4. For one hydrogen atom the first compound has the area $6.0/3 = 2.0$, and the second has 1.0. The tube holds two molecules of the first for each molecule of the second.
5. In ppm nothing changes: $3.645 - 1.175 = 2.470$. One ppm is now 800 Hz, so the groups are $2.470 \times 800 = 1976$ Hz apart, twice as far as at 400 MHz.
:::

::: answer chk:points-in-time
1. One round is 1,000 Hz, and the window goes from $-500$ to $+500$ Hz. The tone of 300 Hz appears at its place, the tone of 700 Hz at $700 - 1000 = \qty{-300}{Hz}$, and the tone of 1,200 Hz at 200 Hz.
2. The first shadow does not show the sign, so the line stands for $+300$ or $-300$ Hz. The places are 300 Hz and $-300 + 1000 = \qty{700}{Hz}$. Above 1,000 Hz there are 1,300 Hz, 1,700 Hz and so on.
3. About $1/\qty{0.5}{Hz} = \qty{2}{s}$. But with $\tau = \qty{0.3}{s}$ each line is $1/(\pi \times \qty{0.3}{s}) = \qty{1.1}{Hz}$ wide, and the two melt into one. After 2 s the hum is long dead, so a longer record does not help.
4. Twice as many readings in the same time make the window twice as wide. The lines stay as sharp as they were. Twice the time with the same $\Delta t$ leaves the window as it is and puts the frequencies half as far apart. The lines get sharper as long as the hum still sounds.
:::

## Problems

::: answer exr:wav-read-tone
1.5 mV, 0.40 ms, 2,500 Hz. The phase is −45°, or −0.785.
:::

::: solution exr:wav-read-tone
The crests stand at 0.05, 0.45 and 0.85 ms, so the period is 0.40 ms and the frequency $1/\qty{0.00040}{s} = \qty{2500}{Hz}$. The first crest comes 0.05 ms *after* the start. That is an eighth of a period, so the tone is late by 45°, and $\varphi = -45^\circ = -\pi/4$. The test: $1.5 \times \cos(-45^\circ) = \qty{1.06}{mV}$. The curve starts at about 1.05 mV.
:::

::: answer exr:wav-i-three-times
$-1 + 2\,\mathrm{i}$, then $-2 - \mathrm{i}$, then $1 - 2\,\mathrm{i}$. All three together are one multiplication by $-\mathrm{i}$.
:::

::: solution exr:wav-i-three-times
Each step is a quarter turn against the clock, and the length $\sqrt5$ stays. After two steps the arrow points backwards, $-(2 + \mathrm{i})$. Three quarter turns against the clock end at the same place as one quarter turn with it, and that is $-\mathrm{i}$. In numbers: $\mathrm{i}\cdot\mathrm{i}\cdot\mathrm{i} = -1\cdot\mathrm{i} = -\mathrm{i}$. And since $\mathrm{i}\cdot(-\mathrm{i}) = 1$, the number $-\mathrm{i}$ is the one that undoes a multiplication by $\mathrm{i}$. That is what $1/\mathrm{i}$ means.
:::

::: answer exr:wav-four-arrows
1.41 mV at −45°. The fifth wave needs 1.41 mV at 135°.
:::

::: solution exr:wav-four-arrows
A is $2$, B is $2\,\mathrm{i}$, C is $-1$ and D is $-3\,\mathrm{i}$. Add the real parts, $2 - 1 = 1$, and the imaginary parts, $2 - 3 = -1$. The sum $1 - \mathrm{i}$ has the length $\sqrt2 = 1.41$ and points down to the right, at −45°. For silence the fifth arrow must lead back to zero. It is $-1 + \mathrm{i}$, as long as the sum and turned by half a turn: 135°.
:::

::: answer exr:wav-match
A is 2, B is 3 and C is 1. The coil is silent after 1/8 s.
:::

::: solution exr:wav-match
A makes ten swings in a second, and its height falls evenly. So it is one tone of 10 Hz that lasts long, with a narrow line. B is faster and dies after a few swings. What is short is broad, so it is spectrum 3. C swells every 0.25 s, so it holds two tones that are 4 Hz apart. In spectrum 1 the lines stand at 10 and 14 Hz.

At the start both arrows of C point to the right. In 1/8 s the slower one makes 1.25 turns and points up, and the faster one makes 1.75 turns and points down. The sum is zero. Half of the nuclei cancel the other half. After 1/4 s they have made 2.5 and 3.5 turns. Both point to the left, and the hum is loud again, with its first shadow at a low point. The spectrum stays the same during all this. It belongs to the whole record and not to a moment.
:::

::: answer exr:wav-ppm-hz
0.0177 ppm and 0.0089 ppm. The group is 21.3 Hz wide in both cases, which is 0.053 ppm and 0.027 ppm.
:::

::: solution exr:wav-ppm-hz
One ppm is 400.13 Hz in the first instrument and 800 Hz in the second. So 7.1 Hz are $7.1/400.13 = 0.0177$ ppm and $7.1/800 = 0.0089$ ppm. Four lines have three steps, and $3 \times 7.1 = \qty{21.3}{Hz}$. The place of a group grows with the strength of the magnet, so ppm is the unit that stays the same. The step comes from the small magnets of the neighbours. Their strength does not depend on the large magnet, so here the hertz stays the same. In the stronger magnet the groups are narrower against the distances between them, and fewer of them overlap.
:::

::: answer exr:wav-co2-bend
20.0 THz and 50.0 fs. A swing of 10 fs belongs to 3336 cm⁻¹.
:::

::: solution exr:wav-co2-bend
As in @ex:wav-co2, $\nu = \const[4]{c} \times \qty{6.67e4}{1/m} = \qty{2.00e13}{Hz}$, and $1/\nu = \qty{5.00e-14}{s}$. The bend is about three and a half times slower than the stretch at 2349 cm⁻¹. For a swing of \qty{1.0e-14}{s} the frequency is \qty{1.0e14}{Hz}. Divide by $\const[4]{c}$, and you have \qty{3.336e5}{1/m}, or 3336 waves in a centimetre.
:::

::: answer exr:wav-end-of-hum
0.7 percent of the start is left. Behind 2.5 s there is nearly only noise. At 0.5 s the hum still has 37 percent, and the cut makes the lines wide.
:::

::: solution exr:wav-end-of-hum
After 2.5 s five time constants have passed, and $\mathrm{e}^{-5} = 0.0067$. The readings from 2.5 to 3.4 s are more than a quarter of the record. They bring a quarter of the noise readings and nearly nothing of the hum. Without them the lines keep their shape and stand on a calmer ground. After 0.5 s only one time constant has passed. Whoever stops there throws away more than a third of the hum. The line gets lower and broader, and it gets ripples from the edge (@fig:wav-cut-off).
:::

::: answer exr:wav-forks
The amplitudes are 3 and 2, in the units of the figure. The forks differ by 2.5 Hz. The second one had 442.5 Hz and has 442.0 Hz now.
:::

::: solution exr:wav-forks
In step the amplitudes add to 5, and against each other they leave 1. So they are $(5 + 1)/2 = 3$ and $(5 - 1)/2 = 2$. From one loud moment to the next it takes 0.4 s, so the beat has 2.5 Hz. The second fork has 442.5 Hz or 437.5 Hz, and the figure cannot tell which. The clay can. It makes the fork slower, and the beat gets slower too, 2.0 Hz. So the second fork has come closer to 440 Hz, and it must have been above. From below it would have moved away, and the beat would have become faster.
:::

::: answer exr:wav-width-back
1. 0.64 s and 0.0012 ppm. 2. After 1.9 s. 3. 16 Hz. The splitting is gone.
:::

::: solution exr:wav-width-back
1. By @eq:wav-width, $\tau = 1/(\pi \times \qty{0.50}{Hz}) = \qty{0.64}{s}$. The width is $0.50/400.13 = 0.0012$ ppm.
2. $\mathrm{e}^{-t/\tau} = 0.05$ gives $t = 3.0\,\tau = \qty{1.9}{s}$.
3. $1/(\pi \times \qty{0.020}{s}) = \qty{15.9}{Hz}$. Each line is more than twice as wide as the step of 7.1 Hz, and the group is one hump. The splitting is still in the molecules. The hum is over before two neighbours have been in step again, and that would take 0.141 s.
:::

::: answer exr:wav-outside
1. At −1808 Hz. The chemist reads 0.18 ppm, and right is 12.20 ppm. 2. It turned 225° against the clock, and it looks like 135° with the clock. 3. At most 166 µs.
:::

::: solution exr:wav-outside
1. One round of the ring is 4808 Hz. The tone lies outside the window, which ends at 2404 Hz, and it appears one round lower, at $3000 - 4808 = \qty{-1808}{Hz}$. In ppm this is $4.700 - 1808/400.13 = 0.18$. The true place is $4.700 + 3000/400.13 = 12.20$.
2. In 208.0 µs the arrow makes $3000 \times 0.0002080 = 0.624$ of a turn, or 225°. The first three readings lie at 0°, 225° and 450°, which is 90°. The nucleus has gone more than half way round between two readings. The table shows only the ends. The shorter way to the same ends is 135° with the clock each time, and the calculation takes this one: $0.624 - 1 = -0.376$ of a turn in 208.0 µs is −1808 Hz.
3. The window must reach 3000 Hz, so $1/(2\,\Delta t) \geq \qty{3000}{Hz}$ and $\Delta t \leq \qty{166.7}{µs}$. A longest time is rounded down: at most 166 µs. Another way is to choose a fixed frequency closer to the line.
:::

::: answer exr:wav-upside-down
The beginner reads a wrong phase as a fact about the substance. A needs the factor $-1$, B needs $-\mathrm{i}$ and C needs $\mathrm{i}$.
:::

::: solution exr:wav-upside-down
All three are the same line, multiplied by $\mathrm{e}^{\mathrm{i}\varphi}$. In A the phase is 180°, so half a turn repairs it. B and C look like the imaginary part in @fig:wav-real-and-imaginary, so their phase is a quarter turn, to one side or the other. By @eq:wav-two-parts the line with the factor $\mathrm{i}$ is
$$ \mathrm{i}\,\frac{s_0\tau\,(1 - \mathrm{i}x)}{1 + x^2} = s_0\tau\,\frac{x + \mathrm{i}}{1 + x^2}. $$
Its real part is negative on the left and positive on the right, as in B. So B has the phase $+90^\circ$, and the factor $-\mathrm{i}$ turns it back. C has the phase $-90^\circ$ and needs $\mathrm{i}$. None of the three has moved. In B and C the place of the line is where the curve goes through zero, and not where it is highest.
:::

::: answer exr:wav-triangle
1. The slope is $+4$ and then $-4$, so it is four times the square wave. 2. $-\frac{8}{\pi^2}\bigl(\cos 2\pi t + \frac{1}{9}\cos 6\pi t + \frac{1}{25}\cos 10\pi t + \dots\bigr)$, with $t$ in seconds. 3. 0.933. 4. The triangle has no jump.
:::

::: solution exr:wav-triangle
1. The triangle climbs by 2 in half a second. Its slope is $+4$ in the first half and $-4$ in the second, in units of 1/s. That is the square wave times 4.
2. The tone $n$ of the square is $\frac{4}{n\pi}\sin(2\pi n t)$ with an odd $n$. The slope of the triangle has $\frac{16}{n\pi}\sin(2\pi n t)$. Now go back from the slope. The slope of $\cos(2\pi n t)$ is $-2\pi n\sin(2\pi n t)$, so the tone in the triangle is $\frac{16}{n\pi} \cdot \frac{-1}{2\pi n}\cos(2\pi n t) = -\frac{8}{\pi^2 n^2}\cos(2\pi n t)$. There is no constant, because the mean of the triangle is zero. The first three amplitudes are 0.811, 0.090 and 0.032.
3. The top is at $t = \qty{0.5}{s}$. All the cosines are $-1$ there, and the sum is $0.811 + 0.090 + 0.032 = 0.933$. The true height is 1.
4. The amplitudes of the square fall as $1/n$, those of the triangle as $1/n^2$. A jump needs fast tones, since a slow one cannot climb that fast. The triangle only has a bend, and a bend needs much less of them.
:::

::: answer exr:wav-tenth
10 s of record, and a $\tau$ of at least 3.2 s. The distance is 0.00025 ppm. The field must stay the same to less than this, to better than 2.5 parts in ten thousand million.
:::

::: solution exr:wav-tenth
The two tones must come back into step once, and this takes $1/\qty{0.10}{Hz} = \qty{10}{s}$. A line of 0.10 Hz needs $\tau = 1/(\pi \times \qty{0.10}{Hz}) = \qty{3.2}{s}$. This is a mild demand, for with lines as wide as their distance you see only a shallow valley between them. In ppm the distance is $0.10/400.13 = 0.00025$. The frequency of a nucleus follows the field. If the field changes by 2.5 parts in ten thousand million, both lines move by their whole distance during the record, and they smear into one.
:::

::: answer exr:wav-cos-square
The warmth swells 100 times in a second. Its mean is half of its highest value.
:::

::: solution exr:wav-cos-square
The arrows $\mathrm{e}^{\mathrm{i}\theta}$ and $\mathrm{e}^{-\mathrm{i}\theta}$ have the same first shadow, and their second shadows cancel. So $\cos\theta = \frac{1}{2}(\mathrm{e}^{\mathrm{i}\theta} + \mathrm{e}^{-\mathrm{i}\theta})$. The square is
$$ \tfrac{1}{4}\left(\mathrm{e}^{2\mathrm{i}\theta} + 2 + \mathrm{e}^{-2\mathrm{i}\theta}\right) = \tfrac{1}{2} + \tfrac{1}{2}\cos 2\theta. $$
The 2 in the middle comes from the two products in which one arrow turns the other back to 1. For the current $\theta = 2\pi \times \qty{50}{Hz} \times t$, so the square swings with 100 Hz around the value one half. Whichever way the current flows, the wire gets warm. The mean of the cosine with $2\theta$ is zero, and one half is left.
:::

::: answer exr:wav-pascal
2. Lines at $-10.65$, $-3.55$, $+3.55$ and $+10.65$ Hz from the middle, with the areas 1 : 3 : 3 : 1. 3. After 0.070 s. 4. Seven lines, 1 : 6 : 15 : 20 : 15 : 6 : 1. 5. Four lines at the same four places, but with equal areas.
:::

::: hint exr:wav-pascal
Half of the nuclei have the tone $\nu_0 + J/2$ and half have $\nu_0 - J/2$. Take the factor $\mathrm{e}^{\mathrm{i}2\pi\nu_0 t}$ out of the sum. For question 2 write $a$ for $\mathrm{e}^{\mathrm{i}\pi J t}$ and $b$ for $\mathrm{e}^{-\mathrm{i}\pi J t}$, and remember that $ab = 1$.
:::

:::: solution exr:wav-pascal
1. The mean of the two tones is $\mathrm{e}^{\mathrm{i}2\pi\nu_0 t} \cdot \frac{1}{2}(\mathrm{e}^{\mathrm{i}\pi J t} + \mathrm{e}^{-\mathrm{i}\pi J t}) = \mathrm{e}^{\mathrm{i}2\pi\nu_0 t}\cos(\pi J t)$.
2. Each neighbour gives the same factor once more. With the letters of the hint, $\frac{1}{8}(a + b)^3 = \frac{1}{8}(a^3 + 3a^2b + 3ab^2 + b^3)$. The arrow $a^3$ turns with $3J/2$, $a^2b = a$ turns with $J/2$, and the other two turn the other way. So there are four tones, one step $J$ apart, with the weights 1, 3, 3, 1 over 8. @fig:wav-ans-pascal does the same with a pencil: each neighbour splits each line into two halves, and where two halves meet they add.
3. The cosine is zero when $\pi J t = \pi/2$, at $t = 1/(2J) = \qty{0.070}{s}$. There is the first thin place in the beads. The next loud moment is at $1/J$.
4. $(a + b)^6$ has the weights 1, 6, 15, 20, 15, 6, 1, together 64. The outer lines have only 1/64 of the area each, and in a noisy spectrum you can miss them.
5. The large step puts lines at $-7.1$ and $+7.1$ Hz. The small one splits each of them by $\pm 3.55$ Hz. The lines are at $-10.65$, $-3.55$, $3.55$ and $10.65$ Hz, and each has a quarter of the area. The places are those of question 2. Only the areas tell the two apart.

::: figure fig:wav-ans-pascal {fig=f1-10-ans-pascal width=0.85}
Lines that split once for each neighbour. The numbers are the areas, counted in the smallest one of the row.
:::
::::

::: answer exr:wav-cut
1. $s_0(1 - \mathrm{e}^{-qt_\mathrm{r}})/q$ with $q = 1/\tau + \mathrm{i}2\pi(\nu - \nu_0)$. 2. By the factor $1 - \mathrm{e}^{-t_\mathrm{r}/\tau}$, which is 0.63 for $t_\mathrm{r} = \tau$. 3. The hump of a steady tone, with its first zero at $1/t_\mathrm{r}$. 4. The edge has 14 percent of $s_0$ in place of 37. The line would be 1.3 Hz wide in place of 0.64.
:::

::: hint exr:wav-cut
The formula whose slope is $\mathrm{e}^{-qt}$ is $-\mathrm{e}^{-qt}/q$. Take it at both ends. For question 4 two exponentials make one, and the rates add: $1/\tau + 1/\tau_2$.
:::

::: solution exr:wav-cut
1. The integral from 0 to $t_\mathrm{r}$ of $s_0\,\mathrm{e}^{-qt}$ is $s_0(1 - \mathrm{e}^{-qt_\mathrm{r}})/q$. The first part is the line of the whole hum. The second part is what the missing end would have brought.
2. At $\nu = \nu_0$ is $q = 1/\tau$, and the height is $s_0\tau(1 - \mathrm{e}^{-t_\mathrm{r}/\tau})$. For $t_\mathrm{r} = \tau$ this is 63 percent of $s_0\tau$, as in the figure. The factor $\mathrm{e}^{-qt_\mathrm{r}}$ holds a turning arrow, $\mathrm{e}^{-\mathrm{i}2\pi(\nu - \nu_0)t_\mathrm{r}}$. It turns once for each step of $1/t_\mathrm{r}$ on the axis, and that makes the ripples.
3. Without fading $q$ is $\mathrm{i}2\pi(\nu - \nu_0)$, and $S = s_0(1 - \mathrm{e}^{-\mathrm{i}2\pi(\nu - \nu_0)t_\mathrm{r}})/(\mathrm{i}2\pi(\nu - \nu_0))$. This is @eq:wav-mean once more, times $t_\mathrm{r}$. It is zero when the arrow has made a full turn, at $\nu - \nu_0 = 1/t_\mathrm{r}$.
4. The two exponentials make one with $\tau' = 0.25$ s. The edge has the height $\mathrm{e}^{-2} = 0.14$, and the ripples nearly go. The deepest one falls from 5 percent of the height of the line to 0.5 percent. The price: the line of the whole hum gets the width $1/(\pi\tau') = \qty{1.27}{Hz}$, twice as much as before, and it is lower. You cannot have both, narrow lines and no ripples, from a record that is too short.
:::

::: answer exr:wav-pulse
1. 48 swings. 2. About 10 THz, or 330 cm⁻¹, or 13 nm. 3. About 2350 cm⁻¹, the wavenumber of the vibration.
:::

::: hint exr:wav-pulse
The frequency of the light is $\const[4]{c}$ over the wavelength. A small change of the frequency, compared with the frequency, is as large as the change of the wavelength, compared with the wavelength.
:::

::: solution exr:wav-pulse
1. The frequency is $\const[4]{c}/\qty{620}{nm} = \qty{484}{THz}$. In 100 fs that makes 48 swings.
2. $1/\qty{100}{fs} = \qty{1.0e13}{Hz}$, or 10 THz. Divide by $\const[4]{c}$ to get \qty{3.3e4}{1/m}, or 330 cm⁻¹. Compared with 484 THz it is 2.1 percent, and 2.1 percent of 620 nm is 13 nm. This is an estimate. The exact number depends on the shape of the flash. A flash this short cannot have one pure colour, and no better laser can change that.
3. $1/\qty{14.2}{fs} = \qty{70.4}{THz}$, and this is 2349 cm⁻¹. It must be so. A flash as long as one swing has a width of one over the swing, and one over the swing is the frequency of the vibration. To see *when* the atoms move, you must use light that spreads over about as many hertz as the vibration has. The same rule stopped us from seeing seven lines in a tenth of a second.
:::

::: answer exr:wav-same-size
Both are 12.7. A product of two different tones has the mean zero over the record, so the squares of the tones add without a rest.
:::

::: hint exr:wav-same-size
For question 2 lay the first arrow on the level axis. In question 3 the angle between the two arrows grows at a steady pace. How many turns does it make in the record?
:::

::: solution exr:wav-same-size
1. The squares of the lengths are 25.0, 21.3, 12.8, 4.4, 1.0, 4.4, 12.5 and 20.2. Their sum is 101.6 and their mean 12.7. The squares of the means: $2.01^2 + 2.94^2 = 4.04 + 8.64 = 12.68$. The other six add 0.01 together.
2. The first arrow is $(a, 0)$ and the second $(b\cos\alpha, b\sin\alpha)$. The square of the sum is $(a + b\cos\alpha)^2 + b^2\sin^2\alpha = a^2 + 2ab\cos\alpha + b^2$, because $\cos^2\alpha + \sin^2\alpha = 1$.
3. Between the two arrows the angle makes a whole number of turns in the record, and not zero turns. So the mean of $\cos\alpha$ over the record is zero, and what is left is $a^2 + b^2$. The beat makes the signal loud and soft, but on the mean it adds nothing and takes nothing away.
4. The square of a sum of $N$ arrows holds the $N$ squares and one term $2ab\cos\alpha$ for each pair. Each record of $N$ readings is a sum of the $N$ tones of @eq:wav-sum, all with whole turns, so each pair term has the mean zero. The mean of the squares of the readings is the sum of the squares of the $N$ amplitudes. So nothing of the strength of the signal gets lost on the way to the spectrum. In the hum and in the lines you find the same total, only sorted in another way.
:::
