---
title: A sum of tones
---

A sum of arrows is easy to make. To get the arrows back out of the sum looks hopeless: seven unknown lengths, seven unknown phases, and one voltage. But there is a trick, and it needs only things that you have by now. First, look at how much a sum of tones can do.

## A square out of waves {#sec:wav-square}

A switch turns a voltage from $+1$ to $-1$ and back, with nothing between. The curve has corners and flat roofs, and it looks as little like a sine as a curve can. @fig:wav-square-from-sines builds it from sines. The first has the same period as the square. The next has three swings in this time and one third of the height, the next five swings and one fifth of the height, and so on:

$$ \frac{4}{\pi}\left(\sin\theta + \frac{1}{3}\sin 3\theta + \frac{1}{5}\sin 5\theta + \frac{1}{7}\sin 7\theta + \dots\right). $$ {#eq:wav-square}

::: example ex:wav-square (Four sines and a roof)
How good is the sum in the middle of the roof, at $\theta = \pi/2$? There $\sin\theta = 1$, $\sin 3\theta = -1$, $\sin 5\theta = 1$ and $\sin 7\theta = -1$. The four heights are $4/\pi = 1.273$, then 0.424, 0.255 and 0.182. So the sum goes
$$ \qty{1.273}{}, \qquad \qty{1.273}{} - \qty{0.424}{} = \qty{0.849}{}, \qquad \qty{0.849}{} + \qty{0.255}{} = \qty{1.103}{}, \qquad \qty{1.103}{} - \qty{0.182}{} = \qty{0.922}{}. $$
(We round only what we print, so a last digit may seem to be off by one.) The sum jumps over the roof and falls short of it in turn, and each time by less. With fifty sines it is at 0.994.
:::

So there are two ways to tell a friend about this curve. You can send the curve. Or you can send a short list: so much of the first tone, so much of the third, so much of the fifth. @fig:wav-tone-bars draws the list as bars. A list of tones with their amplitudes is called a [spectrum]{.idx}.

::: figure fig:wav-square-from-sines {fig=f1-10-square-from-sines width=1}
A square wave (pale) and the sum of the first 1, 2, 4 and 50 of its sines.
:::

::: figure fig:wav-tone-bars {fig=f1-10-tone-bars width=0.8}
The spectrum of the square wave. Each bar stands at the number of swings in one period, and its height is the amplitude of this tone. The even places are empty.
:::

## Look closely at the corner {#sec:wav-corner}

There is something odd in the last picture of @fig:wav-square-from-sines. Fifty sines make the roof nearly flat, but at the corner a thin spike stands above it. More sines should help. @fig:wav-corner-overshoot shows what they do: the spike gets narrower and moves into the corner, but it does not get lower. It stays 18 percent above the roof, which is 9 percent of the whole jump from $-1$ to $+1$ [@wikipediagibbs2026].

::: figure fig:wav-corner-overshoot {fig=f1-10-corner-overshoot width=0.85}
The corner of the square wave with 4, 10 and 50 sines. The highest points are 1.184, 1.180 and 1.179.
:::

At any fixed place next to the corner the sum still comes to the right value, because the spike passes by and leaves it behind. For us this is a warning. A sharp edge in one picture makes ripples in the other. You will meet it again when a record is cut off too early.

## The mean of a turning arrow {#sec:wav-mean}

How did we find the heights $4/\pi$ and a third of it? They come from a plain fact. Take an arrow that turns, note where its tip is at many moments spread evenly over one full turn, and take the mean of all these places. To each place there is one exactly opposite. The mean is zero.

An arrow that stands still is another matter. The mean of its places is the arrow itself.

So here is the trick. You suspect that a certain tone is in the sum. Do what the friend beside the merry-go-round does: run along with it. We know how from @eq:wav-carrier. Multiply the whole signal by $\mathrm{e}^{-\mathrm{i}2\pi\nu t}$, with the frequency $\nu$ that you suspect. If the tone is there, its arrow now stands still. All the others still turn, only at other paces. Then take the mean over a long time. The others go to zero, and what is left is the arrow you were looking for, with its amplitude and its phase. @fig:wav-sieve shows the three steps for the right frequency and for a wrong one: the signal, the signal times a turning arrow, and the mean.

How long is a "long time"? The next lines tell us.

::: derivation der:wav-orthogonal (How well the others go away) {lean="none: the integral of a complex exponential, which the library Mathlib has"}
One of the other tones is left with the frequency $\delta$, the difference between its own frequency and yours. Its arrow has the length 1. The mean over the time from 0 to $t_\mathrm{r}$ is the area divided by the time:
$$ \frac{1}{t_\mathrm{r}}\int_0^{t_\mathrm{r}} \mathrm{e}^{\mathrm{i}2\pi\delta t}\,\mathrm{d}t = \frac{\mathrm{e}^{\mathrm{i}2\pi\delta t_\mathrm{r}} - 1}{\mathrm{i}2\pi\delta t_\mathrm{r}}. $$ {#eq:wav-mean}
We used that the slope of $\mathrm{e}^{\mathrm{i}2\pi\delta t}$ is $\mathrm{i}2\pi\delta$ times itself.

If $\delta t_\mathrm{r}$ is a whole number such as 1 or 2, the arrow has made full turns. Then the power is 1, and the mean is exactly zero.

If not, look above the bar of the fraction. There stands the way from one point of the circle to another, so its length is at most 2. The mean is therefore not longer than $1/(\pi\,|\delta|\,t_\mathrm{r})$.
:::

::: figure fig:wav-sieve {fig=f1-10-sieve width=1}
A signal of one tone, 3 Hz with the amplitude 2, goes through the sieve twice. Upper row: run along at 3 Hz, and the arrow stands still at 2. Lower row: run along at 5 Hz, and the arrow still turns. Its mean over the second is zero.
:::

Two things follow. If all tones fit into the time with whole numbers of swings, one period is enough, and the sieve is perfect. The square wave is of this kind. For any other sum of tones you need patience: to push a neighbour that is 1 Hz away below 1 percent, the last formula asks for 32 s. Tones that lie closer together need more time. That is the first sign of a law that @sec:points-in-time makes exact.

::: example ex:wav-first-share (The first bar of the square)
The square wave has the values $+1$ and $-1$, and we ask for its share of $\sin\theta$. Here it is enough to multiply by $\sin\theta$ itself and to take the mean over one period. In the first half the square is $+1$ and the sine is positive. In the second half both are negative, so the product is positive again. It is a row of equal hills.

One hill has the area 2, from 0 to $\pi$, as @sec:wav-euler lets you check: the slope of $-\cos\theta$ is $\sin\theta$, and $-\cos\pi + \cos 0 = 2$. The mean height is $2/\pi = 0.637$.

What would a pure $\sin\theta$ with the amplitude 1 give? The mean of $\sin^2\theta$ is one half, because $\sin^2\theta$ and $\cos^2\theta$ have the same mean, and together they are 1. So the share is $0.637/0.5 = 4/\pi = 1.273$.
:::

## Watch it at work {#sec:wav-wound-up}

@fig:wav-wound-up shows the sieve from the side of the arrows. The signal has two tones: 3 Hz with the amplitude 2, and 5 Hz with the amplitude 1. It lasts 1 s. The curve is the way of the tip, as someone sees it who runs along at 3, at 4 or at 5 turns in a second.

::: figure fig:wav-wound-up {fig=f1-10-wound-up width=1 interactive=run-along}
The same signal, seen by three runners. The tones have 3 Hz and 5 Hz with the amplitudes 2 and 1. The cross is the mean of all the places. At 3 Hz it lies at 2, at 5 Hz at 1, and at 4 Hz in the centre.
:::

At 3 Hz the large arrow stands still and the small one circles around its tip. The circle has its centre at 2, and there the mean lies. At 5 Hz it is the other way round: the small one stands still. At 4 Hz both turn, one each way. The tip wanders on a curve around zero, and the mean is nothing. The runner at 4 Hz learns that there is no tone of 4 Hz.

Now do this for each frequency, one after the other, and draw the length of the mean arrow as a height above the frequency. You get bars at 3 and at 5, and nothing at the other whole numbers. This is the calculation of the opening.

## Count the votes {#sec:wav-vote}

Has the instrument listened seven times? No. There was one record, and all the runners worked with the same numbers, long after the tube was out of the magnet. The short pulse makes all the nuclei speak at once, and the calculation sorts them [@ernst1992].

Does the calculation put the lines there? You can test it. Give it a signal without a tone of 4 Hz, and it finds none. Change the amplitude of one tone, and only its bar changes. And add up all the tones that it found, each with its amplitude and phase: you get the signal back, as with the square wave. Volume math3:N8 has the proof for a large class of signals.

So the second answer wins. The third has a grain of truth in it all the same. *We* chose to ask for tones. The same curve could be cut into other shapes, and the list would be another one. Tones are the right question here because of the nuclei: each of them turns at a steady pace. For a signal of another kind the list of tones is still correct, but it may be long and say little. For our square wave a switch with two positions is a shorter story than fifty sines.

::: check chk:a-sum-of-tones
1. A square wave makes 50 swings in a second and jumps between $+1$ mV and $-1$ mV. Which amplitude has its tone at 250 Hz? And the tone at 100 Hz?
2. A signal has two tones, 3 Hz and 5 Hz, and lasts 1 s. A runner runs along at 4.5 Hz and gets a mean that is not zero. Is there a tone of 4.5 Hz in the signal?
3. The two shadows of an arrow are its cosine and its sine. Show with a drawing that $\mathrm{e}^{\mathrm{i}\theta} + \mathrm{e}^{-\mathrm{i}\theta} = 2\cos\theta$. What does the sieve find in the plain signal $4\cos(2\pi \cdot 100\,t)$, without a second shadow, at $+100$ Hz and at $-100$ Hz?
4. Each value of a signal is doubled. What happens to the amplitudes and to the phases in the list?
:::

The tones in this section went on and on at the same height. No bell does this, and no nucleus. What does the sieve make of a tone that dies away?
