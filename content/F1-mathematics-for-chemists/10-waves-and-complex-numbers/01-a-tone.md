---
title: A tone
---

A tuning fork is a piece of steel with two arms. When it is struck, the arms swing to and fro, and they push the air each time. The most common fork swings 440 times in a second [@wikipediatuningfork2026]. A microphone turns the push into a voltage, and a screen draws the voltage against the time. The curve goes up and down, always in the same way, like the one in @fig:wav-tone.

The hum of ethanol is seven such curves on top of one another. Before we take it apart, look at one.

## Three numbers {#sec:wav-three-numbers}

How much do you have to say about a tone, so that a friend can draw it without having seen it? Three numbers are enough.

::: figure fig:wav-tone {fig=f1-10-tone width=0.85}
A tone and its three numbers. The amplitude is a height, one swing takes the time $1/\nu$, and the phase says where in its swing the tone is when the clock starts.
:::

The first is the height of a crest above the middle line. It is called the [amplitude]{.idx}, and we write $s_0$ for it. The second is the [frequency]{.idx} $\nu$ (say "new"), the number of full swings in one second. Its unit is $1/\mathrm{s}$, and for swings this unit has the name hertz, Hz. A tone of 440 Hz needs $1/440$ of a second for one swing, which is 2.27 ms. This time is the [period]{.idx}.

The third number answers a question that is easy to forget. Where was the tone when the clock started? On a crest, on its way down, at the bottom? We say it with an angle $\varphi$ ("phi"), the [phase]{.idx}. A full swing is a full turn, $2\pi$.

Together they make the signal $s$ at each time $t$:

$$ s(t) = s_0\,\cos(2\pi\nu t + \varphi). $$ {#eq:wav-tone}

Read the bracket from the inside. The product $\nu t$ is hertz times seconds, a pure number: it counts the swings since the start. Each swing is $2\pi$ of angle, so $2\pi\nu t$ is the angle that the tone has gone through. The phase is what it had at the start. Many books write $\omega$ ("omega") for $2\pi\nu$ and call it the angular frequency. Then the bracket is $\omega t + \varphi$.

::: example ex:wav-one-reading (One reading of a tone)
A tone has the amplitude 2.0 mV, the frequency 422 Hz and the phase zero. What does the instrument read 1.0 ms after the start?

The swings since the start are $\qty{422}{Hz} \times \qty{0.0010}{s} = 0.422$, a bit less than half a swing. The angle is $2\pi \times 0.422 = 2.65$ in radians, and
$$ s = \qty{2.0}{mV} \times \cos \qty{2.65}{} = \qty{-1.8}{mV}. $$
The sign makes sense. After half a swing the tone is at the bottom, at $-2.0$ mV.
:::

::: pitfall pit:wav-degrees (The calculator thinks in degrees)
Type $\cos 2.65$ into a calculator that is set to degrees, and it shows 0.999. The bracket of @eq:wav-tone is in radians. A quick test: the cosine of 3.14 must be close to $-1$.
:::

One tone by itself has no interesting phase, because you may start the clock when you like. Two tones have. @fig:wav-phase shows two with the same amplitude and the same frequency. The second has $\varphi = \pi/2$, a quarter of a turn. It is ahead: each of its crests comes a quarter of a period *earlier*. You can read it from the formula. The second bracket reaches $2\pi$ sooner, since it has a start of $\pi/2$.

::: figure fig:wav-phase {fig=f1-10-phase width=0.85}
Two tones of 440 Hz. The dashed one is ahead by a quarter of a swing, which is 0.57 ms.
:::

## From a hum to light {#sec:wav-clocks}

Chemistry is full of things that swing, and they differ mostly in the frequency. The hydrogen nuclei in our magnet turn at 400 MHz. The atoms of a molecule swing against each other a hundred thousand times faster.

::: example ex:wav-co2 (One swing of carbon dioxide)
In one of its vibrations the carbon atom of $\ce{CO2}$ swings against the two oxygen atoms. Tables list this vibration at \qty{2349}{cm^{-1}} [@nistco2vib2026]. This is a [wavenumber]{.idx}, the number of light waves of the same frequency that fit into one centimetre. How long does one swing take?

Light goes $\const[4]{c}$ in a second. So the number of waves that pass in a second is the number in a metre times the way in a second. One metre has 100 cm, and
$$ \nu = \const[4]{c} \times \qty{2.349e5}{1/m} = \qty{7.04e13}{Hz} = \qty{70.4}{THz}. $$
One swing takes $1/\nu = \qty{1.42e-14}{s}$, or 14.2 fs. A femtosecond, fs, is \qty{1e-15}{s}.
:::

@fig:wav-ladder puts such swings on one scale. Between the hum and the vibration lie eleven powers of ten. No single instrument covers them all, but the mathematics of this chapter does not care. A tone is a tone.

::: figure fig:wav-ladder {fig=f1-10-ladder width=1}
Six things that swing, on a scale on which each step is a factor of 1000. Below the line stand the frequency and the time for one swing.
:::

## Two tones at once {#sec:wav-two-tones}

Two forks sound together. What does the microphone write? The air next to it is pushed by both, and the pushes add. If the first fork would give 2 mV at this moment and the second $-1.5$ mV, the voltage is 0.5 mV.

::: definition def:wav-superposition (Adding signals) {lean="none: a definition, with nothing to prove"}
The **superposition** of two signals is their sum at each moment:
$$ s(t) = s_1(t) + s_2(t). $$ {#eq:wav-superposition}
:::

That signals add in this simple way is a statement about nature, and somebody has to test it. It holds when neither signal changes the other one. Sound that is not too loud does it, voltages in a coil do it, and so does light in empty space. The hum of ethanol is the sum of what the hydrogen nuclei at its two carbon atoms give to the coil [@wikipedianmr2026].

Now add two tones of the same frequency, with the amplitudes 3 and 2. You may expect 5. @fig:wav-add-and-cancel shows that this happens only if both are on a crest at the same time. When one is at the bottom while the other is on its crest, the sum has the amplitude 1.

::: figure fig:wav-add-and-cancel {fig=f1-10-add-and-cancel width=1}
The same two tones, with the amplitudes 3 and 2, in two positions. (a) In step: the sum has the amplitude 5. (b) Against each other: the sum has the amplitude 1.
:::

With two equal amplitudes the sum can even be nothing. Two loudspeakers can play, and at one place there is silence. The energy has not disappeared. It goes to other places, where the two are in step. For the positions between these two cases we need a better tool than drawing curves, and @sec:a-number-that-turns builds it.

## Beats {#sec:wav-beats}

What if the two frequencies differ a little? Then the tones cannot stay in step. @fig:wav-two-tones-beat starts with both on a crest. The faster one gains a little in each swing. After some time it is half a swing ahead, and the two cancel. After the same time again it is a whole swing ahead, and they are back in step.

::: figure fig:wav-two-tones-beat {fig=f1-10-two-tones-beat width=1 interactive=beat-of-two}
Two tones of 10 Hz and 11 Hz, and their sum. In one second the faster one makes one swing more. So the sum is strong once in each second.
:::

The sum gets loud and soft and loud again. This is a [beat]{.idx}. How often does it come? The faster tone must gain a whole swing. It gains $\nu_1 - \nu_2$ swings in a second, so the beat comes $\nu_1 - \nu_2$ times in a second. The algebra says the same and a little more.

::: derivation der:wav-beats (The sum of two tones as a product) {lean="none: a rule for cosines that the library Mathlib has"}
Two tones have the same amplitude $s_0$ and the phase zero. Call their angles $\theta_1 = 2\pi\nu_1 t$ and $\theta_2 = 2\pi\nu_2 t$. Write each angle as the middle of the two, plus or minus half of the difference:
$$ \theta_1 = \frac{\theta_1+\theta_2}{2} + \frac{\theta_1-\theta_2}{2}, \qquad \theta_2 = \frac{\theta_1+\theta_2}{2} - \frac{\theta_1-\theta_2}{2}. $$
Write $\theta_+$ for the middle and $\theta_-$ for the half difference. Trigonometry has a rule for the cosine of a sum, and @sec:a-number-that-turns gives a short reason for it:
$$ \cos(\theta_+ + \theta_-) = \cos\theta_+\cos\theta_- - \sin\theta_+\sin\theta_-, $$
$$ \cos(\theta_+ - \theta_-) = \cos\theta_+\cos\theta_- + \sin\theta_+\sin\theta_-. $$
Add the two. The terms with the sines cancel, and what is left is $\cos\theta_1 + \cos\theta_2 = 2\cos\theta_-\cos\theta_+$. Put the frequencies back:
$$ s_0\cos(2\pi\nu_1 t) + s_0\cos(2\pi\nu_2 t) = 2s_0\cos\!\left(2\pi\,\frac{\nu_1-\nu_2}{2}\,t\right)\cos\!\left(2\pi\,\frac{\nu_1+\nu_2}{2}\,t\right). $$ {#eq:wav-beats}
:::

On the right stands a tone with the mean of the two frequencies. In front of it stands a slow factor, and it acts as an amplitude that comes and goes. It has *half* of the difference as its frequency. But the sum is loud when the slow factor is $+1$ and also when it is $-1$. That happens twice in each of its swings, so the beat has the full difference $\nu_1 - \nu_2$. Counting swings gave the same.

The formula holds for any two tones, but you do not always see a beat. The sum must have time for many swings between one loud moment and the next. So the difference of the two frequencies must be small against both of them.

::: example ex:wav-beat (Which tones of the hum beat?)
Each of the two tones of ethanol is itself a small group of lines. From the lines in the database, the neighbours inside a group are 7.1 Hz apart [@bmse000297]. Their beat comes once in
$$ \frac{1}{\qty{7.1}{Hz}} = \qty{0.141}{s}. $$
In this time a tone of 1410 Hz makes 199 swings, so there is plenty that can swell and shrink.

Do the two groups beat with each other too? They lie at 422 and 1410 Hz, 988 Hz apart, and are in step once in 1.01 ms. In this time the slower tone makes less than half a swing. Nothing can swell in so short a time. Look at @fig:wav-hum (b). In 20 ms you count 28 crests, which belong to the fast tone. They ride on a slower wave that goes up and down about 8 times. You see two tones there, and no beat.
:::

Can you see the beat of the neighbours? @fig:wav-beads shows the first 0.8 s of the hum. It looks like beads on a string, and the thin places are 0.141 s apart. A ruler on this picture gives you the distance of two lines in the spectrum, before anybody has computed a spectrum.

::: figure fig:wav-beads {fig=f1-10-beads width=1}
The beginning of the computed hum. After 0.070 s the tones inside each group cancel, and after 0.141 s they are back in step. The single swings are too close to be seen here.
:::

There is more in this than a pretty picture. The two neighbours differ by 7.1 Hz, and both turn at 400 million hertz. To find the difference by measuring each of them, you would need an accuracy of one part in 56 million. The beat gives it with a slow clock. This is also how the instrument brings 400 million down to 422. It lets the signal beat against a steady tone of its own, and records the slow part.

::: check chk:a-tone
1. A tone has its crests at 1.5 ms, 4.0 ms and 6.5 ms. What are its period and its frequency? What is its phase, if you take it between $-\pi$ and $\pi$?
2. A friend adds two tones of 100 Hz with the amplitudes 4 mV and 3 mV and says: "The sum has 7 mV." What do you answer? Between which two values must the amplitude lie?
3. Two strings of a guitar are nearly in tune. You hear the sound swell 3 times in two seconds. What do you know about the two frequencies, and what do you not know?
4. The thin places of a hum are 0.10 s apart, and the hum is a group of lines with equal distances. How far apart are the lines?
:::

One number for each moment has served us so far. But look at a single reading, say 0.5 mV from a tone with the amplitude 1 mV. Is the tone on its way up or on its way down? The reading does not say. An instrument that wrote only this number would lose something.
