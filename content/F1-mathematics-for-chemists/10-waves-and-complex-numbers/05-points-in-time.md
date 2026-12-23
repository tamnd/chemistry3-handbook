---
title: Points in time
---

The formulas of @sec:from-hum-to-spectrum need the signal at each moment, and they need it without an end. The instrument has a table. One reading comes every 208 µs, and after 3.4 s the table stops. Two things are missing: what happened between the readings, and what came after the last one. Each of them does its own damage.

## Between two readings {#sec:wav-points}

How many readings does a tone need? In @fig:wav-points the same tone is read 20 times in a second and 4 times in a second. On the left the points draw the curve for you. On the right they lie on a curve too, but it is a slow wave that nobody played.

::: figure fig:wav-points {fig=f1-10-points width=1 interactive=too-few-readings}
A tone of 3 Hz and its readings. (a) 20 readings in a second. (b) 4 readings in a second. The points of (b) lie equally well on a tone of 1 Hz (dashed).
:::

You know this from films. The wheel of a coach turns fast, and on the screen it creeps, or it even turns backwards [@wikipediawagonwheel2026]. A film is a row of pictures. Think of a wheel with one white spoke. If it makes nearly one full turn from one picture to the next, it looks as if it had turned back a little.

The arrow of a tone does the same. From one reading to the next it turns by the angle $2\pi\nu\,\Delta t$, where $\Delta t$ is the time between them. The table shows where the arrow is each time. It does not show how many full turns the arrow has made in between.

::: derivation der:wav-nyquist (Two tones with the same readings) {lean="none: a full turn is 1, which the library Mathlib has"}
The readings are made at the times $0, \Delta t, 2\Delta t$ and so on, at $n\,\Delta t$ with a whole number $n$. Compare a tone $\nu$ with a tone that is faster by $1/\Delta t$:
$$ \mathrm{e}^{\mathrm{i}2\pi(\nu + 1/\Delta t)\,n\,\Delta t} = \mathrm{e}^{\mathrm{i}2\pi\nu\,n\,\Delta t}\;\mathrm{e}^{\mathrm{i}2\pi n} = \mathrm{e}^{\mathrm{i}2\pi\nu\,n\,\Delta t}. $$ {#eq:wav-same-points}
The last step holds because $\mathrm{e}^{\mathrm{i}2\pi n}$ is $n$ full turns, and that is 1. Both tones give the same table, in both shadows. The same is true for a step of 2, 3 or more times $1/\Delta t$, up or down.
:::

@fig:wav-same-points shows such a pair. No calculation can tell the two apart, because it gets the same numbers from both. This is no weakness of the Fourier transform. The information was never written down.

::: figure fig:wav-same-points {fig=f1-10-same-points width=1}
Two tones, 2 Hz and 12 Hz, read every 0.1 s. (a) The first shadow. (b) The second shadow. In both, the curves meet at each reading.
:::

So a table cannot tell you the frequency. It can tell you the frequency up to steps of $1/\Delta t$. To get one answer, we agree on a window that is one step wide, with zero in the middle. It goes from $-1/(2\Delta t)$ to $+1/(2\Delta t)$. A tone inside the window appears at its place. A tone outside appears inside as well, at a wrong place. This is called [aliasing]{.idx}, after the word *alias*, another name. The half step $1/(2\Delta t)$ is called the Nyquist frequency.

@fig:wav-one-turn shows the reason in one picture. Roll up the frequency axis until the two ends of the window meet. One round is $1/\Delta t$. The angle on the ring is then the angle by which the arrow turns from one reading to the next. Tones that lie at the same place of the ring give the same table.

::: figure fig:wav-one-turn {fig=f1-10-one-turn width=0.8}
The frequency axis of our record, rolled up. One round is 4,808 Hz. The two groups of ethanol lie inside the window. A tone of 5,000 Hz makes a full round and comes to rest at 192 Hz.
:::

::: example ex:wav-record (What our record allows)
The hum of ethanol has 16,384 readings, one every 208.0 µs. What can it show?

*The window.* One round is $1/\Delta t = 1/\qty{208.0e-6}{s} = \qty{4808}{Hz}$, so the window goes from $-2404$ to $+2404$ Hz. In ppm the half window is $2404/400.13 = 6.01$. Around the fixed frequency at 4.70 ppm this is the range from $-1.3$ to 10.7 ppm. Both groups lie well inside.

*A tone outside.* A tone at 5,000 Hz would appear at $5000 - 4808 = \qty{192}{Hz}$, and one at 3,000 Hz at $3000 - 4808 = \qty{-1808}{Hz}$. Nothing in the spectrum would warn you.

*The length.* The record lasts $16384 \times \qty{208.0}{µs} = \qty{3.408}{s}$. What this is good for comes next.
:::

What can you do against false names? One way is to take the fast tones away before the readings are made, with a filter in front of the recorder [@wikipediaaliasing2026]. Another way is a second record with a different $\Delta t$. The size of the round changes, so a false line moves and a true line stays. In @lab:wav-ethanol you can catch a line in this way.

## After the last reading {#sec:wav-length}

Now to the end of the table. Remember the sieve of @sec:a-sum-of-tones. For a tone with whole swings in the record it worked perfectly, and for other tones a rest remained. With @eq:wav-mean you can see the picture that it makes. A steady tone that lasts for the time $t_\mathrm{r}$ gives a mean of full length at its own frequency. The mean has fallen to zero when your pace is wrong by $1/t_\mathrm{r}$, because then the arrow makes exactly one turn too many. So the tone does not give a sharp line but a hump, and from its top to its first zero it is $1/t_\mathrm{r}$ wide. @fig:wav-long-and-short has it for four records.

::: figure fig:wav-long-and-short {fig=f1-10-long-and-short width=1}
A steady tone of 8 Hz, recorded for 0.25, 0.5, 1 and 2 s. Right: the length of the mean arrow for each frequency. Twice the time makes the hump half as wide.
:::

Two tones that are closer together than this melt into one hump. As a rule of thumb: to see two tones that differ by $\delta$ as two, you need a record of about $1/\delta$. For the lines inside a group of ethanol, $1/\qty{7.1}{Hz}$ is 0.141 s. Have you seen this number before? It is the time from bead to bead in @fig:wav-beads. The record must last until the two tones have come back into step once. Before that, nobody can know that they are two.

No clever calculation gets around this rule for nothing. If you know in advance that there are two tones and no noise, you can do better with a fit. But the plain spectrum of a short record is a blurred one.

## The prediction {#sec:wav-prediction}

At the start of the chapter you wrote down in which spectrum of ethanol the lines are narrower, the one from 1 s or the one from 0.1 s. @fig:wav-ethanol-short has the answer. The record of 1 s shows all seven lines. In the record of 0.1 s each group is one broad hump. A tenth of a second is less than 0.141 s, so the neighbours have not been in step again.

::: figure fig:wav-ethanol-short {fig=f1-10-ethanol-short width=1}
The two groups of ethanol from the first 1 s (solid) and from the first 0.1 s (dashed) of the same hum. The real part, on the same scale.
:::

If you wrote "equal, because the tones are the same", you are in good company with your reason. The tones *are* the same. But a spectrum does not show tones. It shows what a record of a certain length lets you say about them.

There are now two things that make a line wide: the fading, with $1/(\pi\tau)$, and the end of the record, with about $1/t_\mathrm{r}$. The larger one wins. As long as the record is short against $\tau$, more time makes the lines sharper. When it is several $\tau$ long, the hum has died, and more time gives only more noise. For $\tau = \qty{0.5}{s}$ our 3.4 s are nearly seven time constants, which is more than enough.

And in between? If the record stops while the hum is still loud, its end is an edge, like the edge of the square wave. You know what an edge does. @fig:wav-cut-off shows a line with ripples at its feet, and they go below zero. They are no signals of anything in the tube.

::: figure fig:wav-cut-off {fig=f1-10-cut-off width=1}
(a) A hum with $\tau = \qty{0.5}{s}$ that is cut off after 0.5 s. (b) Its line (solid), beside the line of the whole hum (dashed). The cut line is lower and wider, and it has ripples.
:::

## Nothing lost, nothing won {#sec:wav-in-and-out}

A computer does the sum of the sieve with $N$ readings $s(n\,\Delta t)$ and for $N$ frequencies, which lie $1/t_\mathrm{r}$ apart and fill the window:

$$ S_k = \Delta t \sum_{n=0}^{N-1} s(n\,\Delta t)\,\mathrm{e}^{-\mathrm{i}2\pi kn/N}. $$ {#eq:wav-sum}

Here $k$ counts the frequencies: $\nu = k/(N\,\Delta t)$. Compare it with @eq:wav-fourier. The integral has become a sum of strips with the width $\Delta t$, as in @sec:strips.

How many frequencies fit into the window? It is $1/\Delta t$ wide, and the steps are $1/(N\,\Delta t)$. That makes $N$. So $N$ numbers go in and $N$ numbers come out. Each of these $N$ tones makes whole turns in the record, so the sieve separates them perfectly. From the $N$ sums you can build the $N$ readings again, without any loss.

This settles what the calculation of this chapter is. It adds nothing and it hides nothing. The seven lines were in the hum from the start. The hum tells you *when*, and the spectrum tells you *how fast*. It is the same table, seen from another side.

::: check chk:points-in-time
1. A recorder takes 1,000 readings in a second and writes both shadows. At which frequencies do tones of 300 Hz, 700 Hz and 1,200 Hz appear?
2. The recorder of question 1 writes only the first shadow. A line stands at 300 Hz. Name two frequencies between 0 and 1,000 Hz that the tone may have, and one above.
3. Two lines are 0.5 Hz apart. How long must the record be, about? The tones fade with $\tau = \qty{0.3}{s}$. Does a long record help?
4. You keep the length of a record and take the readings twice as often. What changes in the spectrum? And what if you keep $\Delta t$ and record for twice the time?
:::
